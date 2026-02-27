# from utils.logger import step, done
# class PlannerAgent:
# 
#     def create_plan(self, request, repo):
# 
#         plan = f"""
# GOAL:
# {request}
# 
# FILES AVAILABLE:
# {list(repo.files.keys())[:20]}
# 
# PLAN:
# 
# 1. Analyze relevant files
# 2. Modify existing functionality
# 3. Avoid unnecessary file creation
# 4. Maintain architecture integrity
# """
# 
#         return plan
import os
from core.llm import ask_llm


class PlannerAgent:
    def __init__(self):
        pass

    def create_plan(self, goal, repo_path):
        print("\n[Planner] Creating plan...")

        files = self._get_files(repo_path)

        context = "\n".join(files[:50])

        prompt = f"""
You are a senior software architect.

GOAL:
{goal}

FILES AVAILABLE:
{context}

Create a step-by-step plan.

Rules:
- Modify existing files when possible
- Avoid unnecessary new files
- Be precise

Return numbered steps only.
"""

        plan = ask_llm(prompt)

        print("\n[Planner] Plan created.\n")

        return plan

    def _get_files(self, repo_path):

        file_list = []

        for root, dirs, files in os.walk(repo_path):
            for file in files:

                if file.endswith((".py", ".js", ".ts", ".md", ".json")):
                    full = os.path.join(root, file)
                    file_list.append(full)

        return file_list
