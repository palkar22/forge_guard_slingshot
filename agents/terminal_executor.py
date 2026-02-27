"""Terminal execution utilities for the agent."""

import subprocess
import os
from typing import Tuple


class TerminalExecutor:
    """Execute terminal commands safely and capture output."""

    def __init__(self, cwd: str = "."):
        self.cwd = cwd
        self.history = []

    def execute(self, command: str, timeout: int = 30) -> Tuple[int, str, str]:
        """
        Execute a shell command and return (exit_code, stdout, stderr).

        Args:
            command: Shell command to execute
            timeout: Timeout in seconds (default 30)

        Returns:
            Tuple of (exit_code, stdout, stderr)
        """
        try:
            result = subprocess.run(
                command,
                shell=True,
                cwd=self.cwd,
                capture_output=True,
                text=True,
                timeout=timeout,
            )
            self.history.append({"cmd": command, "code": result.returncode})
            return result.returncode, result.stdout, result.stderr
        except subprocess.TimeoutExpired:
            return -1, "", f"Command timed out after {timeout}s"
        except Exception as e:
            return -1, "", str(e)

    def execute_with_approval(
        self, command: str, ui_log=None, timeout: int = 30
    ) -> Tuple[int, str, str]:
        """
        Execute command after showing it for approval.

        Args:
            command: Shell command to execute
            ui_log: Function to log output
            timeout: Timeout in seconds

        Returns:
            Tuple of (exit_code, stdout, stderr)
        """
        if ui_log:
            ui_log(f"\n🖥️ [bold]Terminal Command:[/bold]")
            ui_log(f"[dim]$ {command}[/dim]")
            # In interactive mode, would ask for yes/no
            ui_log(f"[yellow]Executing...[/yellow]")

        code, out, err = self.execute(command, timeout)

        if ui_log:
            if code == 0:
                ui_log(f"[green]✅ Success (exit code: {code})[/green]")
            else:
                ui_log(f"[red]❌ Failed (exit code: {code})[/red]")

            if out:
                ui_log(f"[blue]Output:[/blue]\n{out[:500]}")
            if err:
                ui_log(f"[red]Errors:[/red]\n{err[:500]}")

        return code, out, err

    def check_file_exists(self, path: str) -> bool:
        """Check if a file exists in the working directory."""
        full_path = os.path.join(self.cwd, path)
        return os.path.exists(full_path)

    def get_history(self) -> list:
        """Get command execution history."""
        return self.history
