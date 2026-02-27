

def run_forge_guard(source: str | None = None, print_fn=print):
    """Run the universal Forge-Guard workflow.

    Parameters
    ----------
    source : str | None
        Local path or GitHub URL to analyze.  If ``None`` the function will
        prompt on stdin, otherwise the provided value is used and echoed via
        ``print_fn``.
    print_fn : callable
        Function used to emit lines of output.  The default is the built-in
        ``print`` but callers (e.g. the UI) can pass a custom writer that
        forwards text to a log widget.
    """

    import os
    from tools.git_tools import clone_repo
    from tools.file_tools import list_files, read_file
    from memory.vector_store import save_to_memory
    from agents.onboarding import generate_docs
    from agents.security import scan_security_risks
    from agents.tester import generate_unit_tests
    from agents.explainer import explain_codebase
    from agents.critic import review_code

    # helper that writes via provided callback
    out = print_fn

    out("🚀 --- AMD FORGE-GUARD: UNIVERSAL MODE ---")

    # 1. Clean old reports from previous runs
    reports = ["CODE_REVIEW.md", "TEST_SUITE.md", "EXPLAINER.md", "ARCHITECTURE.md", "INSTALL.md"]
    for r in reports:
        if os.path.exists(r):
            os.remove(r)

    # 2. Determine source URL/path
    if source is None:
        # fall back to interactive input if no source provided
        # ``print_fn`` may or may not echo the prompt; always echo here too.
        out("🔗 Enter Local Path or GitHub URL: ")
        source = input().strip()
    else:
        out(f"🔗 Enter Local Path or GitHub URL: {source}")

    if source.startswith("http"):
        path = clone_repo(source)
    else:
        path = source

    if not os.path.exists(path):
        out("❌ Path not found!")
        return

    # 3. Process Files
    files = list_files(path)
    out(f"📦 Indexing {len(files)} files from {path}...")

    for f in files:
        code = read_file(f)
        save_to_memory(code, f)
        review_code(f, code)

    # 4. Run the Rest of the Suite
    out(scan_security_risks(files))
    out(generate_docs(path))
    out(generate_unit_tests(files))
    out(explain_codebase())

    out("\n" + "=" * 40)
    out(f"✅ ANALYSIS COMPLETE FOR {source}")
    out("=" * 40)


if __name__ == "__main__":
    run_forge_guard()
