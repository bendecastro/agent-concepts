"""Drive one Pi RPC session for the stranger test: send a prompt, answer questions, wait until quiet.

Usage: stranger_rpc_driver.py PHASE PROMPT ANSWER QUIET_SECONDS LIMIT_SECONDS [PI_ARGS...]

A long-lived RPC process is used instead of `pi -p` because the pipeline's background
children wake the parent after its first reply; a print-mode process would already have
exited. A settled question (a `?` or a "Reply `1`" choice) gets an answer after two quiet
seconds or QUIET_SECONDS, whichever is shorter. A first build stop without a question
still uses QUIET_SECONDS. Only fully tracked builds can finish early. The first reply uses ANSWER; up to
two later questions receive FOLLOW_UP, a neutral go-ahead
($STRANGER_FOLLOW_UP replaces it, for a scripted owner who must keep a question open).
Project AGENTS.md files load as they would for a stranger; the sandbox masks the global ones.
STRANGER_PI (default `pi`) is split like a shell command, so it can name the pi_sandbox.py wrapper.
Writes rpc.jsonl, stderr.txt and final.txt under $STRANGER_LOG_DIR/PHASE (default /box/logs).
Exits 4 at once when a turn settles with stopReason "error" (a provider quota or rate limit) or when
Pi exits non-zero, so the soak stops instead of waiting out every later phase.
"""
import json
import os
from pathlib import Path
import queue
import re
import shlex
import subprocess
import sys
import threading
import time

FOLLOW_UP = os.environ.get("STRANGER_FOLLOW_UP") or "Yes, that's fine. Go ahead."
MAX_ANSWERS = 3
FATAL_EXIT = 4


def assistant_text(message):
    content = message.get("content")
    if isinstance(content, str):
        return content
    return "".join(part.get("text", "") for part in content or [] if isinstance(part, dict))


def supported_install(box):
    # The clean stranger harness installs both packages under the sandbox root.
    try:
        for package, versions in (("cli/node_modules/@earendil-works/pi-coding-agent", {"1.6.1"}),
                                  ("home/.pi/agent/npm/node_modules/pi-subagents", {"0.90.0", "0.91.0"})):
            manifest = json.loads((box / package / "package.json").read_text())
            if not isinstance(manifest, dict) or manifest.get("version") not in versions:
                return False
    except (OSError, ValueError):
        return False
    return True


class BackgroundBuild:
    """Only single async calls with one successful parent notification are understood."""

    def __init__(self):
        self.calls = set()
        self.pending = set()
        self.done = set()
        self.uncertain = self.complete = False
        self.active = self.notified = self.report = False

    def observe(self, event):
        if self.uncertain:
            return
        kind = event.get("type")
        self.complete = False
        if kind == "agent_start":
            self.active = True
            self.notified = self.report = False
        elif kind == "agent_settled":
            self.complete = self.report and not self.pending and not self.calls
            self.active = self.notified = self.report = False
        elif kind in ("auto_retry_start", "auto_retry_end"):
            self.uncertain = True
        elif kind in ("tool_execution_start", "tool_execution_end"):
            self.report = False
            if not event.get("toolName"):
                self.uncertain = True
            elif event.get("toolName") == "subagent":
                self.uncertain = not self.track_call(event)
        elif kind == "message_end":
            message = event.get("message", {})
            self.report = False
            if message.get("customType") == "subagent-notify":
                details = message.get("details")
                runs = details.get("runs") if isinstance(details, dict) else None
                if message.get("role") != "custom" or not self.active or not isinstance(runs, list) or not runs:
                    self.uncertain = True
                    return
                for run in runs:
                    key = run.get("runId") if isinstance(run, dict) else None
                    if not isinstance(key, str) or key not in self.pending or run.get("status") != "completed":
                        self.uncertain = True
                        return
                    self.pending.remove(key)
                    self.done.add(key)
                self.notified = True
            elif message.get("role") == "assistant":
                self.report = self.notified and message.get("stopReason") == "stop" and bool(assistant_text(message).strip())

    def track_call(self, event):
        call = event.get("toolCallId")
        if not isinstance(call, str) or not call:
            return False
        if event["type"] == "tool_execution_start":
            args = event.get("args")
            if (not isinstance(args, dict) or args.get("async") is not True or call in self.calls
                    or not isinstance(args.get("agent"), str) or not args["agent"].strip()
                    or not isinstance(args.get("task"), str) or not args["task"].strip()
                    or "tasks" in args or "chain" in args or "action" in args):
                return False
            self.calls.add(call)
            return True
        result = event.get("result")
        details = result.get("details") if isinstance(result, dict) else None
        if call not in self.calls or event.get("isError") is not False or not isinstance(details, dict):
            return False
        self.calls.remove(call)
        key = details.get("runId")
        if (details.get("mode") != "single" or not isinstance(key, str) or not key.strip()
                or key != details.get("asyncId") or key in self.pending or key in self.done):
            return False
        self.pending.add(key)
        return True


