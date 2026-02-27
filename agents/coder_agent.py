from tools.repo_tools import read_file

# class CoderAgent:
# 
#     def generate_edit(self, request, file, context):
# 
#         old_code = read_file(file)
# 
#         # Replace with real LLM later
#         new_code = old_code + "\n# Modified by Autonomous Agent\n"
# 
#         return old_code, new_code
import os
import difflib
from core.llm import ask_llm
import re


class CoderAgent:

    def __init__(self):
        pass

    def execute_plan(self, plan, repo_path):

        print("\n[Coder] Executing plan...")

        files = self._get_all_files(repo_path)

        for file_path in files:

            print(f"[Coder] Checking {file_path}")

            original_code = self._read_file(file_path)

            prompt = f"""
You are an expert software engineer.

PLAN:
{plan}

FILE PATH:
{file_path}

FILE CONTENT:
{original_code}

TASK:
Modify this file ONLY if needed.

Rules:
- Improve functionality
- Fix bugs
- Do not break working code
- Return FULL updated file
- If no change needed, return EXACT SAME CODE
"""

            updated_code = ask_llm(prompt)

            if not updated_code.strip():
                continue

            if updated_code.strip() != original_code.strip():

                print(f"[Coder] Updating {file_path}")

                self._show_diff(original_code, updated_code)

                self._write_file(file_path, updated_code)

        print("\n[Coder] Plan execution completed.")

    def _get_all_files(self, repo_path):

        file_list = []

        for root, dirs, files in os.walk(repo_path):
            for file in files:

                if file.endswith((".py", ".js", ".ts")):
                    file_list.append(os.path.join(root, file))

        return file_list

    def _read_file(self, path):

        try:
            with open(path, "r", encoding="utf-8") as f:
                return f.read()
        except:
            return ""

    def _write_file(self, path, content):

        with open(path, "w", encoding="utf-8") as f:
            f.write(content)

    def _show_diff(self, old, new):

        diff = difflib.unified_diff(
            old.splitlines(),
            new.splitlines(),
            lineterm=""
        )

        print("\n".join(diff))

    def generate_edit(self, request, file_path, context):

        print(f"\n[Coder] Generating edit for {file_path}...")

        try:
            original_code = read_file(file_path)
        except Exception:
            original_code = self._read_file(file_path)

        # Reduce repository context to a files-only summary to avoid oversized prompts
        repo_summary = ""

        if context:
            lines = context.splitlines()
            files = [l[len("FILE: "):].strip() for l in lines if l.startswith("FILE: ")]
            repo_summary = "\n".join(files[:200])

        prompt = f"""
You are an expert software engineer.

GOAL:
{request}

FILE PATH:
{file_path}

FILE CONTENT:
{original_code}

REPOSITORY FILES (first 200):
{repo_summary}

TASK:
Return the full updated file content that accomplishes the GOAL.

Rules:
- Only modify this file unless absolutely necessary.
- If no change is needed, return the original file exactly.
- Preserve formatting and imports.
"""

        updated_code = ask_llm(prompt)

        if not updated_code or not updated_code.strip():
            return original_code, original_code

        # If the LLM returned a fenced code block, extract its contents
        m = re.search(r"```(?:[a-zA-Z0-9_-]+)?\n(.*)```", updated_code, flags=re.S)
        if m:
            updated_code = m.group(1).strip()

        updated_code = updated_code.strip()

        # If target is a Python file, do a quick syntax check and abort if invalid
        if file_path.endswith(".py"):
            try:
                compile(updated_code, file_path, 'exec')
            except Exception as e:
                print(f"[Coder] Validation error: {e}")
                return original_code, original_code

        return original_code, updated_code
