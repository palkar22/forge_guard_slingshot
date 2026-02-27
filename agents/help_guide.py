"""Quick reference and help for ForgeGuard interactive features."""

HELP_TEXT = """
╔═══════════════════════════════════════════════════════════════════════════╗
║                    FORGEGUARD AI - QUICK REFERENCE                        ║
╚═══════════════════════════════════════════════════════════════════════════╝

🎯 CORE FEATURES
═══════════════════════════════════════════════════════════════════════════

1️⃣  INTERACTIVE APPROVAL
   When agent suggests code changes:
   • Shows EXACT line numbers that will change
   • Displays PREVIEW of changes (additions/removals)
   • Shows file path being modified
   • ASKS FOR YES/NO confirmation
   
   Example Request:
   "Improve error handling in orchestrator.py"
   
   Agent Response:
   ✏️ File: agents/orchestrator.py
   📊 Lines: 260 → 285 (+25 lines)
   🔧 Changed: lines 140-165
   Do you approve? [YES/NO]

2️⃣  CODE SNIPPETS WITH COPY
   All code displayed includes:
   • Line numbers (reference specific lines)
   • Syntax coloring (Python, JS, etc.)
   • Copy button for easy clipboard
   • Save to file functionality
   
   Example:
   📋 Copy | 💾 Save
   ```python
     1  def my_function():
     2      return "Hello"
   ```

3️⃣  TERMINAL COMMAND EXECUTION
   Agent can run shell commands:
   • Shows command before executing
   • Asks for approval
   • Captures output and errors
   • Displays results in chat
   
   Common Uses:
   $ pip install textual
   $ python test_script.py
   $ npm build

4️⃣  AUTOMATIC FILE CREATION
   Create new files with:
   • Automatic directory creation
   • Line count display
   • Content preview
   • User approval before save
   
   Example:
   📄 Creating: tests/test_module.py
   Preview: [first 20 lines shown]
   Create this file? [YES/NO]

═══════════════════════════════════════════════════════════════════════════

🎮 HOW TO USE
═══════════════════════════════════════════════════════════════════════════

ASKING FOR CODE CHANGES:
─────────────────────────
✓ "Add validation to the user input handler"
✓ "Create a new test file for the dashboard module"
✓ "Fix the import errors in chat_ui.py"
✓ "Improve error handling throughout the app"

EXAMPLES:
─────────
User: "Can you improve error handling in orchestrator.py?"

Agent:
  📂 Relevant files identified:
    • agents/orchestrator.py
    • agents/chat_ui.py

  🔎 Context snippet from repository:
    [shows relevant code lines]

  ✏️ Generating edits for: agents/orchestrator.py

  📊 Change Summary
    File: agents/orchestrator.py
    Lines: 260 → 285
    Net change: +25 lines

  🔧 Changed sections:
    • Old lines 140,15 → New lines 140,40

  ✨ Preview:
    + try:
    +     result = execute_command()
    + except Exception as e:
    +     log_error(e)

  Do you approve these changes?
  Enter YES or NO (case-insensitive):

You respond: YES

Result:
  ✅ Changes approved. Applying...
  💾 Backup created: backups/orchestrator.py
  🔍 Reviewing changes...
  ✅ Edit successful and validated!

═══════════════════════════════════════════════════════════════════════════

🔑 KEY APPROVAL RESPONSES
═══════════════════════════════════════════════════════════════════════════

When asked "Do you approve these changes?":

YES        → Apply the changes
Y          → Apply the changes (short form)
NO         → Reject - don't apply changes
N          → Reject (short form)
SHOW       → Show more details
DIFF       → Show full diff again
HELP       → This help message

═══════════════════════════════════════════════════════════════════════════

💾 BACKUP & ROLLBACK
═══════════════════════════════════════════════════════════════════════════

Automatic backups are created BEFORE any change:

Location: backups/[original_path]

Example:
  Original: agents/orchestrator.py
  Backup:   backups/agents/orchestrator.py

To rollback manually:
  $ cp backups/agents/orchestrator.py agents/orchestrator.py

═══════════════════════════════════════════════════════════════════════════

📊 WHAT YOU'LL SEE
═══════════════════════════════════════════════════════════════════════════

When LLM is consulting:
  🧠 Thinking...

When searching files:
  📂 Relevant files identified:
  • agents/chat_ui.py
  • tools/diagram_tools.py

When showing diff:
  ✏️ File: agents/orchestrator.py
  📊 Change Summary
  🔧 Changed sections:
  ✨ Preview:

When file doesn't exist:
  ⚠️ LLM suggested 'src/mermaid.js' but not found
  Searching repository...
  📂 Possible matches: [list found]
  🔁 Falling back to 'tools/diagram_tools.py'

═══════════════════════════════════════════════════════════════════════════

⚡ QUICK TIPS
═══════════════════════════════════════════════════════════════════════════

TIP 1: Be specific in your requests
  ✗ "Fix the code" → Too vague
  ✓ "Add validation to phone number input" → Clear

TIP 2: Review changes carefully
  • Read line numbers shown
  • Check what's being added/removed
  • Ask for more info if unclear

TIP 3: Look at previews
  • Agent shows first changes
  • Gives you a preview before approval

TIP 4: Check backups
  • Backups automatically created
  • Located in backups/ folder
  • Can restore manually if needed

TIP 5: Ask multiple requests in sequence
  "Add logging" → YES
  "Add error handling" → YES
  "Add tests" → YES
  Each request gets full approval flow

═══════════════════════════════════════════════════════════════════════════

❓ COMMON QUESTIONS
═══════════════════════════════════════════════════════════════════════════

Q: What if I don't want to approve a change?
A: Type NO. Nothing gets changed. You can ask the agent to retry.

Q: Can I edit the code before it's applied?
A: Not in this version. Request a modified version and reapprove.

Q: Where are backups stored?
A: In backups/ folder with same structure as original.

Q: What if a command fails in terminal?
A: Error is shown. No changes made. You can try different approach.

Q: Can I see what changed after approval?
A: Yes! Agent shows validation result and confirmation.

═══════════════════════════════════════════════════════════════════════════

🚀 GETTING STARTED
═══════════════════════════════════════════════════════════════════════════

Run the app:
  $ python agents/chat_ui.py
  or
  $ textual run --dev agents/chat_ui.py

Try these requests:
  1. "Improve error handling in orchestrator.py"
  2. "Create a validation utility file"
  3. "Add logging to the main orchestrator module"

═══════════════════════════════════════════════════════════════════════════

📖 For more details, see: INTERACTIVE_FEATURES.md

"""

def print_help():
    """Print the help message."""
    print(HELP_TEXT)

def print_short_help():
    """Print a shorter help summary."""
    print("""
    🎯 ForgeGuard Quick Commands:
    
    YES/Y    → Approve changes
    NO/N     → Reject changes
    SHOW     → Show more details
    HELP     → Full help message
    DIFF     → Show full diff
    
    💾 Backups auto-created in backups/ folder
    🔍 Changes show line numbers + preview
    ✅ All edits are validated afterward
    """)

if __name__ == "__main__":
    print_help()
