import io

from help_commit import run_forge_guard


def test_run_forge_guard_missing_path(monkeypatch):
    # Provide a non-existent path and capture output via custom print_fn
    output = []
    def collector(msg=""):
        output.append(str(msg))

    # run with a path that doesn't exist
    run_forge_guard(source="/this/path/does/not/exist", print_fn=collector)

    # ensure the function reported that the path was not found
    assert any("Path not found" in line for line in output)
