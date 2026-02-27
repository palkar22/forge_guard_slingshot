import difflib

def generate_diff(old, new, file):

    diff = difflib.unified_diff(
        old.splitlines(),
        new.splitlines(),
        fromfile=f"{file} (old)",
        tofile=f"{file} (new)",
        lineterm=""
    )

    return "\n".join(diff)