from huggingface_hub import login, create_repo, upload_folder
import os
from dotenv import load_dotenv

load_dotenv()

# login with your hf token
HF_TOKEN = os.getenv('HF_TOKEN')
HF_FOLDER_PATH = os.getenv('HF_FOLDER_PATH')
HF_REPO_ID = os.getenv('HF_REPO_ID')

login(HF_TOKEN)

# Create repository if doesn't exist
create_repo(
    repo_id=HF_REPO_ID, # type: ignore
    repo_type="model",
    token=HF_TOKEN,
    exist_ok=True
)

# Push model files
upload_folder(
    folder_path=HF_FOLDER_PATH, # type: ignore
    repo_id=HF_REPO_ID, # type: ignore
    repo_type="model"
) # type: ignore