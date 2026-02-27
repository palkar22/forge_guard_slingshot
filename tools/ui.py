import os
import sys

def _has_display():
    return os.environ.get("DISPLAY") is not None or sys.platform == "win32"

try:
    if _has_display():
        import tkinter as tk
        from tkinter import simpledialog, messagebox
        TK_AVAILABLE = True
    else:
        TK_AVAILABLE = False
except Exception:
    TK_AVAILABLE = False


def ask_target_file(prompt="Target file:"):
    if TK_AVAILABLE:
        root = tk.Tk()
        root.withdraw()
        ans = simpledialog.askstring("Target file", prompt)
        root.destroy()
        return ans
    else:
        try:
            return input(f"{prompt} ")
        except EOFError:
            return None


def confirm_edit(diff_text, title="Approve change?"):
    if TK_AVAILABLE:
        root = tk.Tk()
        root.withdraw()
        # show a scrollable window with diff
        win = tk.Toplevel()
        win.title(title)
        text = tk.Text(win, wrap="none", width=100, height=30)
        text.insert("1.0", diff_text)
        text.config(state="disabled")
        text.pack(fill="both", expand=True)
        result = messagebox.askyesno(title, "Approve this change?")
        win.destroy()
        root.destroy()
        return result
    else:
        print("\n[Diff Preview]\n")
        print(diff_text)
        try:
            ans = input("Approve change? (yes/no): ")
            return ans.strip().lower() == "yes"
        except EOFError:
            return False


def request_permission(action, file_path=None):
    prompt = f"Allow {action}"
    if file_path:
        prompt += f" on {file_path}?"

    if TK_AVAILABLE:
        root = tk.Tk()
        root.withdraw()
        res = messagebox.askyesno("Permission", prompt)
        root.destroy()
        return res
    else:
        try:
            ans = input(f"{prompt} (yes/no): ")
            return ans.strip().lower() == "yes"
        except EOFError:
            return False
