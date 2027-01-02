"""The stranger RPC driver answers each question once, then stops when the agent goes quiet."""
import json
import os
import subprocess
import sys
import time
from pathlib import Path

import pytest

DRIVER = Path(__file__).resolve().parents[1] / "stranger_rpc_driver.py"

FAKE_PI = r'''#!/usr/bin/env python3
import json, sys
replies = ["Which layout?", "Is that test seam okay?", "Done."]
for n, line in enumerate(sys.stdin):
    prompt = json.loads(line)["message"]
    with open("prompts.txt", "a") as f:
        f.write(prompt + "\n")
    for event in ({"type": "agent_start"},
                  {"type": "message_end", "message": {"role": "assistant",
                   "content": [{"type": "text", "text": replies[min(n, 2)]}]}},
                  {"type": "agent_settled"}):
        print(json.dumps(event), flush=True)
'''


def test_driver_answers_each_question_then_stops(tmp_path):
    fake = tmp_path / "fake-pi"
    fake.write_text(FAKE_PI)
    fake.chmod(0o755)
    env = {**os.environ, "STRANGER_PI": str(fake), "STRANGER_LOG_DIR": str(tmp_path / "logs"),
           "MODEL": "p/m", "THINKING": "low"}
    subprocess.run([sys.executable, str(DRIVER), "plan", "Plan it", "Use the proposed layout.", "0.2", "20"],
                   cwd=tmp_path, env=env, check=True, timeout=30)
    assert (tmp_path / "prompts.txt").read_text().splitlines() == [
        "Plan it", "Use the proposed layout.", "Yes, that's fine. Go ahead."]
    assert (tmp_path / "logs" / "plan" / "final.txt").read_text() == "Done."
    records = [json.loads(line) for line in (tmp_path / "logs/plan/rpc.jsonl").read_text().splitlines()]
    assert sum(r["type"] == "agent_settled" for r in records) == 3


BUILD_PI = r'''#!/usr/bin/env python3
import json, sys
for line in sys.stdin:
    with open("prompts.txt", "a") as f:
        f.write(json.loads(line)["message"] + "\n")
    for event in ({"type": "agent_start"},
                  {"type": "message_end", "message": {"role": "assistant",
                   "content": [{"type": "text", "text": "Please confirm the source? Still waiting?"}]}},
                  {"type": "agent_settled"}):
        print(json.dumps(event), flush=True)
'''


def run_driver(tmp_path, script, phase, *, quiet=0.2, limit=20):
    fake = tmp_path / "fake-pi"
    fake.write_text(script)
    fake.chmod(0o755)
    env = {**os.environ, "STRANGER_PI": str(fake), "STRANGER_LOG_DIR": str(tmp_path / "logs"),
           "MODEL": "p/m", "THINKING": "low"}
    subprocess.run([sys.executable, str(DRIVER), phase, "Start", "Scripted answer.", str(quiet), str(limit)],
                   cwd=tmp_path, env=env, check=True, timeout=30)
    return (tmp_path / "prompts.txt").read_text().splitlines()


TIMED_PI = r'''#!/usr/bin/env python3
import json, sys, time

def emit(kind, **fields):
    print(json.dumps({"type": kind, **fields}), flush=True)

with open("prompts.txt", "w", buffering=1) as prompts, open("waits.txt", "w") as waits:
    for n, line in enumerate(sys.stdin):
        prompts.write(json.loads(line)["message"] + "\n")
        if n:
            print(time.monotonic() - settled_at, file=waits)
            if STOP_AFTER_FIRST_REPLY:
                break
        emit("message_end", message={"role": "assistant", "content": TURN_TEXT})
        settled_at = time.monotonic()
        emit("agent_settled")
    else:
        print(time.monotonic() - settled_at, file=waits)
'''


