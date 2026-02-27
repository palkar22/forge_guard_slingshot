# ForgeGuard AI - New Interactive Features Guide

## Overview

Your ForgeGuard AI agent now has enhanced interactive approval and code editing capabilities. Here's what's new:

---

## 🎯 Feature 1: Interactive Code Change Approval

### When You Request Code Changes:

1. **Agent searches** for relevant files in your repository
2. **LLM decides** if it's a question or code edit
3. **For code edits**, the agent shows:
   - ✏️ **Which file will be changed**
   - 📊 **Change summary** (lines added/removed)
   - 🔧 **Exactly which line ranges** will be modified
   - 📋 **Preview** of the first changes

### Example Output:

```
📂 Relevant files identified:
  • agents/chat_ui.py
  • tools/diagram_tools.py

🤖 Consulting LLM for decision...

🔎 Context snippet from repository:
   125  def on_input_submitted(self, event):
   126      prompt = event.value
   127      self.chat_log.write(f"You: {prompt}")
   ...

✏️ Generating edits for: agents/chat_ui.py

📄 Proposed change:
```diff
-    def on_input_submitted(self, event):
+    @work(thread=True)
+    async def on_input_submitted(self, event):
```

📊 Change Summary
File: agents/chat_ui.py
Lines: 87 → 92
Net change: +5 lines

🔧 Changed sections:
  • Old lines 70,10 → New lines 70,15

✨ Preview (first 15 changes):
  + @work(thread=True)
  + async def on_input_submitted(self, event):
  - def on_input_submitted(self, event):

Do you approve these changes?
Enter YES or NO (case-insensitive):
```

### Your Options:

- Type `YES` or `Y` → Apply the changes
- Type `NO` or `N` → Reject and skip changes
- A **backup** is automatically created before any edit

---

## 📝 Feature 2: Code Snippets with Copy Button

When the agent displays code, you can now:

1. **See line numbers** for easy reference
2. **Get syntax coloring** for Python, JavaScript, etc.
3. **Copy with one click** (in the terminal UI)
4. **Save to file** directly from the snippet

### Example:

```python
   1  def handle_approval(response: str):
   2      """Process user approval response."""
   3      if response.lower() in ["yes", "y"]:
   4          apply_changes()
   5      else:
   6          skip_changes()
```

**Actions:** `📋 Copy` | `💾 Save`

---

## 🖥️ Feature 3: Terminal Command Execution

The agent can now **run shell commands** with your approval.

### When Used:

When you ask for functionality that requires system commands:

```
User: "Can you compile this C project?"

🖥️ Terminal Command:
$ gcc -o myprogram main.c helper.c

🔧 Would you like me to execute this?
Enter YES or NO:
```

### Execution Flow:

1. Agent shows the command
2. You approve or reject
3. Command runs in the background
4. Output is captured and displayed

### Common Commands:

- `pip install package` - Install dependencies
- `npm build` - Build JavaScript projects
- `python script.py` - Run Python scripts
- `git add .` - Git operations

---

## 📄 Feature 4: Automatic File Creation

The agent can **create new files** when needed.

### When Used:

```
User: "Create a test file for my module"

📄 Creating file: tests/test_module.py
Lines: 24

Preview:
   1  import unittest
   2  from module import MyClass
   3  
   4  class TestMyClass(unittest.TestCase):
   ...

Enter YES to create this file:
```

### File Creation Includes:

- ✅ **Automatic directory creation** (creates parent folders if needed)
- 💾 **Backup support** if overwriting
- 🔍 **Preview of first 20 lines**
- 📊 **Line count display**

---

## 🔄 Feature 5: Smart File Search

When the LLM suggests a file that doesn't exist:

```
⚠️ LLM suggested file 'src/mermaid.js' but it doesn't exist.
   Searching repository...

📂 Possible matches found:
  • tools/diagram_tools.py
  • agents/onboarding.py

🔁 Falling back to 'tools/diagram_tools.py'
```

The agent **automatically finds** the most similar file in your repo.

---

## 💡 Usage Examples

### Example 1: Code Improvement

```
User: "Improve the error handling in agents/orchestrator.py"

[Agent searches, finds file, shows diff...]

📊 Change Summary
File: agents/orchestrator.py
Lines: 260 → 285
Net change: +25 lines

🔧 Changed sections:
  • Old lines 140,15 → New lines 140,40

Do you approve these changes?
Enter YES or NO (case-insensitive):
> YES

✅ Changes approved. Applying...
💾 Backup created: backups/orchestrator.py
🔍 Reviewing changes...
✅ Edit successful and validated!
```

### Example 2: Create New Utility

```
User: "Create a validation utility for user input"

📄 Creating file: utils/validators.py
Lines: 42

Preview:
   1  """Input validation utilities."""
   2  
   3  def validate_email(email: str) -> bool:
   4      """Check if email format is valid."""
   ...

Enter YES to create this file:
> YES

✅ File created successfully
File saved to: utils/validators.py
```

