import tensorflow as tf

model = tf.keras.models.load_model("ml/cnn/convnext_tf_2_19.keras")

# Save in SavedModel format
model.export("convnext-solar-panel-defect-classifier-v1/")
