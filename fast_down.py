import os
os.environ["HF_HUB_ENABLE_HF_TRANSFER"] = "1"
from huggingface_hub import snapshot_download

# Downloading the 8B Distilled version for speed
snapshot_download(
    repo_id="deepseek-ai/DeepSeek-R1-Distill-Qwen-8B",
    local_dir="./models/DeepSeek-R1-8B",
    local_dir_use_symlinks=False
)
