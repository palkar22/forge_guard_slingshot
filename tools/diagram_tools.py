def generate_mermaid_flow(repo_structure):
    # Example logic: The agent identifies 'app.py' calls 'db.py'
    mermaid_code = """
    graph TD
    A[User Request] --> B(app.py: Router)
    B --> C{Authentication}
    C -- Success --> D[db.py: Query]
    C -- Failure --> E[Error Page]
    """
    with open("ARCHITECTURE.md", "w") as f:
        f.write(f"### System Flow\n\n```mermaid\n{mermaid_code}\n```")
    return "Flowchart generated in ARCHITECTURE.md"
