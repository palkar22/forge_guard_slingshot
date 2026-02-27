import os

def generate_docs(path):
    # Flowchart Logic
    folders = [d for d in os.listdir(path) if os.path.isdir(os.path.join(path, d)) and d != '.git']
    mermaid = "graph TD\n    Root[Project Root]"
    for d in folders:
        mermaid += f"\n    Root --> {d}"

    # FIX: Add encoding="utf-8" here
    with open("ARCHITECTURE.md", "w", encoding="utf-8") as f:
        f.write(f"# 🏗️ Architecture\n\n```mermaid\n{mermaid}\n```")
    
    # FIX: Add encoding="utf-8" here
    with open("INSTALL.md", "w", encoding="utf-8") as f:
        f.write("# 🚀 Setup\n1. Install Python 3.12\n2. Run `pip install -r requirements.txt`")
    
    return "✅ Docs and Flowchart Ready!"