from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

# This turns code into numbers so AI can search it
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
db = Chroma(persist_directory="./memory/chroma_db", embedding_function=embeddings)

# def save_to_memory(code_text, file_name):
#     db.add_texts([code_text], metadatas=[{"file": file_name}])

def ask_memory(question):
    # Finds the top 2 pieces of code related to your question
    return db.similarity_search(question, k=2)
# def save_to_memory(code_text, file_name):
#     # 🔥 FIX: Ignore the agent's own files and virtual environment
#     ignore_list = ["agents", "tools", "memory", "venv", "main.py", "__pycache__"]
#     
#     if any(x in file_name for x in ignore_list):
#         return # Skip saving these to memory
# 
#     # Only save if it's part of the 'target_repo' or the project we want
#     db.add_texts([code_text], metadatas={"file": file_name})
import os
# Assuming your db initialization is here
# db = Chroma(...) 

def save_to_memory(code_text, file_name):
    """
    Saves code snippets to the vector database for RAG.
    FIX: metadatas must be a LIST of dictionaries.
    """
    try:
        # WRAP metadatas in a list to prevent KeyError: 0
        db.add_texts(
            texts=[code_text], 
            metadatas=[{"file": file_name}]
        )
    except Exception as e:
        print(f"❌ Failed to index {file_name}: {e}")
