import datetime

def suggest_commit_message():
    """Generates a professional commit message."""
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    
    message = f"""
    FEAT: Update Forge-Guard Agents
    - Added Security Sentinel
    - Added Auto-Documentation
    - Added Unit Test Generator
    - Optimized for AMD Ryzen AI NPU
    Timestamp: {now}
    """
    with open("COMMIT_SUGGESTION.txt", "w", encoding="utf-8") as f:
        f.write(message.strip())
    return "✅ [COMMIT_SUGGESTION.txt] ready for git commit!"