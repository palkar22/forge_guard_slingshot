# from memory.repo_index import RepoIndex
# from agents.planner_agent import PlannerAgent
# from agents.coder_agent import CoderAgent
# from agents.reviewer_agent import ReviewerAgent
# from core.llm import ask_llm
# from tools.diff_tools import generate_diff
# from tools.safe_edit import apply_edit, rollback
# from tools.ui import ask_target_file, confirm_edit, request_permission

# from config import AUTO_APPROVE

# class Orchestrator:

#     def __init__(self):

#         self.repo = RepoIndex()
#         self.repo.build()

#         self.planner = PlannerAgent()
#         self.coder = CoderAgent()
#         self.reviewer = ReviewerAgent()

#     def run(self, request):

#         print("\n[Planner]\n")

#         # plan = self.planner.create_plan(request, self.repo)
#         plan = self.planner.create_plan(request, self.repo.repo_path)
#         print(plan)

#         file = ask_target_file("Enter target file path:")

#         if not file:
#             print("No target file provided")
#             return

#         old, new = self.coder.generate_edit(
#             request,
#             file,
#             self.repo.get_context()
#         )

#         diff = generate_diff(old, new, file)

#         # Show diff and ask approval (GUI if available)
#         ok = True

#         if not AUTO_APPROVE:
#             ok = confirm_edit(diff)

#         if not ok:
#             print("Cancelled")
#             return

#         # If file does not exist, request permission to create it
#         import os

#         if not os.path.exists(file):
#             allow = request_permission("create file", file)
#             if not allow:
#                 print("Creation denied")
#                 return

#         backup = apply_edit(file, new)

#         valid = self.reviewer.validate(file)

#         if not valid:

#             rollback(file, backup)
#             print("Rollback complete")

#         else:

#             print("Edit successful")
import os
import json
from typing import Tuple
import re
from memory.repo_index import RepoIndex
from agents.planner_agent import PlannerAgent
from agents.coder_agent import CoderAgent
from agents.reviewer_agent import ReviewerAgent
from agents.terminal_executor import TerminalExecutor
from agents.file_manager import FileManager
from core.llm import ask_llm
from tools.diff_tools import generate_diff
from tools.safe_edit import apply_edit, rollback
from config import AUTO_APPROVE