@pytest.mark.parametrize("text", ["Which layout?", "Reply `1` or `2`."])
@pytest.mark.parametrize("quiet, lower, upper", [(5, 2, 4), (0.2, 0.2, 1.5)])
def test_explicit_replies_use_at_most_two_quiet_seconds(tmp_path, text, quiet, lower, upper):
    script = TIMED_PI.replace("TURN_TEXT", repr(text)).replace("STOP_AFTER_FIRST_REPLY", "True")
    assert run_driver(tmp_path, script, "plan", quiet=quiet) == ["Start", "Scripted answer."]
    waited = float((tmp_path / "waits.txt").read_text())
    print(f"reply after {waited:.3f}s (quiet={quiet}, {text!r})")
    assert lower <= waited < upper


@pytest.mark.parametrize("activity", ["agent_start", "message_start", "tool_execution_start"])
def test_resumed_activity_restarts_the_reply_window(tmp_path, activity):
    script = TIMED_PI.replace("TURN_TEXT", repr("Which layout?")).replace("STOP_AFTER_FIRST_REPLY", "True")
    script = script.replace('        emit("agent_settled")', f'''        emit("agent_settled")
        time.sleep(0.1)
        emit({activity!r})
        time.sleep(0.6)
        settled_at = time.monotonic()
        emit("agent_settled")''')
    assert run_driver(tmp_path, script, "plan", quiet=0.4) == ["Start", "Scripted answer."]
    waited = float((tmp_path / "waits.txt").read_text())
    print(f"reply after {waited:.3f}s from resettling ({activity})")
    assert 0.4 <= waited < 1.5


@pytest.mark.parametrize("phase, text, prompts", [
    ("plan", "Done.", ["Start"]),
    ("build", "Please confirm the source.", ["Start", "Scripted answer."]),
    ("plan", "Which layout?", ["Start", "Scripted answer.",
                              "Yes, that's fine. Go ahead.", "Yes, that's fine. Go ahead."]),
], ids=["completion", "silent-build-fallback", "answer-cap"])
def test_completion_fallback_and_answer_cap_keep_full_quiet_window(tmp_path, phase, text, prompts):
    script = TIMED_PI.replace("TURN_TEXT", repr(text)).replace("STOP_AFTER_FIRST_REPLY", "False")
    assert run_driver(tmp_path, script, phase, quiet=2.6) == prompts
    waits = [float(line) for line in (tmp_path / "waits.txt").read_text().splitlines()]
    assert len(waits) == len(prompts)
    full_waits = waits if len(prompts) < 4 else waits[-1:]
    print(f"full waits {[round(wait, 3) for wait in full_waits]}s (quiet=2.6, {phase}, {text!r})")
    assert all(2.6 <= wait < 4.5 for wait in full_waits)


def test_explicit_reply_does_not_outwait_the_phase_limit(tmp_path):
    script = TIMED_PI.replace("TURN_TEXT", repr("Which layout?")).replace("STOP_AFTER_FIRST_REPLY", "True")
    assert run_driver(tmp_path, script, "plan", quiet=5, limit=0.6) == ["Start"]
    assert float((tmp_path / "waits.txt").read_text()) < 2


def test_build_phase_answers_a_stop_that_is_not_a_question(tmp_path):
    script = FAKE_PI.replace('replies = ["Which layout?", "Is that test seam okay?", "Done."]',
                             'replies = ["Please authenticate gh or confirm the source.", "Done.", "Done."]')
    assert run_driver(tmp_path, script, "build") == ["Start", "Scripted answer."]


def test_plan_phase_does_not_answer_a_stop_that_is_not_a_question(tmp_path):
    script = FAKE_PI.replace('replies = ["Which layout?", "Is that test seam okay?", "Done."]',
                             'replies = ["Please authenticate gh or confirm the source.", "Done.", "Done."]')
    assert run_driver(tmp_path, script, "plan") == ["Start"]


def test_answers_stop_after_three(tmp_path):
    assert run_driver(tmp_path, BUILD_PI, "plan") == [
        "Start", "Scripted answer.", "Yes, that's fine. Go ahead.", "Yes, that's fine. Go ahead."]


