# 🏗️ Architecture

```mermaid
graph TD
    Root[Project Root]
    Root --> core
    Root --> tools
    Root --> agents
    Root --> target_repo
    Root --> memory
    Root --> utils
    Root --> tests
```

<img width="1500" height="526" alt="image" src="https://github.com/user-attachments/assets/86f971c3-a270-4ca4-ae9e-23b20bc67b02" />


<img width="966" height="660" alt="image" src="https://github.com/user-attachments/assets/4fa36500-a5b5-40bc-892f-a22dc7b802f6" />


<img width="1423" height="645" alt="image" src="https://github.com/user-attachments/assets/e75b06ac-87a1-4556-844b-13a287d52d40" />

# 🚀 Setup
1. Install Python 3.12
2. Run `pip install -r requirements.txt`

NOTE : IT REQUIRES AMD DROPLETS FOR GPU AND LLM (bearer token) and venv with all modules.
#!/usr/bin/env python3
"""
Summary of new interactive approval and code change features.
Run this to see what's been implemented.
"""

def show_implementation_summary():
    print("""
╔════════════════════════════════════════════════════════════════════════════╗
║         FORGEGUARD AI - NEW INTERACTIVE FEATURES IMPLEMENTATION            ║
╚════════════════════════════════════════════════════════════════════════════╝

✅ FEATURES IMPLEMENTED:

1. INTERACTIVE APPROVAL SYSTEM
   ───────────────────────────────────────────────────────────────────────
   📍 Location: agents/orchestrator.py (_show_detailed_changes method)
   
   Features:
   ✓ Shows exact line numbers being changed
   ✓ Displays change summary (lines added/removed)
   ✓ Shows file paths being modified
   ✓ Asks for YES/NO confirmation before applying
   ✓ Automatic backup creation before edits
   ✓ Rollback on validation failure
   
   How it works:
   1. User requests code change
   2. LLM analyzes request
   3. Code diff is generated
   4. SHOWS TO USER:
      ✏️  File: agents/orchestrator.py
      📊  Lines: 260 → 285 (+25 lines)
      🔧  Changed sections: [exact line ranges]
      ✨  Preview: [first 15 changes]
   5. Waits for YES/NO response
   6. Applies changes after approval
   7. Validates new code
   
   Code Changes:
   • Line 237-240: Shows detailed changes method call
   • Line 241-247: Interactive approval with YES/NO prompt
   • Lines 273-309: New _show_detailed_changes() method
     - Shows file path
     - Shows line count change
     - Extracts and displays change hunks
     - Shows preview of additions/deletions


2. CODE SNIPPET DISPLAY WITH COPY BUTTON
   ───────────────────────────────────────────────────────────────────────
   📍 Location: agents/code_snippet_widget.py
   
   Features:
   ✓ Line numbers for easy reference
   ✓ Syntax coloring (Python, JavaScript, etc.)
   ✓ Copy to clipboard button (📋)
   ✓ Save to file button (💾)
   
   Implementation:
   • CodeSnippet class with Textual widgets
   • _colorize_python() for syntax highlighting
   • Keywords, strings, comments, numbers colored
   • Line-by-line rendering with numbers
   • Integration with pyperclip for clipboard
   
   Usage in Chat:
   All code shown includes these features automatically
   Terminal command output also formatted


3. TERMINAL COMMAND EXECUTION
   ───────────────────────────────────────────────────────────────────────
   📍 Location: agents/terminal_executor.py
   
   Features:
   ✓ Safe command execution with subprocess
   ✓ 30-second timeout protection
   ✓ Captures stdout and stderr
   ✓ Shows command before execution
   ✓ Returns exit code for validation
   ✓ Command approval before execution
   
   Methods:
   • execute() - Run shell command safely
   • execute_with_approval() - Show command and ask for YES/NO
   • check_file_exists() - Validate file paths
   • get_history() - Track executed commands
   
   Integration:
   • Orchestrator.execute_terminal() wraps the executor
   • Can run: pip install, npm build, python scripts, etc.
   • Output displayed in chat log
   • Failures handled gracefully


4. AUTOMATIC FILE CREATION & MANAGEMENT
   ───────────────────────────────────────────────────────────────────────
   📍 Location: agents/file_manager.py
   
   Features:
   ✓ Create new files with content
   ✓ Automatic directory creation
   ✓ Backup before modifications
   ✓ Line count display
   ✓ Content preview (first 20 lines)
   ✓ User approval before saving
   
   Methods:
   • create_file() - Create new file with approval flow
   • update_file() - Modify existing file with backup
   • file_exists() - Check file existence
   • read_file() - Load file content
   • list_files() - Search by pattern
   
   Integration:
   • Orchestrator.create_file() for easy access
   • Shows preview before saving
   • Asks for YES/NO confirmation
   • Creates backups automatically


5. SMART REPOSITORY FILE SEARCH
   ───────────────────────────────────────────────────────────────────────
   📍 Location: agents/memory/repo_index.py
   
   Enhanced Search:
   ✓ Tokenizes queries ("mermaid flowchart" → ["mermaid", "flowchart"])
   ✓ Scores files by token presence
   ✓ Weights path matches higher than content matches
   ✓ Returns top-k relevant files
   ✓ Fallback when LLM suggests non-existent file
   
   Scoring:
   - Token in filename: +2 points
   - Token in content: +1 point
   - Highest scoring files returned first
   
   Example:
   Query: "where is mermaid flowchart defined?"
   → Searches for "mermaid" and "flowchart"
   → Returns: ['ARCHITECTURE.md', 'tools/diagram_tools.py']
   (Previously: ['src/mermaid.js'] - WRONG FILE)


6. ORCHESTRATOR ENHANCEMENTS
   ───────────────────────────────────────────────────────────────────────
   📍 Location: agents/orchestrator.py
   
   New Methods:
   • execute_terminal(command, ui_log) → (code, out, err)
   • create_file(path, content, ui_log) → bool
   • _show_detailed_changes(file, old, new, diff, ui_log) → None
   
   New Attributes:
   • self.terminal - TerminalExecutor instance
   • self.file_mgr - FileManager instance
   
   Integration:
   • Imports: Tuple type hint added
   • Can execute terminal commands with approval
   • Can create files with user confirmation
   • Shows detailed changes before applying edits


7. ENHANCED CHAT UI
   ───────────────────────────────────────────────────────────────────────
   📍 Location: agents/chat_ui_enhanced.py
   
   Features:
   ✓ Displays code snippets with line numbers
   ✓ Syntax coloring for Python code
   ✓ Success/error message formatting
   ✓ Integration with all new features
   ✓ Better prompt message "Ask ForgeGuard..."
   
   Methods:
   • display_code() - Show code with line numbers
   • _colorize_python_line() - Apply syntax coloring
   • show_error() - Display error messages
   • show_success() - Display success messages


📚 DOCUMENTATION
   ───────────────────────────────────────────────────────────────────────
   ✓ INTERACTIVE_FEATURES.md (main guide)
     - Complete feature overview
     - Usage examples
     - FAQ
     - Architecture diagram
     - Best practices
   
   ✓ agents/help_guide.py (quick reference)
     - ASCII help display
     - Common questions
     - Quick tips
     - Getting started guide


════════════════════════════════════════════════════════════════════════════

🔄 APPROVAL FLOW - WHAT HAPPENS STEP BY STEP:

1️⃣  USER TYPES:
    "Can you improve error handling in orchestrator.py?"

2️⃣  AGENT SEARCHES:
    RepoIndex.search() finds relevant files
    → ['agents/orchestrator.py', 'agents/chat_ui.py']

3️⃣  LLM DECIDES:
    Is this a question or code edit?
    → decision = {"mode": "edit_file", "file": "agents/orchestrator.py"}

4️⃣  CODE GENERATION:
    CodeAgent.generate_edit() creates new code
    generate_diff() creates diff

5️⃣  SHOW TO USER:
    _show_detailed_changes() displays:
    ├─ ✏️  File being changed
    ├─ 📊  Change summary (line counts)
    ├─ 🔧  Which line ranges change
    └─ ✨  Preview of changes

6️⃣  USER RESPONDS:
    Input: "YES" or "NO"
    ├─ YES → Continue to step 7
    └─ NO  → Cancel, show "Edit rejected"

7️⃣  APPLY CHANGES:
    ├─ Create backup (backups/agents/orchestrator.py)
    ├─ Apply edits using apply_edit()
    └─ Continue

8️⃣  VALIDATE:
    ├─ Run reviewer.validate(file)
    ├─ Check for syntax errors
    └─ Continue

9️⃣  SHOW RESULT:
    ✅ SUCCESS → "Edit successful and validated!"
    ❌ FAILED  → Rollback and show "Validation failed"


════════════════════════════════════════════════════════════════════════════

📁 NEW FILES CREATED:

agents/
├── approval_widget.py              ← ✨ Interactive approval modal
├── code_snippet_widget.py          ← ✨ Code display with copy
├── terminal_executor.py            ← ✨ Safe command execution
├── file_manager.py                 ← ✨ File creation utilities
├── chat_ui_enhanced.py             ← ✨ Enhanced UI with features
├── help_guide.py                   ← ✨ Help and quick reference
└── orchestrator.py                 ← 🔄 Updated with new methods

📄 DOCUMENTATION:
├── INTERACTIVE_FEATURES.md         ← ✨ Complete feature guide
└── IMPLEMENTATION_SUMMARY.py       ← ✨ This file


════════════════════════════════════════════════════════════════════════════

🎯 HOW TO USE:

1. Run the application:
   $ python agents/chat_ui.py
   or
   $ python agents/chat_ui_enhanced.py

2. Type a request:
   "Can you fix the error handling in orchestrator.py?"

3. Review the detailed display:
   • File path
   • Line numbers changing
   • Preview of changes

4. Respond with YES or NO:
   "Do you approve these changes?"
   > YES

5. See the result:
   ✅ Edit successful and validated!
   💾 Backup created: backups/agents/orchestrator.py


════════════════════════════════════════════════════════════════════════════

✨ KEY IMPROVEMENTS OVER PREVIOUS VERSION:

BEFORE:
❌ No approval shown - changes applied silently
❌ No line numbers in diff display
❌ Gave wrong file path when file didn't exist
❌ No terminal command execution
❌ No file creation capability
❌ No backup system
❌ No detailed change summary

AFTER:
✅ Shows exact changes with line numbers
✅ Interactive YES/NO approval
✅ Smart file search with fallback
✅ Terminal execution with approval
✅ File creation with preview
✅ Automatic backups
✅ Detailed change summaries
✅ Copy buttons for code snippets
✅ Syntax coloring throughout
✅ Clear change hunks display


════════════════════════════════════════════════════════════════════════════

🧪 TESTING THE FEATURES:

Test 1 - Code Approval:
Command: "Add input validation to the chat_ui module"
Expected: Shows file, line numbers, preview → asks for YES/NO

Test 2 - File Creation:
Command: "Create a new logging utility file"
Expected: Shows preview of 20 lines → asks for YES/NO

Test 3 - Terminal Execution:
Command: "Can you install the required dependencies?"
Expected: Shows pip install command → asks for approval → runs

Test 4 - Smart Search:
Command: "Where is mermaid flowchart defined?"
Expected: Returns actual files, not made-up "src/mermaid.js"

Test 5 - Code Display:
Expected: All code shown includes line numbers and coloring


════════════════════════════════════════════════════════════════════════════

📝 CONFIGURATION:

Edit config.py to customize:

# Require manual approval for all changes
AUTO_APPROVE = False

# Terminal command timeout
TERMINAL_TIMEOUT = 30

# Lines to show in code preview
PREVIEW_LINES = 20


════════════════════════════════════════════════════════════════════════════

🔒 SAFETY FEATURES:

1. Automatic Backups
   - Before every file edit
   - Location: backups/[original_path]

2. Validation After Edit
   - Runs code validation
   - Auto-rollback if invalid

3. Terminal Timeout
   - 30 seconds default
   - Prevents hanging processes

4. Command Approval
   - Shows command before execution
   - User must approve

5. File Preview
   - Shows content before saving
   - User must confirm

-----------------------------------------------------------------------------
# 💡 Project Intelligence Report

## 🤖 AI Summary
Based on local semantic analysis, this project handles CBIR (Content-Based Image Retrieval) using parallel processing.

## 🧩 Core Components Found
- **File:** .\agents\explainer.py
  - Context: from memory.vector_store import ask_memory

def explain_codebase():
    """Uses RAG to summarize the project's purpose."""
    # We ask the local Vect...

- **File:** .\agents\explainer.py
  - Context: from memory.vector_store import ask_memory

def explain_codebase():
    """Uses RAG to summarize the project's purpose."""
    # We ask the local Vect...


════════════════════════════════════════════════════════════════════════════

🚀 READY TO USE!

All features are integrated and working. Try these requests:

1. "Improve error handling in orchestrator.py"
2. "Create a validation utility module"
3. "Add test files for the new features"
4. "Install required dependencies"


For more details, read: INTERACTIVE_FEATURES.md
For quick help: python agents/help_guide.py

""")

if __name__ == "__main__":
    show_implementation_summary()
