import dagshub
import mlflow
from mlflow.tensorflow import log_model
import mlflow.models
import tensorflow as tf
import os
from dotenv import load_dotenv
import numpy as np

load_dotenv()

REPO_OWNER = os.getenv("DAGSHUB_REPO_OWNER")
REPO_NAME = os.getenv("DAGSHUB_REPO_NAME")

dagshub.init(repo_owner=REPO_OWNER, repo_name=REPO_NAME, mlflow=True)


def log_cnn_model():
    MODEL_PATH = "ml/cnn/convnext_tf_2_19.keras"
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(f"Model file not found at {MODEL_PATH}")

    model = tf.keras.models.load_model(MODEL_PATH, compile=False)

    input_example = np.random.uniform(size=(1, 224, 224, 3)).astype(np.float32)

    # Infer signature
    prediction = model.predict(input_example)
    signature = mlflow.models.infer_signature(input_example, prediction)

    # Start MLflow run
    with mlflow.start_run(run_name="Solar_Panel_CNN_Push"):
        mlflow.log_param("original_file", MODEL_PATH)

        log_model(
            model,
            artifact_path="model",  # Use artifact_path for the internal folder structure
            registered_model_name="Solar_Panel_Classifier",
            signature=signature,
        )

    print("Model successfully logged and tracked on DagsHub!")


if __name__ == "__main__":
    log_cnn_model()