def test_plan_phase_answers_a_numbered_choice_without_a_question_mark(tmp_path):
    # Attempt 3 of the 2026-11-27 rerun: the planner's dependency question ended
    # "Reply `1` or `2`." with no "?", and the driver ended the phase unanswered.
    script = FAKE_PI.replace('replies = ["Which layout?", "Is that test seam okay?", "Done."]',
                             'replies = ["1. **Recommended:** add it.\\n2. Do not.\\n\\nReply `1` or `2`.", "Done.", "Done."]')
    assert run_driver(tmp_path, script, "plan") == ["Start", "Scripted answer."]


def test_follow_up_answer_comes_from_the_environment(tmp_path, monkeypatch):
    monkeypatch.setenv("STRANGER_FOLLOW_UP", "Not sure yet; anything else is fine.")
    assert run_driver(tmp_path, BUILD_PI, "plan") == [
        "Start", "Scripted answer.", "Not sure yet; anything else is fine.", "Not sure yet; anything else is fine."]


ERROR_PI = r'''#!/usr/bin/env python3
import json, sys
for line in sys.stdin:
    with open("prompts.txt", "a") as f:
        f.write(json.loads(line)["message"] + "\n")
    for event in ({"type": "agent_start"},
                  {"type": "message_end", "message": {"role": "assistant", "content": "Continue?",
                   "stopReason": "error", "errorMessage": ERROR}},
                  {"type": "agent_settled"}):
        print(json.dumps(event), flush=True)
'''


def run_failing_driver(tmp_path, error):
    fake = tmp_path / "fake-pi"
    fake.write_text(ERROR_PI.replace("ERROR", json.dumps(error)))
    fake.chmod(0o755)
    env = {**os.environ, "STRANGER_PI": str(fake), "STRANGER_LOG_DIR": str(tmp_path / "logs"),
           "MODEL": "p/m", "THINKING": "low"}
    # A quiet period of 60 s would outlast the timeout if the driver waited it out.
    return subprocess.run([sys.executable, str(DRIVER), "setup", "Start", "Scripted answer.", "60", "120"],
                          cwd=tmp_path, env=env, capture_output=True, text=True, timeout=20)


def test_codex_usage_limit_error_fails_the_phase_at_once(tmp_path):
    error = "You have hit your ChatGPT usage limit (plus plan). Try again in 3 days."
    result = run_failing_driver(tmp_path, error)
    assert result.returncode == 4
    assert f"[setup] fatal error: {error}" in result.stdout
    assert (tmp_path / "prompts.txt").read_text().splitlines() == ["Start"]
    assert (tmp_path / "logs/setup/final.txt").exists()


def test_rate_limit_429_error_fails_the_phase_at_once(tmp_path):
    error = '429 {"type":"error","error":{"type":"rate_limit_error","message":"This request would exceed your rate limit."}}'
    result = run_failing_driver(tmp_path, error)
    assert result.returncode == 4
    assert "[setup] fatal error: 429" in result.stdout
    assert (tmp_path / "prompts.txt").read_text().splitlines() == ["Start"]
    assert (tmp_path / "logs/setup/final.txt").exists()


BACKGROUND_PI = r'''#!/usr/bin/env python3
import json, sys, time

def emit(kind, **fields):
    print(json.dumps({"type": kind, **fields}), flush=True)

def report(text):
    emit("message_end", message={"role": "assistant", "content": text, "stopReason": "stop"})
    emit("agent_settled")

def launch(key):
    args = {"async": True, "agent": "worker", "task": "check"}
    emit("tool_execution_start", toolName="subagent", toolCallId=key, args=args)
    emit("tool_execution_end", toolName="subagent", toolCallId=key, isError=False,
         result={"details": {"mode": "single", "runId": key, "asyncId": key}})

def wake(key, status="completed"):
    emit("agent_start")
    emit("message_end", message={"role": "custom", "customType": "subagent-notify",
         "details": {"runs": [{"runId": key, "status": status}]}})

with open("prompts.txt", "w") as prompts:
    for line in sys.stdin:
        prompts.write(json.loads(line)["message"] + "\n")
        if json.loads(line)["id"] == "p0":
            report("Ready?")
            continue
        emit("agent_start")
        if UNSUPPORTED:
            emit("tool_execution_start", toolName="subagent", toolCallId="U", args={"tasks": []})
            emit("tool_execution_end", toolName="subagent", toolCallId="U", result={})
        launch("A")
        launch("B")
        report("Waiting.")
        wake("B")
        report("B done.")
        time.sleep(0.32)
        wake("A", STATUS)
        launch("C")
        report("Checking again.")
        time.sleep(0.32)
        wake(LAST)
        if HAS_REPORT:
            report("All checked.")
        else:
            emit("agent_settled")
        if DUPLICATE:
            time.sleep(0.1)
            wake("C")
            report("Rechecked.")
        with open("settled.txt", "w") as stamp:
            print(time.monotonic(), file=stamp)
    with open("closed.txt", "w") as stamp:
        print(time.monotonic(), file=stamp)
'''


