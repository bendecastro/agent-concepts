"""The stranger digest prints tool calls and evidence files with locations, never verdicts or bodies."""
import json
import subprocess
import sys
from pathlib import Path

DIGEST = Path(__file__).resolve().parents[1] / "stranger_digest.py"
SECRET = "SECRET-MESSAGE-BODY"


def events(*items):
    return "".join(json.dumps(e) + "\n" for e in items)


def call(key, tool, args):
    return {"type": "tool_execution_start", "toolCallId": key, "toolName": tool, "args": args}


def end(key, tool, error=False):
    return {"type": "tool_execution_end", "toolCallId": key, "toolName": tool, "isError": error,
            "result": {"content": [{"type": "text", "text": SECRET}]}}


def evidence(tmp_path, phases=("setup", "plan", "build", "review")):
    root = tmp_path / "ev"
    body = {"type": "message_end", "message": {"role": "assistant", "content": [{"type": "text", "text": SECRET}]}}
    system = {"type": "session", "systemPrompt": "SYSTEM-PROMPT-TEXT"}
    streams = {
        "setup": events(system, call("s1", "write", {"path": "AGENTS.md", "content": SECRET}), end("s1", "write")),
        "plan": events(body, call("p1", "bash", {"command": "mv a b"}), end("p1", "bash", error=True)),
        "build": events(call("b1", "subagent", {"agent": "worker", "task": "x" * 100}), end("b1", "subagent")),
        "review": events(call("r1", "read", {"path": "src/a.py"}), call("r2", "grep", {"pattern": "q"}),
                         end("r2", "grep")),
    }
    for phase in phases:
        d = root / "logs" / phase
        d.mkdir(parents=True)
        (d / "rpc.jsonl").write_text(streams[phase])
    root.mkdir(exist_ok=True)
    (root / "origin-main.txt").write_text("bbb222 Second\naaa111 First\n")
    (root / "build-tip.txt").write_text("aaa111\n")
    (root / "review-item-path.txt").write_text("tinylabels/work/3-done/099-label-aliases-file.md\n")
    (root / "review-item.md").write_text("# Title\nStage: done\n## Requirements\nbody text\n## Steps\n")
    (root / "review-commits.txt").write_text(
        "ccc333 Fix aliases\ndiff --git a/src/x.py b/src/x.py\n+DIFF-BODY-LINE\n")
    return root


def run(path):
    return subprocess.run([sys.executable, str(DIGEST), str(path)], capture_output=True, text=True, timeout=30)


def test_complete_run_in_phase_order_with_locations(tmp_path):
    out = run(evidence(tmp_path))
    assert out.returncode == 0
    text = out.stdout
    order = [text.index(f"== {p}") for p in ("setup", "plan", "build", "review")]
    assert order == sorted(order)
    assert "write AGENTS.md ok logs/setup/rpc.jsonl:2" in text
    assert "bash mv a b error logs/plan/rpc.jsonl:2" in text
    assert f"subagent worker {'x' * 80} ok logs/build/rpc.jsonl:1" in text
    assert "x" * 81 not in text
    assert 'grep {"pattern": "q"} ok logs/review/rpc.jsonl:2' in text
    assert "pass" not in text.lower().split() and "fail" not in text.lower()


def test_unpaired_call(tmp_path):
    text = run(evidence(tmp_path)).stdout
    assert "read src/a.py no result logs/review/rpc.jsonl:1" in text


def test_missing_phase_file(tmp_path):
    root = evidence(tmp_path, phases=("setup", "plan", "review"))
    out = run(root)
    assert out.returncode == 0
    assert f"missing: {root / 'logs/build/rpc.jsonl'}" in out.stdout
    assert "== review" in out.stdout


def test_malformed_json_line(tmp_path):
    root = evidence(tmp_path)
    log = root / "logs/plan/rpc.jsonl"
    log.write_text("{not json\n" + log.read_text())
    out = run(root)
    assert out.returncode == 0
    assert "malformed JSON: logs/plan/rpc.jsonl:1" in out.stdout
    assert "bash mv a b error logs/plan/rpc.jsonl:3" in out.stdout


def test_nonexistent_directory_exits_2(tmp_path):
    assert run(tmp_path / "nope").returncode == 2


def test_files_section(tmp_path):
    root = evidence(tmp_path)
    text = run(root).stdout
    files = text[text.index("== files"):]
    assert "bbb222 Second origin-main.txt:1" in files
    assert "aaa111 First [build-tip] origin-main.txt:2" in files
    assert "tinylabels/work/3-done/099-label-aliases-file.md review-item-path.txt:1" in files
    assert "# Title review-item.md:1" in files and "Stage: done review-item.md:2" in files
    assert "## Requirements review-item.md:3" in files and "## Steps review-item.md:5" in files
    assert "body text" not in files
    assert "ccc333 Fix aliases review-commits.txt:1" in files
    assert "src/x.py review-commits.txt:2" in files
    assert "DIFF-BODY-LINE" not in text


def test_missing_files_named(tmp_path):
    root = evidence(tmp_path)
    (root / "review-commits.txt").unlink()
    assert f"missing: {root / 'review-commits.txt'}" in run(root).stdout


def test_no_message_body_or_system_prompt(tmp_path):
    text = run(evidence(tmp_path)).stdout
    assert SECRET not in text
    assert "SYSTEM-PROMPT-TEXT" not in text


def test_multiline_command_and_task_stay_on_one_line(tmp_path):
    root = evidence(tmp_path)
    (root / "logs/build/rpc.jsonl").write_text(events(
        call("b1", "bash", {"command": "cd x\ngit commit -m done\r\necho hi"}), end("b1", "bash"),
        call("b2", "subagent", {"agent": "worker", "task": "Build item 099.\n\nDone when tests pass."})))
    text = run(root).stdout
    assert "bash cd x\\ngit commit -m done\\r\\necho hi ok logs/build/rpc.jsonl:1" in text
    assert "subagent worker Build item 099.\\n\\nDone when tests pass. no result logs/build/rpc.jsonl:3" in text
