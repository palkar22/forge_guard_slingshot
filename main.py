

from agents.orchestrator import Orchestrator

def main():

    agent = Orchestrator()

    while True:

        prompt = input("\nYou: ")

        if prompt == "exit":
            break

        agent.run(prompt)

if __name__ == "__main__":
    print("AGENT SATARTED")
    main()
# 


# def run_forge_guard():
#     import os
#     from tools.git_tools import clone_repo
#     from tools.file_tools import list_files, read_file
#     from memory.vector_store import save_to_memory
#     from agents.onboarding import generate_docs
#     from agents.security import scan_security_risks
#     from agents.tester import generate_unit_tests
#     from agents.explainer import explain_codebase
#     from agents.critic import review_code

#     print("🚀 --- AMD FORGE-GUARD: UNIVERSAL MODE ---")
#     # 1. Clean old reports from previous runs
#     reports = ["CODE_REVIEW.md", "TEST_SUITE.md", "EXPLAINER.md", "ARCHITECTURE.md", "INSTALL.md"]
#     for r in reports:
#         if os.path.exists(r):
#             os.remove(r)

#     # 2. Get Source (Paste ONLY the URL here)
#     source = input("🔗 Enter Local Path or GitHub URL: ").strip()

#     if source.startswith("http"):
#         path = clone_repo(source)
#     else:
#         path = source

#     if not os.path.exists(path):
#         print("❌ Path not found!")
#         return

#     # 3. Process Files
#     files = list_files(path)
#     print(f"📦 Indexing {len(files)} files from {path}...")

#     for f in files:
#         code = read_file(f)
#         save_to_memory(code, f)
#         review_code(f, code)

#     # 4. Run the Rest of the Suite
#     print(scan_security_risks(files))
#     print(generate_docs(path))
#     print(generate_unit_tests(files))
#     print(explain_codebase())

#     print("
# " + "="*40)
#     print(f"✅ ANALYSIS COMPLETE FOR {source}")
#     print("="*40)

# # if __name__ == "__main__":
# #     run_forge_guard()


# def run_forge_guard():
#     import os
#     from tools.git_tools import clone_repo
#     from tools.file_tools import list_files, read_file
#     from memory.vector_store import save_to_memory
#     from agents.onboarding import generate_docs
#     from agents.security import scan_security_risks
#     from agents.tester import generate_unit_tests
#     from agents.explainer import explain_codebase
#     from agents.critic import review_code

#     print("🚀 --- AMD FORGE-GUARD: UNIVERSAL MODE ---")
#     # 1. Clean old reports from previous runs
#     reports = ["CODE_REVIEW.md", "TEST_SUITE.md", "EXPLAINER.md", "ARCHITECTURE.md", "INSTALL.md"]
#     for r in reports:
#         if os.path.exists(r):
#             os.remove(r)

#     # 2. Get Source (Paste ONLY the URL here)
#     source = input("🔗 Enter Local Path or GitHub URL: ").strip()

#     if source.startswith("http"):
#         path = clone_repo(source)
#     else:
#         path = source

#     if not os.path.exists(path):
#         print("❌ Path not found!")
#         return

#     # 3. Process Files
#     files = list_files(path)
#     print(f"📦 Indexing {len(files)} files from {path}...")

#     for f in files:
#         code = read_file(f)
#         save_to_memory(code, f)
#         review_code(f, code)

#     # 4. Run the Rest of the Suite
#     print(scan_security_risks(files))
#     print(generate_docs(path))
#     print(generate_unit_tests(files))
#     print(explain_codebase())

#     print("
# " + "="*40)
#     print(f"✅ ANALYSIS COMPLETE FOR {source}")
#     print("="*40)

# if __name__ == "__main__":
#     run_forge_guard()
