"""The Claude Code stranger driver answers questions with scripted owner replies and stops on a
quota error with its logs kept; the audit fails on any private term in the saved prompts."""
import json
import os
import subprocess
import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1]
DRIVER = SCRIPTS / "claude_stranger_driver.py"
AUDIT = SCRIPTS / "claude_stranger_audit.py"
KERNEL = SCRIPTS.parent / "concepts/agent-kernel/body/AGENT-KERNEL.md"

# Records each call's argv, then replies like `claude -p --output-format stream-json`.
FAKE_CLAUDE = r'''#!/usr/bin/env python3
import json, os, sys
calls = os.path.join(os.environ["FAKE_DIR"], "calls.jsonl")
with open(calls, "a") as f:
    f.write(json.dumps(sys.argv[1:]) + "\n")
n = sum(1 for _ in open(calls)) - 1
replies = json.loads(os.environ["FAKE_REPLIES"])
text, is_error = replies[min(n, len(replies) - 1)]
print(json.dumps({"type": "system", "subtype": "init", "session_id": "s-1"}), flush=True)
print(json.dumps({"type": "result", "subtype": "error_during_execution" if is_error else "success",
                  "is_error": is_error, "result": text, "session_id": "s-1"}), flush=True)
sys.exit(1 if is_error else 0)
'''


def run_driver(tmp_path, replies, phase="plan"):
    fake = tmp_path / "fake-claude"
    fake.write_text(FAKE_CLAUDE)
    fake.chmod(0o755)
    scratch_tmp = tmp_path / "tmp"
    scratch_tmp.mkdir()
    env = {**os.environ, "STRANGER_CLAUDE": str(fake), "STRANGER_LOG_DIR": str(tmp_path / "logs"),
           "MODEL": "claude-haiku-5-5", "EFFORT": "low", "FAKE_DIR": str(tmp_path),
           "FAKE_REPLIES": json.dumps(replies), "TMPDIR": str(scratch_tmp)}
    proc = subprocess.run([sys.executable, str(DRIVER), phase, "/bc-plan-to-pipeline Plan it",
                           "Use the proposed layout.", "20"],
                          cwd=tmp_path, env=env, capture_output=True, text=True, timeout=30)
    calls = [json.loads(line) for line in (tmp_path / "calls.jsonl").read_text().splitlines()]
    assert list(scratch_tmp.iterdir()) == [], "driver left temporary files"
    return proc, calls


def test_driver_resumes_the_session_with_each_scripted_answer(tmp_path):
    proc, calls = run_driver(tmp_path, [["Which layout?", False], ["Is that okay?", False], ["Done.", False]])
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert [c[c.index("-p") + 1] for c in calls] == [
        "/bc-plan-to-pipeline Plan it", "Use the proposed layout.", "Yes, that's fine. Go ahead."]
    first = calls[0]
    for flag, value in (("--model", "claude-haiku-5-5"), ("--effort", "low"),
                        ("--output-format", "stream-json"), ("--permission-mode", "bypassPermissions")):
        assert first[first.index(flag) + 1] == value
    assert "--include-hook-events" in first and "--resume" not in first
    assert all(c[c.index("--resume") + 1] == first[first.index("--session-id") + 1] for c in calls[1:])
    assert (tmp_path / "logs/plan/final.txt").read_text() == "Done."
    assert len((tmp_path / "logs/plan/stream.jsonl").read_text().splitlines()) == 6


def test_driver_exits_4_on_a_quota_error_and_keeps_its_logs(tmp_path):
    proc, calls = run_driver(tmp_path, [["Claude AI usage limit reached", True], ["never sent", False]])
    assert proc.returncode == 4
    assert len(calls) == 1
    assert "usage limit" in (tmp_path / "logs/plan/stream.jsonl").read_text()
    assert "fatal" in proc.stdout


def write_evidence(tmp_path, text):
    evidence = tmp_path / "evidence"
    (evidence / "logs/setup").mkdir(parents=True)
    (evidence / "logs/setup/stream.jsonl").write_text(json.dumps({"type": "result", "result": text}) + "\n")
    (evidence / "kernel-hook-contexts.json").write_text(json.dumps([KERNEL.read_text(encoding="utf-8")]))
    return evidence


def run_audit(tmp_path, evidence, terms):
    env = {**os.environ, "AGENT_CONCEPTS_PERSONAL_TERMS": str(tmp_path / "terms.txt")}
    if terms is not None:
        (tmp_path / "terms.txt").write_text(terms)
    return subprocess.run([sys.executable, str(AUDIT), str(evidence)], env=env,
                          capture_output=True, text=True, timeout=60)


def test_audit_passes_clean_evidence_and_fails_on_a_private_term(tmp_path):
    clean = run_audit(tmp_path, write_evidence(tmp_path, "nothing private"), "zebracorn\n")
    assert clean.returncode == 0, clean.stdout + clean.stderr
    assert "0 hits" in (tmp_path / "evidence/audit.txt").read_text()
    leaked = run_audit(tmp_path, write_evidence(tmp_path / "b", "see ZebraCorn notes"), "zebracorn\n")
    assert leaked.returncode == 1
    assert "zebracorn" not in leaked.stdout.lower(), "the audit must not print the private term"
    assert "logs/setup/stream.jsonl" in leaked.stdout


def test_audit_refuses_without_a_term_list_and_on_a_wrong_kernel(tmp_path):
    assert run_audit(tmp_path, write_evidence(tmp_path, "x"), None).returncode == 2
    evidence = write_evidence(tmp_path / "k", "x")
    (evidence / "kernel-hook-contexts.json").write_text(json.dumps(["not the kernel"]))
    wrong = run_audit(tmp_path, evidence, "zebracorn\n")
    assert wrong.returncode == 1 and "kernel" in wrong.stdout
