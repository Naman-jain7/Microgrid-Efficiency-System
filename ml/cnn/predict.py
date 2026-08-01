import os

import cv2
import numpy as np
import tensorflow as tf
from dotenv import load_dotenv

load_dotenv()

_model = None
_grad_model = None
_convnext_inner = None

def get_model():
    global _model, _grad_model, _convnext_inner
    if _model is None:
        # model_path = os.path.join("ml", "cnn", "convnext_tf_2_19.keras")
        model_path = os.getenv("CNN_MODEL_PATH")

        _model = tf.keras.models.load_model(model_path, compile=False)

        # Build the shared grad_model once
        _convnext_inner = _model.get_layer("convnext_tiny")

        # Identify the last 4D layer
        last_conv_layer_name = None
        for layer in reversed(_convnext_inner.layers):
            try:
                if len(layer.output.shape) == 4:
                    last_conv_layer_name = layer.name
                    break
            except Exception:  # noqa: BLE001, S112
                continue

        if not last_conv_layer_name:
            last_conv_layer_name = "layer_normalization"

        _grad_model = tf.keras.Model(
            inputs=[_convnext_inner.input],
            outputs=[
                _convnext_inner.get_layer(last_conv_layer_name).output,
                _convnext_inner.output,
            ],
        )
    return _model, _grad_model, _convnext_inner


def predict_img(file):
    model, _, _ = get_model()
    prediction = model.predict(file)
    return prediction


def display_gradcam(img_path, alpha=0.4):
    model, grad_model, _ = get_model()

    # Load and Preprocess
    img = tf.keras.preprocessing.image.load_img(img_path, target_size=(224, 224))
    img_array = tf.keras.preprocessing.image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)

    # 1. Pass through the outer augmentation layer first
    try:
        x = model.get_layer("augmentation")(img_array, training=False)
    except Exception:  # noqa: BLE001
        x = img_array

    # 2. Record Gradients
    with tf.GradientTape() as tape:
        # Wrap x in a list [x] to match the expected structure [['input_layer_1']]
        # This addresses the UserWarning about input structure mismatch
        conv_outputs, pooled_features = grad_model([x], training=False)

        # Complete the forward pass through the outer layers
        # We search for layers by prefix since Keras might append suffixes like '_4'
        def get_layer_by_prefix(m, prefix):
            return next(l for l in m.layers if l.name.startswith(prefix))

        x_final = get_layer_by_prefix(model, "global_average_pooling2d")(pooled_features)
        x_final = get_layer_by_prefix(model, "dropout")(x_final, training=False)
        predictions = get_layer_by_prefix(model, "dense")(x_final)

        pred_index = tf.argmax(predictions[0], axis=-1)
        class_channel = predictions[0, pred_index]

    # 3. Compute Heatmap
    grads = tape.gradient(class_channel, conv_outputs)
    pooled_grads = tf.reduce_mean(grads, axis=(0, 1, 2))

    conv_outputs = conv_outputs[0]
    heatmap = conv_outputs @ pooled_grads[..., tf.newaxis]
    heatmap = tf.squeeze(heatmap)

    # Normalize heatmap
    heatmap = tf.maximum(heatmap, 0) / (tf.reduce_max(heatmap) + 1e-8)
    heatmap = heatmap.numpy().astype(np.float32)

    # 4. Visualization (OpenCV)
    img_cv2 = cv2.imread(img_path)
    img_cv2 = cv2.resize(img_cv2, (224, 224))

    heatmap_resized = cv2.resize(heatmap, (224, 224))
    heatmap_rescaled = np.uint8(255 * heatmap_resized)
    heatmap_color = cv2.applyColorMap(heatmap_rescaled, cv2.COLORMAP_JET)

    superimposed_img = cv2.addWeighted(
        img_cv2,
        float(1.0 - alpha),
        heatmap_color,
        float(alpha),
        0.0,
    )
    
    return superimposed_img

def get_gradcam_image(img_path):
    superimposed = display_gradcam(img_path)
    _, buffer = cv2.imencode(".jpg", superimposed)
    return buffer.tobytes()
