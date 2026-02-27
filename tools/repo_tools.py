import os

IGNORE = {".git", "__pycache__", ".venv", "node_modules"}

def read_repo(root="."):

    repo = {}

    for dirpath, dirs, files in os.walk(root):

        dirs[:] = [d for d in dirs if d not in IGNORE]

        for file in files:

            path = os.path.join(dirpath, file)

            try:
                with open(path, "r", encoding="utf-8") as f:
                    repo[path] = f.read()
            except:
                pass

    return repo

def search(self, query, top_k=5):

    results = self.db.similarity_search(query, k=top_k)

    return [r.metadata["source"] for r in results]
def read_file(path):

    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except:
        return ""