class Orchestrator:

    def __init__(self):
        # Note: These prints happen during startup in chat_ui.on_mount
        print("⚡ Scanning repository...")
        self.repo = RepoIndex()
        self.repo.build()
        print("✅ Repository indexed")

        self.planner = PlannerAgent()
        self.coder = CoderAgent()
        self.reviewer = ReviewerAgent()
        self.terminal = TerminalExecutor()
        self.file_mgr = FileManager()

    def run(self, request, output_widget=None):

        """
        Runs the agent logic. 
        If output_widget (RichLog) is provided, it routes text there.
        """
        def ui_log(message, style=""):
            if output_widget:
                output_widget.write(message)
            else:
                print(message)

        ui_log("🧠 [italic]Thinking...[/italic]")

        # Step 1: find relevant files automatically
        relevant_files = self.repo.search(request, top_k=5)

        if not relevant_files:
            ui_log("⚠️ [yellow]No specific files found in search. Checking broad context...[/yellow]")
        else:
            ui_log("📂 [bold]Relevant files identified:[/bold]")
            for f in relevant_files:
                ui_log(f"  • {f}")

        # Step 2: get context from those files
        context = self.repo.get_context(files=relevant_files)

        # Step 3: ask LLM what to do
        ui_log("🤖 [blue]Consulting LLM for decision...[/blue]")

        # snippet to ground the LLM in actual repository text
        snippet = ""
        for f in relevant_files:
            content = self.repo.files.get(f, "")
            if request.lower() in content.lower():
                lines2 = content.splitlines()
                for i, l in enumerate(lines2):
                    if request.lower() in l.lower():
                        start = max(0, i-3)
                        end = min(len(lines2), i+4)
                        snippet += "".join(lines2[start:end]) + "..."
                        break
        if snippet:
            ui_log("🔎 [italic]Context snippet from repository:[/italic]")
            ui_log(snippet)

        raw_decision = ask_llm(f"""
You are a coding agent.
User request: {request}
Repository context: {context[:4000]}

Decide:
1. answer_only (if it's a question)
2. edit_file (if a change is requested)

Always return valid JSON and nothing else. Do not precede or follow the JSON with any
explanatory text.
{{
 "mode": "answer_only" or "edit_file",
 "file": "path/to/file",
 "answer": "your text answer here"
}}
""")

        # strip markdown fences and whitespace
        clean_json = raw_decision.replace("```json", "").replace("```", "").strip()
        decision = None
        try:
            decision = json.loads(clean_json)
        except Exception as e:
            ui_log(f"❌ [red]Failed to parse LLM response:[/red] {e}")
            ui_log("🔍 Raw LLM output below for debugging:")
            ui_log(raw_decision)
            m = re.search(r"\{.*\}", raw_decision, re.DOTALL)
            if m:
                try:
                    decision = json.loads(m.group(0))
                    ui_log("✅ Parsed JSON from extracted block.")
                except Exception:
                    ui_log("❌ Still couldn't parse JSON, aborting.")
            return

        # --- MODE: ANSWER ONLY ---
        if decision.get("mode") == "answer_only":
              # log answer and optionally annotate missing filenames
              def annotate_answer(ans: str) -> str:
                  import re
                  extra = ""
                  for m in re.findall(r"[\w\-\./]+\.(py|js|md|txt)", ans):
                      if not os.path.exists(m):
                          candidates = self.repo.search(os.path.basename(m))
                          if candidates:
                              extra += f"\n\n⚠️ file '{m}' not found; possible matches:\n"
                              for c in candidates:
                                  extra += f"  - {c}\n"
                  return ans + extra

              ui_log("💬 [bold green]Answer:[/bold green]")
              answer_text = decision.get("answer", "No answer provided.")
              ui_log(annotate_answer(answer_text))
        # --- MODE: EDIT FILE ---
        file = decision.get("file")
        if not file:
            # ui_log("❌ [red]LLM requested edit but didn't provide a file path.[/red]")
            return
        if not os.path.exists(file):
            ui_log(f"⚠️ [yellow]LLM suggested file '{file}' but it doesn't exist. Searching repository...[/yellow]")
            candidates = self.repo.search(os.path.basename(file))
            if candidates:
                ui_log("📂 Possible matches found:")
                for f in candidates:
                    ui_log(f"  • {f}")
                file = candidates[0]
                ui_log(f"🔁 Falling back to '{file}'")
            else:
                ui_log("❌ No matching files found; cannot proceed.")
                return

        ui_log(f"✏️ [bold]Generating edits for:[/bold] {file}")

        old_code, new_code = self.coder.generate_edit(
            request,
            file,
            context
        )

        diff = generate_diff(old_code, new_code, file)

        ui_log("📄 [bold]Proposed change:[/bold]")
        ui_log(f"```diff\n{diff}\n```")
        # parse diff hunks to make clear which line ranges will be altered
        hunks = []
        for dline in diff.splitlines():
            if dline.startswith("@@"):
                hunks.append(dline)
        if hunks:
            ui_log("\n🔧 Changed hunks (line numbers):")
            for h in hunks:
                ui_log(f"  {h}")
        if not AUTO_APPROVE:
            ui_log("⚠️ [yellow]Manual approval required in terminal.[/yellow]")
            confirm = input(f"Approve edit for {file}? (y/n): ")
            if confirm.lower() != "y":
                ui_log("❌ [red]Edit cancelled by user.[/red]")
                return
            # display detailed change breakdown
            self._show_detailed_changes(file, old_code, new_code, diff, ui_log)

            if not AUTO_APPROVE:
                ui_log("\n[bold yellow]Do you approve these changes?[/bold yellow]")
                ui_log("[dim]Enter YES or NO (case-insensitive):[/dim]")
                confirm = input("\nYour choice: ").strip().lower()
                if confirm not in ["yes", "y"]:
                    ui_log("❌ [red]Edit rejected by user. No changes applied.[/red]")
                    return
                ui_log("✅ [green]Changes approved. Applying...[/green]")

        backup_path = apply_edit(file, new_code)
        ui_log(f"💾 Backup created: {backup_path}")

        ui_log("🔍 [italic]Reviewing changes...[/italic]")
        is_valid = self.reviewer.validate(file)

        if not is_valid:
            rollback(file, backup_path)
            ui_log("⚠️ [red]Validation failed. Rollback complete.[/red]")
        else:
            ui_log(f"✅ [bold green]Edit successful and validated![/bold green]")

        def _show_detailed_changes(self, file: str, old_code: str, new_code: str, diff: str, ui_log) -> None:
            """Display detailed change information with line numbers."""
            old_lines = old_code.split("\n")
            new_lines = new_code.split("\n")

            ui_log("\n[bold cyan]📊 Change Summary[/bold cyan]")
            ui_log(f"File: {file}")
            ui_log(f"Lines: {len(old_lines)} → {len(new_lines)}")
            ui_log(f"Net change: {len(new_lines) - len(old_lines):+d} lines")

            # Extract and show hunk information
            import re
            hunks = re.findall(r"@@\s*(-\d+,?\d*)\s*\+(\d+,?\d*)\s*@@", diff)
        
            ui_log("\n[bold yellow]🔧 Changed sections:[/bold yellow]")
            for old_range, new_range in hunks:
                ui_log(f"  • Old lines {old_range} → New lines {new_range}")

            # Show a preview of changes
            ui_log("\n[bold green]✨ Preview (first 15 changes):[/bold green]")
            added = 0
            removed = 0
            for line in diff.split("\n")[:20]:
                if line.startswith("+") and not line.startswith("+++"):
                    ui_log(f"  [green]+ {line[1:40]}[/green]")
                    added += 1
                elif line.startswith("-") and not line.startswith("---"):
                    ui_log(f"  [red]- {line[1:40]}[/red]")
                    removed += 1

            ui_log(f"\n[dim]Total: {added} additions, {removed} deletions[/dim]")

        def execute_terminal(self, command: str, ui_log) -> Tuple[int, str, str]:
            """
            Execute a terminal command with user approval.
        
            Returns the exit code, stdout, and stderr.
            """
            return self.terminal.execute_with_approval(command, ui_log)

        def create_file(self, path: str, content: str, ui_log) -> bool:
            """Create a new file with content."""
            success, msg = self.file_mgr.create_file(path, content, ui_log)
            return success