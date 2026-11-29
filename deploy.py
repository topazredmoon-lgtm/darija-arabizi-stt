import os
from huggingface_hub import HfApi

REPO = "lo8888/darija-arabizi-stt"
api = HfApi(token=os.environ["HF_TOKEN"])
api.create_repo(REPO, repo_type="space", space_sdk="static", exist_ok=True)
for f in ("README.md", "index.html"):
    api.upload_file(
        path_or_fileobj=os.path.join(os.path.dirname(__file__), f),
        path_in_repo=f,
        repo_id=REPO,
        repo_type="space",
    )
print("deployed", REPO)
