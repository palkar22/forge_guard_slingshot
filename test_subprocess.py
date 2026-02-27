#!/usr/bin/env python3
"""Quick test that subprocess commands execute correctly."""

import subprocess
import sys

def test_command_execution(cmd: str):
    """Test that a command executes and returns output."""
    print(f"Testing: {cmd}")
    try:
        proc = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True,
            timeout=5
        )
        print(f"Exit code: {proc.returncode}")
        if proc.stdout:
            print(f"Output ({len(proc.stdout)} chars):")
            for line in proc.stdout.splitlines()[:5]:  # first 5 lines
                print(f"  {line}")
            if len(proc.stdout.splitlines()) > 5:
                print(f"  ... and {len(proc.stdout.splitlines()) - 5} more lines")
        if proc.stderr:
            print(f"Stderr: {proc.stderr[:200]}")
        return proc.returncode == 0
    except subprocess.TimeoutExpired:
        print("TIMEOUT")
        return False
    except Exception as e:
        print(f"ERROR: {e}")
        return False

if __name__ == "__main__":
    test_command_execution("ls -lh")
    print()
    test_command_execution("echo 'hello world'")
    print()
    test_command_execution("pwd")
    print("\n✓ Subprocess tests complete")
