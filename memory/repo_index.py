# from tools.repo_tools import read_repo
# from utils.logger import step, done, log
# class RepoIndex:

#     def __init__(self, root="."):
#         self.root = root
#         self.repo_path = root
#         self.files = {}

#     def build(self):
    
#         step("Scanning repository")
    
#         self.files = read_repo(self.root)
    
#         log(f"Found {len(self.files)} files")
    
#         step("Indexing files")
    
#         for i, f in enumerate(self.files):
#             print(f"Indexing {i+1}/{len(self.files)}: {f}", end="\r")
    
#         done("Repository indexed")
#     def get_context(self):

#         context = ""

#         for path, code in self.files.items():

#             context += f"\nFILE: {path}\n{code}\n"

#         return context

from tools.repo_tools import read_repo
from utils.logger import step, done, log

class RepoIndex:
    def __init__(self, root="."):
        self.root = root
        self.repo_path = root
        self.files = {}

    def build(self):
        step("Scanning repository")
        self.files = read_repo(self.root)
        log(f"Found {len(self.files)} files")
        done("Repository indexed")

    # ADD THIS METHOD
    def search(self, query, top_k=5):
        """Search repository for relevant files.

        The original implementation looked for the full query string.  That's
        rarely what you want when the user asks a question; instead we split the
        request into words and score each file by how many tokens it contains.
        Files with the query terms in their path are weighted higher.
        """
        query = query.lower()
        # split into alphanumeric tokens and filter out trivial stopwords
        import re
        tokens = re.findall(r"\w+", query)
        STOP = {"the","is","a","an","where","what","how","why","to","of","for","in","on","and","or","by","with","from","this","that"}
        tokens = [t for t in tokens if t not in STOP and len(t) > 2]
        scores = {}
        for path, content in self.files.items():
            score = 0
            plower = path.lower()
            clower = content.lower()
            for t in tokens:
                if t in plower:
                    score += 2
                if t in clower:
                    score += 1
            if score:
                scores[path] = score
        # sort by score descending
        sorted_paths = sorted(scores.keys(), key=lambda p: scores[p], reverse=True)
        return sorted_paths[:top_k]

    # UPDATE THIS METHOD TO ACCEPT 'files'
    def get_context(self, files=None):
        context = ""
        # If specific files are requested, use them; otherwise, use all
        target_files = files if files is not None else self.files.keys()

        for path in target_files:
            if path in self.files:
                code = self.files[path]
                context += f"\nFILE: {path}\n{code}\n"
        return context