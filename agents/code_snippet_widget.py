"""Code snippet display widget with copy functionality."""

from textual.app import ComposeResult
from textual.widgets import Static, Button
from textual.containers import Container, Horizontal
from textual import work
import pyperclip


class CodeSnippet(Container):
    """Display code with syntax highlighting and copy button."""

    DEFAULT_CSS = """
    CodeSnippet {
        width: 100%;
        height: auto;
        border: solid $panel;
        padding: 1;
        background: $surface;
    }

    CodeSnippet > Horizontal {
        width: 100%;
        height: auto;
        margin-bottom: 1;
    }

    CodeSnippet Button {
        margin-right: 1;
    }

    CodeSnippet .code-content {
        width: 100%;
        overflow: auto;
        padding: 1;
        background: $panel;
    }
    """

    def __init__(self, code: str, language: str = "python", title: str = ""):
        super().__init__()
        self.code = code
        self.language = language
        self.title = title

    def compose(self) -> ComposeResult:
        """Compose the snippet widget."""
        with Horizontal():
            if self.title:
                yield Static(f"[bold]{self.title}[/bold]")
            yield Button("📋 Copy", id="copy_btn", variant="primary")
            yield Button("💾 Save", id="save_btn", variant="warning")

        yield Static(self._format_code(), classes="code-content")

    def _format_code(self) -> str:
        """Format code with line numbers and syntax coloring."""
        lines = self.code.split("\n")
        output = []
        
        for i, line in enumerate(lines, 1):
            # Simple syntax coloring for Python
            if self.language == "python":
                colored_line = self._colorize_python(line)
            else:
                colored_line = line

            output.append(f"[dim]{i:3d}[/dim] {colored_line}")
        
        return "\n".join(output)

    def _colorize_python(self, line: str) -> str:
        """Apply basic Python syntax coloring."""
        import re
        
        # Keywords
        keywords = r"\b(def|class|if|else|elif|for|while|return|import|from|as|try|except|finally|with|yield|lambda|and|or|not|in|is)\b"
        line = re.sub(f"({keywords})", r"[bold magenta]\1[/bold magenta]", line)
        
        # Strings
        line = re.sub(r'(\"[^\"]*\"|\'[^\']*\')', r"[green]\1[/green]", line)
        
        # Comments
        line = re.sub(r"(#.*)", r"[dim]\1[/dim]", line)
        
        # Numbers
        line = re.sub(r"\b(\d+)\b", r"[cyan]\1[/cyan]", line)
        
        return line

    def on_button_pressed(self, event) -> None:
        """Handle button presses."""
        if event.button.id == "copy_btn":
            self._copy_to_clipboard()
        elif event.button.id == "save_btn":
            self._open_save_dialog()

    @work(thread=True)
    def _copy_to_clipboard(self) -> None:
        """Copy code to clipboard."""
        try:
            pyperclip.copy(self.code)
            self.log("Code copied to clipboard")
        except Exception as e:
            self.log(f"Error copying: {e}")

    def _open_save_dialog(self) -> None:
        """Open dialog to save code to file."""
        # This would open a file picker - simplified for now
        self.log("Save functionality coming soon")