def main(argv):
    phase, prompt, answer, quiet, limit = argv[0], argv[1], argv[2], float(argv[3]), float(argv[4])
    log_dir = os.path.join(os.environ.get("STRANGER_LOG_DIR", "/box/logs"), phase)
    os.makedirs(log_dir, exist_ok=True)
    log = open(os.path.join(log_dir, "rpc.jsonl"), "a", encoding="utf-8")
    command = [*shlex.split(os.environ.get("STRANGER_PI", "pi")), "--mode", "rpc", "--no-mcp",
               "--no-prompt-templates", "--model", os.environ["MODEL"], "--thinking", os.environ["THINKING"],
               "--session-dir", os.path.join(log_dir, "session"), *argv[5:]]
    stderr = open(os.path.join(log_dir, "stderr.txt"), "a", encoding="utf-8")
    pi = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=stderr)
    events = queue.Queue()

    def read():
        buffer = b""
        for chunk in iter(lambda: pi.stdout.read1(65536), b""):
            buffer += chunk
            while b"\n" in buffer:  # split on LF only; JSON may contain U+2028
                line, buffer = buffer.split(b"\n", 1)
                log.write(line.decode("utf-8", "replace") + "\n")
                log.flush()
                try:
                    events.put(json.loads(line))
                except ValueError:
                    pass
        events.put(None)

    threading.Thread(target=read, daemon=True).start()

    def send(record):
        pi.stdin.write((json.dumps(record) + "\n").encode())
        pi.stdin.flush()

    send({"id": "p0", "type": "prompt", "message": prompt})
    start = last = time.monotonic()
    settled, answers, final = False, 0, ""
    error = None  # errorMessage of the latest assistant message_end, while it stopped with "error"
    build = BackgroundBuild() if phase == "build" and supported_install(Path(log_dir).parent.parent) else None
    fatal = False
    while time.monotonic() - start < limit:
        wait = min(5, quiet)
        asked = False
        if settled and answers < MAX_ANSWERS and error is None:
            tail = final[-600:]
            asked = "?" in tail or re.search(r"\b[Rr]eply\b[^\n]*`", tail) is not None
            if asked:
                deadline = min(last + min(2, quiet), start + limit)
                wait = max(0, deadline - time.monotonic())
        finished = settled and answers and build and build.complete and not asked and answers < MAX_ANSWERS
        if finished:
            wait = min(wait, 0.25)  # Drain trailing RPC activity before closing stdin.
        try:
            event = events.get(timeout=wait)
        except queue.Empty:
            if asked and time.monotonic() - start >= limit:
                continue
            if finished:
                break
            if asked or (settled and time.monotonic() - last > quiet):
                if answers < MAX_ANSWERS and (asked or (phase == "build" and answers == 0)):
                    reply = answer if answers == 0 and answer else FOLLOW_UP
                    answers += 1
                    settled, last = False, time.monotonic()
                    print(f"[{phase}] answer {answers}", flush=True)
                    send({"id": f"p{answers}", "type": "prompt", "message": reply})
                    continue
                break
            continue
        if event is None:
            print(f"[{phase}] pi exited", flush=True)
            break
        if build:
            build.observe(event)
        kind, last = event.get("type"), time.monotonic()
        if kind == "agent_settled" and error is not None:
            print(f"[{phase}] fatal error: {error}", flush=True)
            fatal = True
            break
        if kind == "agent_settled":
            settled = True
        elif kind in ("agent_start", "message_start", "tool_execution_start"):
            settled = False
        if kind == "message_end" and event.get("message", {}).get("role") == "assistant":
            final = assistant_text(event["message"])
            if event["message"].get("stopReason") == "error":
                error = event["message"].get("errorMessage") or "unknown error"
            else:
                error = None
        elif kind == "extension_ui_request" and event.get("method") == "confirm":
            send({"type": "extension_ui_response", "id": event["id"], "confirmed": True})
            print(f"[{phase}] confirmed: {event.get('title')}", flush=True)
        elif kind == "extension_ui_request" and event.get("method") in ("select", "input", "editor"):
            send({"type": "extension_ui_response", "id": event["id"], "cancelled": True})
            print(f"[{phase}] cancelled {event.get('method')}: {event.get('title')}", flush=True)
    else:
        print(f"[{phase}] time limit", flush=True)
    with open(os.path.join(log_dir, "final.txt"), "w", encoding="utf-8") as handle:
        handle.write(final)
    pi.stdin.close()
    try:
        pi.wait(30)
    except subprocess.TimeoutExpired:
        pi.kill()  # a hang at shutdown is not a phase failure
        pi.wait()
        return FATAL_EXIT if fatal else 0
    if fatal or pi.returncode != 0:
        if not fatal:
            print(f"[{phase}] pi exit {pi.returncode}", flush=True)
        return FATAL_EXIT
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 6:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1:]))
