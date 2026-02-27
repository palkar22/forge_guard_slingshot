import os
import shutil
from git import Repo

def clone_repo(github_url):
    target_dir = "./target_repo"
    if os.path.exists(target_dir):
        # Shutil.rmtree with ignore_errors handles Windows file locks better
        shutil.rmtree(target_dir, ignore_errors=True)
    
    print(f"📥 Cloning {github_url} to {target_dir}...")
    try:
        Repo.clone_from(github_url, target_dir)
        return target_dir
    except Exception as e:
        return f"❌ Error: {e}"