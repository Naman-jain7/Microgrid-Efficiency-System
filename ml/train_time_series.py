import dagshub
import mlflow
import mlflow.tensorflow
import tensorflow as tf
import numpy as np
import os
from dotenv import load_dotenv

load_dotenv()

REPO_OWNER = os.getenv("DAGSHUB_REPO_OWNER")
REPO_NAME = os.getenv("DAGSHUB_REPO_NAME")

# Initialize DagsHub for MLflow tracking
dagshub.init(repo_owner=REPO_OWNER, repo_name=REPO_NAME, mlflow=True)


def log_time_series_model():
    # Path to the best model saved during local training
    MODEL_PATH = "ml/time_series/tcn_model.keras"

    if not os.path.exists(MODEL_PATH):    
        raise FileNotFoundError(f"TCN Model file not found at {MODEL_PATH}")

    # Load the model (compile=False since we are just logging/pushing)
    model = tf.keras.models.load_model(MODEL_PATH, compile=False)

    # ---------------------------------------------------------
    # SIGNATURE INFERENCE
    # ---------------------------------------------------------
    # TCN input shape is (WINDOW_SIZE, FEATURES) -> (96, 1)
    WINDOW = 96
    input_example = np.random.uniform(size=(1, WINDOW, 1)).astype(np.float32)

    # Infer signature for the model registry
    prediction = model.predict(input_example)
    signature = mlflow.models.infer_signature(input_example, prediction)

    # ---------------------------------------------------------
    # DAGSHUB / MLFLOW LOGGING
    # ---------------------------------------------------------
    with mlflow.start_run(run_name="Power_Demand_TCN_Push"):
        # Log metadata
        mlflow.log_param("original_file", MODEL_PATH)
        mlflow.log_param("model_architecture", "TCN")
        mlflow.log_param("window_size", WINDOW)

        # Log the model to DagsHub Registry
        mlflow.tensorflow.log_model(
            model,
            artifact_path="model",
            registered_model_name="Microgrid_Forecaster",
            signature=signature,
        )

    print(f"Time Series TCN Model successfully logged and tracked on DagsHub!")


if __name__ == "__main__":
    log_time_series_model()
