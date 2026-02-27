"""File creation and management utilities for the agent."""

import os
from pathlib import Path
from typing import Optional, Tuple


class FileManager:
    """Manage file creation and modifications."""

    def __init__(self, base_dir: str = "."):
        self.base_dir = base_dir

    def create_file(
        self, path: str, content: str, ui_log=None, request_approval: bool = True
    ) -> Tuple[bool, str]:
        """
        Create a new file with content.

        Args:
            path: Relative path to the file
            content: File content
            ui_log: Function to log output
            request_approval: Whether to show content for approval first

        Returns:
            Tuple of (success, message)
        """
        full_path = os.path.join(self.base_dir, path)
        
        # Show file creation request
        if ui_log:
            ui_log(f"\n📄 [bold]Creating file:[/bold] {path}")
            ui_log(f"[dim]Lines: {len(content.splitlines())}[/dim]")
            
            # Show first 20 lines as preview
            preview_lines = content.splitlines()[:20]
            ui_log("[yellow]Preview:[/yellow]")
            for i, line in enumerate(preview_lines, 1):
                ui_log(f"  {i:3d} {line}")
            
            if len(content.splitlines()) > 20:
                ui_log(f"  ... +{len(content.splitlines()) - 20} more lines")

        # Create parent directories if needed
        os.makedirs(os.path.dirname(full_path), exist_ok=True)

        # Request approval if required
        if request_approval:
            # Show explicit prompt in terminal if ui_log is provided
            if ui_log:
                ui_log("\n[bold]Create this file?[/bold] Enter YES to confirm, NO to cancel.")
            try:
                choice = input("Create file (YES/NO): ").strip().lower()
            except Exception:
                choice = "no"

            if choice not in ("yes", "y"):
                if ui_log:
                    ui_log("[red]File creation cancelled by user.[/red]")
                return False, "User cancelled"

        try:
            with open(full_path, "w") as f:
                f.write(content)
            
            if ui_log:
                ui_log(f"[green]✅ File created successfully[/green]")
            
            return True, f"Created {path}"
        except Exception as e:
            if ui_log:
                ui_log(f"[red]❌ Error creating file: {e}[/red]")
            return False, str(e)

    def update_file(
        self, path: str, new_content: str, ui_log=None
    ) -> Tuple[bool, str]:
        """
        Update an existing file.

        Args:
            path: Relative path to the file
            new_content: New file content
            ui_log: Function to log output

        Returns:
            Tuple of (success, message)
        """
        full_path = os.path.join(self.base_dir, path)

        if not os.path.exists(full_path):
            return False, f"File not found: {path}"

        # Show diff
        try:
            old_content = Path(full_path).read_text()
            old_lines = old_content.splitlines()
            new_lines = new_content.splitlines()

            if ui_log:
                ui_log(f"\n📝 [bold]Updating file:[/bold] {path}")
                ui_log(
                    f"[dim]{len(old_lines)} → {len(new_lines)} lines[/dim]"
                )

            # Request approval before overwriting
            try:
                if ui_log:
                    ui_log("\n[bold]Apply this update?[/bold] Enter YES to confirm, NO to cancel.")
                choice = input("Update file (YES/NO): ").strip().lower()
            except Exception:
                choice = "no"

            if choice not in ("yes", "y"):
                if ui_log:
                    ui_log("[red]Update cancelled by user.[/red]")
                return False, "User cancelled"

            # Backup
            backup_path = f"{full_path}.backup"
            Path(backup_path).write_text(old_content)
            Path(full_path).write_text(new_content)
            
            if ui_log:
                ui_log(f"[green]✅ File updated[/green]")
                ui_log(f"[dim]Backup: {backup_path}[/dim]")

            return True, f"Updated {path}"
        except Exception as e:
            if ui_log:
                ui_log(f"[red]❌ Error updating file: {e}[/red]")
            return False, str(e)

    def file_exists(self, path: str) -> bool:
        """Check if a file exists."""
        full_path = os.path.join(self.base_dir, path)
        return os.path.exists(full_path)

    def read_file(self, path: str) -> Optional[str]:
        """Read file content."""
        full_path = os.path.join(self.base_dir, path)
        try:
            return Path(full_path).read_text()
        except Exception:
            return None

    def list_files(self, pattern: str = "*") -> list:
        """List files matching pattern."""
        from pathlib import Path

        base = Path(self.base_dir)
        return [str(p.relative_to(base)) for p in base.glob(pattern)]
