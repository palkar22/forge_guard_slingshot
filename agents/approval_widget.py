"""Interactive approval widget for code changes."""

from textual.app import ComposeResult
from textual.widgets import Static, Button, Label
from textual.containers import Container, Horizontal, Vertical
from textual.reactive import reactive


class DiffViewer(Static):
    """Display a colored diff with line numbers."""

    DEFAULT_CSS = """
    DiffViewer {
        width: 100%;
        height: auto;
        border: solid $accent;
        padding: 1;
    }
    """

    def __init__(self, diff_text: str, filename: str):
        super().__init__()
        self.diff_text = diff_text
        self.filename = filename

    def render(self) -> str:
        lines = self.diff_text.split("\n")
        output = [f"📄 File: {self.filename}\n"]
        
        for i, line in enumerate(lines[:30], 1):  # Show first 30 lines
            if line.startswith("+"):
                output.append(f"[green]{i:3d} ✓ {line}[/green]")
            elif line.startswith("-"):
                output.append(f"[red]{i:3d} ✗ {line}[/red]")
            elif line.startswith("@@"):
                output.append(f"[yellow]{line}[/yellow]")
            else:
                output.append(f"    {i:3d}   {line}")
        
        if len(lines) > 30:
            output.append(f"\n[dim]... ({len(lines) - 30} more lines)[/dim]")
        
        return "\n".join(output)


class ApprovalModal(Container):
    """Interactive approval modal for code changes."""

    DEFAULT_CSS = """
    ApprovalModal {
        width: 100%;
        height: auto;
        border: thick $accent;
        padding: 1;
    }

    ApprovalModal Label {
        width: 100%;
        margin-bottom: 1;
    }

    ApprovalModal > Vertical {
        width: 100%;
    }

    ApprovalModal Horizontal {
        width: 1fr;
        height: auto;
        margin-top: 1;
    }

    ApprovalModal Button {
        margin: 0 1;
    }
    """

    def compose(self) -> ComposeResult:
        """Compose the modal."""
        with Vertical():
            yield Label("🔍 [bold yellow]Code Change Review[/bold yellow]")
            yield Label(
                "[dim]Review the changes below. Press [bold]Y[/bold] to approve "
                "or [bold]N[/bold] to reject.[/dim]"
            )
            yield Static("")  # spacer
            yield DiffViewer(self.diff_text, self.filename)
            with Horizontal():
                yield Button("✅ Approve (Y)", id="approve", variant="success")
                yield Button("❌ Reject (N)", id="reject", variant="error")

    def __init__(self, diff_text: str, filename: str, line_info: str = ""):
        super().__init__()
        self.diff_text = diff_text
        self.filename = filename
        self.line_info = line_info
        self.approved = False

    def on_button_pressed(self, event: Button.Pressed) -> None:
        """Handle button presses."""
        if event.button.id == "approve":
            self.approved = True
            self.post_message(self.ApprovalDecision(True))
        elif event.button.id == "reject":
            self.approved = False
            self.post_message(self.ApprovalDecision(False))

    class ApprovalDecision(Button.Pressed):
        """Posted when user makes approval decision."""
        def __init__(self, approved: bool):
            self.approved = approved
            super().__init__(Button(id=""))
