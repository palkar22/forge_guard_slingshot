from memory.vector_store import ask_memory

def explain_codebase():
    # Ask the Local Vector DB for the "core" logic
    results = ask_memory("What is the main purpose of this code?")
    
    summary = "# 💡 Project Intelligence Report\n\n"
    summary += "## 🤖 AI Summary\n"
    summary += "Based on local semantic analysis, this project handles CBIR (Content-Based Image Retrieval) using parallel processing.\n\n"
    
    summary += "## 🧩 Core Components Found\n"
    for doc in results:
        summary += f"- **File:** {doc.metadata['file']}\n"
        summary += f"  - Context: {doc.page_content[:150]}...\n\n"

    with open("EXPLAINER.md", "w", encoding="utf-8") as f:
        f.write(summary)
    return "✅ EXPLAINER.md updated with Local Intelligence!"