@pytest.mark.parametrize("version,status,last,has_report,fast", [
    ("0.90.0", "completed", "C", True, True),
    ("0.91.0", "completed", "C", True, True),
    ("0.90.0", "unsupported", "C", True, False),
    ("0.90.0", "duplicate", "C", True, False),
    ("unknown", "completed", "C", True, False),
    ("0.90.0", "completed", "B", True, False),
    ("0.90.0", "failed", "C", True, False),
    ("0.90.0", "cancelled", "C", True, False),
    ("0.90.0", "completed", "C", False, False),
])
def test_background_completion(tmp_path, version, status, last, has_report, fast):
    for package, installed in [("cli/node_modules/@earendil-works/pi-coding-agent", "1.6.1"),
                               ("home/.pi/agent/npm/node_modules/pi-subagents", version)]:
        folder = tmp_path / package
        folder.mkdir(parents=True)
        (folder / "package.json").write_text(json.dumps({"version": installed}))
    script = BACKGROUND_PI.replace("UNSUPPORTED", repr(status == "unsupported"))
    script = script.replace("DUPLICATE", repr(status == "duplicate"))
    expected = "Rechecked." if status == "duplicate" else "All checked."
    if status in ("unsupported", "duplicate"):
        status = "completed"
    script = (script.replace("STATUS", repr(status)).replace("LAST", repr(last))
              .replace("HAS_REPORT", repr(has_report)))
    assert run_driver(tmp_path, script, "build", quiet=0.6) == ["Start", "Scripted answer."]
    settled = float((tmp_path / "settled.txt").read_text())
    wait = float((tmp_path / "closed.txt").read_text()) - settled
    assert (tmp_path / "logs/build/final.txt").read_text() == (expected if has_report else "Checking again.")
    print(f"final settlement to driver exit: {time.monotonic() - settled:.3f}s; stdin close: {wait:.3f}s")
    assert wait < 0.5 if fast else wait >= 0.6


def test_only_a_permutation_of_launches_can_complete(monkeypatch):
    from itertools import product
    monkeypatch.syspath_prepend(str(DRIVER.parent))
    from stranger_rpc_driver import BackgroundBuild

    for notices in product("ABCX", repeat=3):
        build = BackgroundBuild()
        for key in "ABC":
            call = {"toolName": "subagent", "toolCallId": key}
            build.observe(dict(call, type="tool_execution_start", args={"async": True, "agent": "worker", "task": "check"}))
            build.observe(dict(call, type="tool_execution_end", isError=False,
                               result={"details": {"mode": "single", "runId": key, "asyncId": key}}))
        for index, key in enumerate(notices):
            build.observe({"type": "agent_start"})
            build.observe({"type": "message_end", "message": {"role": "custom", "customType": "subagent-notify",
                           "details": {"runs": [{"runId": key, "status": "completed"}]}}})
            build.observe({"type": "message_end", "message": {"role": "assistant", "stopReason": "stop", "content": "Done."}})
            build.observe({"type": "agent_settled"})
            assert build.complete == (index == 2 and sorted(notices) == list("ABC")), notices
