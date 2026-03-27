import dagshub
import mlflow
import mlflow.tensorflow
import tensorflow as tf
import os
from dotenv import load_dotenv

load_dotenv()

REPO_OWNER = os.getenv('DAGSHUB_REPO_OWNER')
REPO_NAME = os.getenv('DAGSHUB_REPO_NAME')

# Initialize DagsHub for MLflow tracking
dagshub.init(repo_owner=REPO_OWNER, repo_name=REPO_NAME, mlflow=True)

def train_and_log_cnn():
    # Load your existing model or define architecture
    model_path = "ml/cnn/convnext_best.keras"
    if not os.path.exists(model_path):
         raise FileNotFoundError(f"Model file not found at {model_path}")
         
    model = tf.keras.models.load_model(model_path)

    # Enable autologging
    mlflow.tensorflow.autolog()

    with mlflow.start_run(run_name="Solar_Panel_CNN"):
        # Log manual params if needed
        mlflow.log_param("original_file", model_path)
        
        # Log the model specifically
        # Artifact path is the folder inside the MLflow run
        mlflow.tensorflow.log_model(
            model,
            artifact_path="model",
            registered_model_name="Solar_Panel_Classifier"
        )
        
    print("Model successfully logged and tracked on DagsHub!")

if __name__ == "__main__":
    train_and_log_cnn()
