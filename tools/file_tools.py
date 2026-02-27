import os

def list_files(directory="."):
    """Finds all python files in your project."""
    file_list = []
    for root, _, files in os.walk(directory):
        for file in files:
            if file.endswith(".py") and "venv" not in root:
                file_list.append(os.path.join(root, file))
    return file_list

def read_file(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()