### Example 3: Terminal Execution

```
User: "Install the required dependencies"

🖥️ Terminal Command:
$ pip install textual pyperclip

Executing...
✅ Success (exit code: 0)
Output:
Successfully installed textual-0.X.X pyperclip-X.X.X
```

---

## 🎮 Interactive Approval Commands

When asked for approval, use these responses:

| Input | Meaning |
|-------|---------|
| `YES` | Approve and execute |
| `Y` | Approve (short form) |
| `NO` | Reject and cancel |
| `N` | Reject (short form) |
| `SHOW` | Show more details (where applicable) |
| `DIFF` | Show full diff again |

---

## 🛡️ Safety Features

### Automatic Backups

Every file edit is backed up before modification:

```
💾 Backup created: backups/agents/chat_ui.py
```

You can **rollback** manually if needed:

```bash
cp backups/agents/chat_ui.py agents/chat_ui.py
```

### Validation After Edit

After applying changes, the agent:

1. 🔍 **Validates** the new code
2. ⚠️ **Detects syntax errors**
3. 🔄 **Auto-rollbacks** if invalid

```
🔍 Reviewing changes...
✅ Edit successful and validated!
```

---

## 🚀 Starting the Enhanced UI

To use the new interactive features, run:

```bash
# Original UI (still works)
textual run --dev agents/chat_ui.py

# Or the enhanced version
python agents/chat_ui_enhanced.py
```

---

## 📚 Architecture Overview

### New Modules Added:

1. **`approval_widget.py`** - Interactive approval modal
2. **`code_snippet_widget.py`** - Code display with copy button
3. **`terminal_executor.py`** - Safe command execution
4. **`file_manager.py`** - File creation and updates
5. **`chat_ui_enhanced.py`** - Enhanced UI with new features

### How They Work Together:

```
User Input
    ↓
ChatUI (displays prompt)
    ↓
Orchestrator.run()
    ↓
RepoIndex.search() - Find relevant files
    ↓
LLM.ask() - Decide action (edit/answer)
    ↓
IF EDIT:
  ├→ CodeAgent.generate_edit() - Create changes
  ├→ show_detailed_changes() - Display diff
  ├→ Request Approval ← USER APPROVES HERE
  ├→ apply_edit() - Apply changes
  └→ Reviewer.validate() - Check validity
    ↓
IF ANSWER:
  └→ Display answer with file suggestions
    ↓
Chat Log shows results
```

---

## ❓ FAQ

### Q: What if I reject a change?
**A:** No files are modified. You can ask the agent to try again with different instructions.

### Q: Can I see the backup files?
**A:** Yes! They're in the `backups/` folder with the same structure as your repo.

### Q: What happens if a terminal command fails?
**A:** The error is displayed, and no changes are made. You can see the exact error and try again.

### Q: Can the agent create nested directories?
**A:** Yes! When creating a file like `tests/unit/test_module.py`, all parent directories are automatically created.

---

## 🔧 Configuration

To customize behavior, edit `/root/forge-guard/config.py`:

```python
# Set AUTO_APPROVE = False to always require confirmation
AUTO_APPROVE = False

# Timeout for terminal commands (seconds)
TERMINAL_TIMEOUT = 30

# Maximum lines to show in preview
PREVIEW_LINES = 20
```

---

## 📞 Troubleshooting

### Changes not being applied?

Check if `AUTO_APPROVE` is `False` in `config.py`:

```python
AUTO_APPROVE = False  # This requires manual approval
```

### Can't find required files?

The smart search in `RepoIndex.search()` tokenizes your query:

```python
# Searching for "mermaid flowchart" will:
# 1. Look for files containing "mermaid" (score +2 in path, +1 in content)
# 2. Look for files containing "flowchart" (same scoring)
# 3. Return top 5 matches by total score
```

If files still aren't found, check that they're not in `.gitignore`:

```bash
grep "filename" .gitignore
```

---

## ✨ Best Practices

1. **Be specific in requests**
   - ✅ "Add error handling to the authentication module"
   - ❌ "Fix the code"

2. **Review changes carefully** before approving
   - Read the line numbers shown
   - Understand what's being changed

3. **Use terminal commands for installation**
   - Let the agent handle `pip install`, `npm install`, etc.

4. **Create test files** to validate changes
   - Ask the agent to run tests after making changes

5. **Check backups periodically**
   - Don't let the `backups/` folder grow too large

---

## 📖 Next Steps

1. Try requesting a code improvement
2. Review the detailed change summary
3. Approve or reject the changes
4. Ask the agent to create test files
5. Run terminal commands to validate your code

**Happy coding with ForgeGuard AI!** 🚀
