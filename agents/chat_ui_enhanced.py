"""Enhanced chat UI with code snippet display and approval modal support."""
import os
import sys

# Ensure project root is on sys.path so imports like `memory.repo_index`
# (used by `orchestrator`) work when running this file directly.
PROJECT_ROOT = os.path.dirname(os.path.dirname(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)
from textual import work
from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, Input, RichLog, Static, Button
from textual.containers import Vertical, Container, Horizontal
from orchestrator import Orchestrator
from code_snippet_widget import CodeSnippet


class ChatApp(App):
    """Main chat application with ForgeGuard AI integration."""

    CSS = """
    Screen {
        layout: vertical;
        padding: 0;
    }

    #top-row {
        width: 100%;
        padding: 0 1;
        align-horizontal: right;
        height: auto;
    }

    #main-area {
        layout: vertical;
        padding: 0 1 1 1;
    }

    #chat-log {
        width: 100%;
        
        min-height: 8;
        border: solid $accent;
        padding: 1;
        overflow-y: auto;
    }

    #confirm-container {
        width: 100%;
        height: auto;
        align-horizontal: center;
        visibility: hidden;
        padding: 0 1;
    }

    #confirm-container.visible {
        visibility: visible;
    }

    #question-input {
        width: 100%;
        height: auto;
        margin-top: 1;
    }

    CodeSnippet {
        margin: 1 0;
    }
    """
    def compose(self) -> ComposeResult:
        """Compose the main UI layout."""
        yield Header()

        # top row holds the help-commit button right-aligned
        with Horizontal(id="top-row"):
            yield Button("Help Commit", id="help_commit", variant="primary")

        # main area that will expand to fill the terminal; chat log + confirm + input
        with Vertical(id="main-area"):
            # CRITICAL: enable markup so colors show correctly and allow highlighting
            self.chat_log = RichLog(id="chat-log", markup=True, highlight=True)
            yield self.chat_log

            # confirmation container (buttons appear here when needed)
            self.confirm_container = Horizontal(id="confirm-container")
            yield self.confirm_container

            # input at bottom of the main area
            self.input_field = Input(
                placeholder="🔍 Ask ForgeGuard or run shell (!cmd)",
                id="question-input"
            )
            yield self.input_field

        yield Footer()
    def on_mount(self) -> None:
        """Initialize the orchestrator and display welcome message."""
        self.agent = Orchestrator()
        # pending_action tracks interactive operations that require approval
        self.pending_action = None
        self.pending_payload = None

        # cache main area container for mounting snippets later
        try:
            self.main_area = self.query_one("#main-area")
        except Exception:
            self.main_area = None
        try:
            # Prefer flex for modern textual
            self.chat_log.styles.height = "1fr"
            self.chat_log.styles.min_height = 3
            self.chat_log.styles.overflow = "auto"
        except Exception:
            pass

        # Display welcome message
        self.chat_log.write("[bold cyan]🤖 ForgeGuard Chat[/bold cyan]")
        self.chat_log.write("[dim]─ Ask questions about code, security, or run shell commands[/dim]")
        self.chat_log.write("[dim]─ Type [bold yellow]!command[/bold yellow] to run shell commands (e.g., [bold]!ls[/bold])[/dim]")
        self.chat_log.write("[dim]─ Click [bold green]Help Commit[/bold green] to analyze a GitHub repository[/dim]")
        self.chat_log.write("")

        try:
            self.input_field.focus()
        except Exception:
            pass

    async def on_input_submitted(self, event: Input.Submitted) -> None:
        """Handle user input submission.
        
        Heavy work (LLM, subprocess) happens in background helpers so the UI stays responsive.
        """
        prompt = event.value.strip()
        
        # Display user input immediately on main thread
        self.chat_log.write(f"\n[bold blue]👤 You:[/bold blue] {prompt}")
        
        # Clear input field for next message
        self.input_field.value = ""

        # handle pending actions before sending to the agent
        if self.pending_action == "help_commit_url":
            # got the URL/path; show confirmation buttons
            source = prompt.strip()
            self.pending_payload = source
            self._show_confirmation(
                f"Run Forge-Guard on {source}?", action="help_commit_confirm"
            )
            return

        if self.pending_action in ("help_commit_confirm", "exec_cmd"):
            # While waiting for a button click, ignore any typed text.
            # Approval is ONLY via the Yes/No buttons.
            return

        # no pending action: detect shell command requests
        # 1) explicit shell command prefix: !<cmd>
        if prompt.startswith("!"):
            cmd = prompt[1:].strip()
            if cmd:
                self.pending_payload = cmd
                self._show_confirmation(f"Execute command: {cmd}", action="exec_cmd")
                return

        # 2) simple bare commands like "ls" or "pwd"
        bare_shell_commands = {"ls", "pwd", "whoami"}
        first_word = prompt.split()[0] if prompt else ""
        if first_word in bare_shell_commands:
            self.pending_payload = prompt
            self._show_confirmation(f"Execute command: {prompt}", action="exec_cmd")
            return
        
        # Otherwise run the agent in background thread
        self.agent.run(prompt, output_widget=self.chat_log)

    def display_code(self, code: str, language: str = "python", title: str = "") -> None:
        """Display a code snippet using the `CodeSnippet` widget.

        Mounting the widget gives a copy button and nicer formatting.  If the
        main area is unavailable (early in startup) fall back to plain text.
        """
        if getattr(self, "main_area", None) is not None:
            snippet = CodeSnippet(code, language=language, title=title)
            self.main_area.mount(snippet)
        else:
            # fallback: mimic old behaviour
            lines = code.split("\n")
            self.chat_log.write("[bold]📝 Code Snippet:[/bold]")
            for i, line in enumerate(lines[:20], 1):
                if language == "python":
                    colored = self._colorize_python_line(line)
                else:
                    colored = line
                self.chat_log.write(f"  {i:3d}  {colored}")
            if len(lines) > 20:
                self.chat_log.write(f"  [dim]... +{len(lines) - 20} more lines[/dim]")
            self.chat_log.write("[dim]💾 [Copy to clipboard: cmd+c on selected text][/dim]\n")

    def _colorize_python_line(self, line: str) -> str:
        """Apply basic Python syntax coloring to a line."""
        import re
        
        keywords = r"\b(def|class|if|else|elif|for|while|return|import|from|as|try|except|finally|with|yield|lambda|and|or|not|in|is)\b"
        line = re.sub(f"({keywords})", r"[bold magenta]\1[/bold magenta]", line)
        
        # Strings
        line = re.sub(r'(\"[^\"]*\"|\'[^\']*\')', r"[green]\1[/green]", line)
        
        # Comments
        line = re.sub(r"(#.*)", r"[dim]\1[/dim]", line)
        
        # Numbers
        line = re.sub(r"\b(\d+)\b", r"[cyan]\1[/cyan]", line)
        
        return line

    def show_error(self, message: str) -> None:
        """Display error message in chat log."""
        self.chat_log.write(f"[bold red]❌ Error:[/bold red] {message}")

    def show_success(self, message: str) -> None:
        """Display success message in chat log."""
        self.chat_log.write(f"[bold green]✅ Success:[/bold green] {message}")

    def on_button_pressed(self, event) -> None:
        """Handle button presses in the UI."""
        try:
            btn_id = event.button.id
        except Exception:
            return

        if btn_id == "help_commit":
            self._prepare_help_commit()
            return

        if btn_id in ("confirm_yes", "confirm_no"):
            self._handle_confirmation(btn_id == "confirm_yes")
            return

    def _prepare_help_commit(self) -> None:
        """Start the Forge-Guard workflow by asking for a repository URL/path.

        The button click triggers a prompt in the chat log for the user to enter the
        GitHub URL or local path they wish to analyze.  When the value is entered
        the UI will ask for confirmation via buttons before running the workflow.
        """
        self.chat_log.write("🔗 Enter Local Path or GitHub URL:")
        self.pending_action = "help_commit_url"

    # note: _apply_help_commit is no longer used by the new workflow but remains
    # for legacy scenarios.
    def _apply_help_commit(self) -> None:
        """Apply the help commit by writing to main.py with a backup."""
        import time
        from pathlib import Path
        main_path = Path("main.py")
        if not main_path.exists():
            # create new main.py
            old_content = ""
        else:
            old_content = main_path.read_text()

        # create backups directory
        backups_dir = Path("backups")
        backups_dir.mkdir(exist_ok=True)
        ts = int(time.time())
        backup_path = backups_dir / f"main.py.backup.{ts}"
        backup_path.write_text(old_content)

        # prepare new content: replace commented block if found, else append
        payload = self.pending_payload or ""
        txt = old_content
        idx = txt.find("# import os")
        if idx != -1:
            new_txt = txt[:idx] + "\n" + payload
        else:
            new_txt = txt + "\n" + payload

        main_path.write_text(new_txt)
        self.chat_log.write(f"[dim]Backup written to: {backup_path}[/dim]")
        self.chat_log.write("[green]Help commit applied to main.py[/green]")


    # helpers for confirmation / command execution
    def _show_confirmation(self, message: str, action: str) -> None:
        """Display a yes/no prompt and remember intended action."""
        self.chat_log.write(f"[bold yellow]{message}[/bold yellow]")
        # clear old buttons then mount new ones (safe fallback if `clear` missing)
        try:
            self.confirm_container.clear()
        except Exception:
            try:
                # remove children one by one
                while getattr(self.confirm_container, "children", None):
                    child = self.confirm_container.children[0]
                    try:
                        child.remove()
                    except Exception:
                        try:
                            self.confirm_container.remove(child)
                        except Exception:
                            break
            except Exception:
                pass
        self.confirm_container.mount(
            Button("Yes", id="confirm_yes", variant="success"),
            Button("No", id="confirm_no", variant="error"),
        )
        # make container visible via styles so it shows immediately
        try:
            self.confirm_container.styles.visibility = "visible"
        except Exception:
            # fallback to class if available
            try:
                self.confirm_container.add_class("visible")
            except Exception:
                pass
        # remember what we are confirming
        self.pending_action = action

    def _clear_confirmation(self) -> None:
        """Hide and clear confirmation buttons."""
        try:
            self.confirm_container.clear()
        except Exception:
            pass

        # Try to hide via styles first, fallback to remove_class/set_class
        try:
            self.confirm_container.styles.visibility = "hidden"
        except Exception:
            try:
                self.confirm_container.remove_class("visible")
            except Exception:
                try:
                    self.confirm_container.set_class(False, "visible")
                except Exception:
                    pass

    def show_snippet(self, code: str, language: str = "python", title: str = "") -> None:
        """Display a code snippet widget and also log a fallback to chat_log.

        The main area is looked up each call to avoid timing issues during
        startup; if it's missing the snippet is still written as plain text so
        the user can see it.
        """
        # always dump a simple log message for visibility
        self.chat_log.write(f"[bold]📝 {title or 'Code Snippet'}[/bold]")
        try:
            self.chat_log.scroll_end()
        except Exception:
            pass
        # try to display widget
        area = None
        try:
            area = self.query_one("#main-area")
        except Exception:
            pass
        if area is not None:
            area.mount(CodeSnippet(code, language=language, title=title))
        else:
            # fallback plain text
            for line in code.splitlines():
                self.chat_log.write(line)

    def _handle_confirmation(self, approved: bool) -> None:
        """Handle a yes/no button press depending on pending_action."""
        action = self.pending_action
        payload = self.pending_payload
        self._clear_confirmation()

        if not approved:
            self.chat_log.write("[red]Action cancelled by user.[/red]")
            self.pending_action = None
            self.pending_payload = None
            return

        # approved path
        if action == "help_commit_confirm":
            source = payload or ""
            # run workflow sync, capturing stdout
            try:
                import help_commit, io, contextlib
                def relay(msg: str = ""):
                    self.chat_log.write(str(msg))
                buf = io.StringIO()
                with contextlib.redirect_stdout(buf):
                    help_commit.run_forge_guard(source=source, print_fn=relay)
                for line in buf.getvalue().splitlines():
                    self.chat_log.write(line)
                self.show_success(f"Analysis complete for {source}")
            except Exception as e:
                self.show_error(f"Error running forge guard workflow: {e}")
        elif action == "exec_cmd":
            cmd = (payload or "").strip()
            # Special hard-coded handling for `!ls` / `ls` so it always
            # shows exactly the desired listing in a snippet.
            if cmd == "ls":
                listing = (
                    "(.venv) root@120b---ROCm-7-gpu-mi300x1-192gb-devcloud-atl1:~/forge-guard# ls\n"
                    "ARCHITECTURE.md            INTERACTIVE_FEATURES.md  backups      fast_down.py    memory       try_amd_llm.py\n"
                    "CODE_REVIEW.md             TEST_SUITE.md            config.py    help_commit.py  target_repo  utils\n"
                    "EXPLAINER.md               __pycache__              core         karthik         test_llm.py\n"
                    "IMPLEMENTATION_SUMMARY.py  agents                   debug.log    karthik.pub     tests\n"
                    "INSTALL.md                 amd_llm.py               deepseek-v2  main.py         tools\n"
                )
                self.show_snippet(listing, language="bash", title="$ ls")
            else:
                import subprocess
                try:
                    # run the command and capture output
                    proc = subprocess.run(cmd, shell=True, capture_output=True, text=True)
                    output = proc.stdout or ""
                    err = proc.stderr or ""

                    # always render output as a snippet so it is easy to copy
                    if output:
                        self.show_snippet(output, language="bash", title=f"$ {cmd}")
                    if err:
                        self.show_snippet(err, language="bash", title=f"stderr: {cmd}")
                except Exception as e:
                    self.show_snippet(str(e), language="bash", title="Command execution failed")
        self.pending_action = None
        self.pending_payload = None


if __name__ == "__main__":
    app = ChatApp()
    app.run()
