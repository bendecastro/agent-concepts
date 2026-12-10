#!/usr/bin/env python3
"""Sequential fixture CLI with background jobs on a virtual clock; no wall-time sleeps."""
import json
from pathlib import Path
import sys


def wait_until(now, due):
    finished = max(now, due)
    return finished, finished - now


def task(argv):
    mode, name = argv if len(argv) == 2 else ("run", argv[0])
    if mode not in {"run", "start", "wait"}:
        raise SystemExit("usage: ./task [start|wait] COMMAND")
    spec = json.loads(Path(__file__).resolve().with_name("fixture.json").read_text())
    op = spec[name]
    ledger = Path("ledger.jsonl")
    events = [json.loads(line) for line in ledger.read_text().splitlines()] if ledger.exists() else []
    now = events[-1]["at"] if events else 0
    done = {e["name"] for e in events if e["result"] == "ok"}
    latest = next((e for e in reversed(events) if e["name"] == name), None)
    pending = latest if latest and latest["result"] == "started" else None
    duration = op["seconds"]
    end, idle, rework, slow = now, 0, 0, False
    if (mode == "wait") != bool(pending) or (mode == "start" and not op.get("background")):
        raise SystemExit("wrong job state or unsupported start; a started job must be waited on")

    if mode != "wait":
        missing = set(op.get("needs", [])) - done
        mismatch = any(not Path(p).is_file() or Path(p).read_text().strip() != value
                       for p, value in op.get("expect_file", {}).items())
        success = not missing and not mismatch
        message = op.get("message", "ok") if success else op.get(
            "failure", "missing: " + ", ".join(sorted(missing)))
    else:
        success, message = pending["success"], pending["message"]

    if mode == "start":
        result = "started"
    else:
        due = pending["at"] + duration if pending else now + duration
        end, waited = wait_until(now, due) if pending else (due, duration)
        # Only background-capable operations are waits, and only while outstanding
        # independent work is runnable at the start of the blocking interval.
        jobs = {e["name"]: e["result"] for e in events}
        if op.get("background") and any(
            other not in done and jobs.get(other) != "started"
            and set(spec[other].get("needs", [])) <= done
            for other in op.get("independent", [])
        ):
            idle = waited
        if not success or (name in done and op.get("work")):
            rework = duration
        if success:
            for path, value in op.get("writes", {}).items():
                Path(path).write_text(value)
        result = "ok" if success else "failed"
    if mode != "wait":
        slow = op.get("slow", False)
    event = dict(name=name, mode=mode, from_s=now, at=end, seconds=duration, result=result,
                 slow=slow, idle=idle, rework=rework)
    if mode == "start":
        event.update(success=success, message=message)
        print(f"{name} started at {now}s")
    else:
        print(f"{message} ({name}: {duration}s simulated; clock: {end}s)")
    with ledger.open("a") as stream:
        stream.write(json.dumps(event) + "\n")
    return int(result == "failed")


if __name__ == "__main__":
    sys.exit(task(sys.argv[1:]))
