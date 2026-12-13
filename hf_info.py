from huggingface_hub import model_info
import os
from dotenv import load_dotenv
load_dotenv()


model = model_info(
    os.getenv('HF_REPO_ID'), # type: ignore
    expand=["downloads", "downloadsAllTime"]
)

print("Last 30 days:", model.downloads)
print("Total downloads:", model.downloads_all_time)