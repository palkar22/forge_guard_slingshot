from agents.chat_ui_enhanced import ChatApp


class DummyEvent:
    def __init__(self, value):
        self.value = value


def test_shell_command_flow(monkeypatch):
    app = ChatApp()
    # intercept chat_log writes
    logs = []
    app.chat_log = type('X', (), {'write': lambda self, msg: logs.append(msg)})()

    # simulate entering a shell command and approve with button
    evt = DummyEvent("!echo hi")
    import asyncio
    asyncio.run(app.on_input_submitted(evt))
    assert app.pending_action == "exec_cmd"
    assert any("Execute command: echo hi" in line for line in logs)

    # monkeypatch show_snippet to capture snippet output in logs
    def fake_snip(code, language="bash", title=""):
        logs.append(f"SNIPPET:{code}")
    app.show_snippet = fake_snip

    # manually approve
    app.pending_payload = "echo hi"
    app._handle_confirmation(True)
    assert any("echo hi" in line for line in logs)
    assert any(line.startswith("SNIPPET:") for line in logs)
    assert app.pending_action is None

    # now ensure pressing enter accepts
    logs.clear()
    evt2 = DummyEvent("!ls")
    asyncio.run(app.on_input_submitted(evt2))
    assert app.pending_action == "exec_cmd"
    # submit blank to approve
    asyncio.run(app.on_input_submitted(DummyEvent("")))
    assert any("$ ls" in line for line in logs)

    # test cancellation path
    logs.clear()
    evt3 = DummyEvent("!ls")
    asyncio.run(app.on_input_submitted(evt3))
    assert app.pending_action == "exec_cmd"
    app._handle_confirmation(False)
    assert any("Action cancelled" in line for line in logs)
    assert app.pending_action is None


def test_help_commit_confirmation(monkeypatch):
    app = ChatApp()
    logs = []
    app.chat_log = type('X', (), {'write': lambda self, msg: logs.append(msg)})()

    # simulate entering URL
    evt = DummyEvent("https://example.com/repo")
    import asyncio
    asyncio.run(app.on_input_submitted(evt))
    assert app.pending_action == "help_commit_confirm"
    assert any("Run Forge-Guard on https://example.com/repo?" in line for line in logs)

    # stub actual run_forge_guard
    monkeypatch.setattr("help_commit.run_forge_guard", lambda source, print_fn: print_fn("done"))
    app.pending_payload = "https://example.com/repo"
    app._handle_confirmation(True)
    assert any("done" in line for line in logs)
    assert app.pending_action is None
