"""Drive one Claude Code session for the Claude Code stranger test: prompt, answer questions, stop.

Usage: claude_stranger_driver.py PHASE PROMPT ANSWER LIMIT_SECONDS [CLAUDE_ARGS...]

Each turn is one `claude -p` call with stream-json output; the first fixes the session id and
later turns `--resume` it. The first time a reply ends with a question (a `?`, or a "Reply `1`"
choice) the session receives ANSWER; up to two later questions receive FOLLOW_UP, a neutral
go-ahead ($STRANGER_FOLLOW_UP replaces it). STRANGER_CLAUDE (default `claude`) names the CLI.
MODEL and EFFORT choose the model. Writes stream.jsonl, stderr.txt and final.txt under
$STRANGER_LOG_DIR/PHASE (default /box/logs). Exits 4 at once when a turn ends in an error (a
provider quota or rate limit) or the CLI exits non-zero, so the run stops with its logs kept.
"""
import json
import os
import re
import subprocess
import sys
import time
import uuid

FOLLOW_UP = os.environ.get("STRANGER_FOLLOW_UP") or "Yes, that's fine. Go ahead."
MAX_ANSWERS = 3
FATAL_EXIT = 4


def run_turn(command, log_dir, timeout):
    """Run one turn; return (result event or None, fatal reason or None, timed out)."""
    with open(os.path.join(log_dir, "stream.jsonl"), "a", encoding="utf-8") as log, \
            open(os.path.join(log_dir, "stderr.txt"), "a", encoding="utf-8") as stderr:
        try:
            proc = subprocess.run(command, stdout=subprocess.PIPE, stderr=stderr,
                                  stdin=subprocess.DEVNULL, timeout=timeout)
        except subprocess.TimeoutExpired as e:
            log.write((e.stdout or b"").decode("utf-8", "replace"))
            return None, None, True
        out = proc.stdout.decode("utf-8", "replace")
        log.write(out)
    result, fatal = None, None
    for line in out.splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if event.get("type") == "result":
            result = event
        elif event.get("type") == "rate_limit_event" and \
                (event.get("rate_limit_info") or {}).get("status") == "rejected":
            fatal = "rate limit rejected"
    if result and result.get("is_error"):
        fatal = str(result.get("result") or result.get("subtype"))
    elif proc.returncode != 0:
        fatal = fatal or f"claude exit {proc.returncode}"
    return result, fatal, False


def main(argv):
    phase, prompt, answer, limit = argv[0], argv[1], argv[2], float(argv[3])
    log_dir = os.path.join(os.environ.get("STRANGER_LOG_DIR", "/box/logs"), phase)
    os.makedirs(log_dir, exist_ok=True)
    session = str(uuid.uuid4())
    base = [os.environ.get("STRANGER_CLAUDE", "claude"), "--output-format", "stream-json", "--verbose",
            "--include-hook-events", "--model", os.environ["MODEL"], "--effort", os.environ["EFFORT"],
            "--permission-mode", "bypassPermissions", *argv[4:]]
    start, answers, final, message = time.monotonic(), 0, "", prompt
    while True:
        left = limit - (time.monotonic() - start)
        if left <= 0:
            print(f"[{phase}] time limit", flush=True)
            break
        resume = ["--resume", session] if answers else ["--session-id", session]
        result, fatal, timed_out = run_turn([base[0], "-p", message, *base[1:], *resume], log_dir, left)
        if timed_out:
            print(f"[{phase}] time limit", flush=True)
            break
        if result:
            final = str(result.get("result") or "")
        if fatal:
            print(f"[{phase}] fatal error: {fatal}", flush=True)
            write_final(log_dir, final)
            return FATAL_EXIT
        tail = final[-600:]
        asked = "?" in tail or re.search(r"\b[Rr]eply\b[^\n]*`", tail) is not None
        if not asked or answers >= MAX_ANSWERS:
            break
        message = answer if answers == 0 and answer else FOLLOW_UP
        answers += 1
        print(f"[{phase}] answer {answers}", flush=True)
    write_final(log_dir, final)
    return 0


def write_final(log_dir, final):
    with open(os.path.join(log_dir, "final.txt"), "w", encoding="utf-8") as handle:
        handle.write(final)


if __name__ == "__main__":
    if len(sys.argv) < 5:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1:]))
