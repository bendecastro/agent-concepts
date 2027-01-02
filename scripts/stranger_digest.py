#!/usr/bin/env python3
"""Print a read-only digest of a saved stranger run: facts and locations only, no verdicts.

Usage: python3 scripts/stranger_digest.py "$EVIDENCE"
Exit 0 when the digest printed, 2 when the evidence directory does not exist.
"""
import json
import sys
from pathlib import Path

PHASES = ("setup", "plan", "build", "review")
FILE_TOOLS = {"read", "write", "edit", "ls", "find"}


def one_line(text):
    return text.replace("\r", "\\r").replace("\n", "\\n")


def key_arg(tool, args):
    if not isinstance(args, dict):
        return json.dumps(args)[:80]
    if tool in FILE_TOOLS and "path" in args:
        return one_line(str(args["path"]))
    if tool == "subagent":
        return f"{args.get('agent', '')} {one_line(str(args.get('task', ''))[:80])}".strip()
    if tool == "bash":
        return one_line(str(args.get("command", ""))[:80])
    return json.dumps(args)[:80]


def phase_lines(root, phase):
    rel = f"logs/{phase}/rpc.jsonl"
    path = root / rel
    if not path.is_file():
        return [f"missing: {path}"]
    out, calls, results = [], [], {}
    for n, line in enumerate(path.read_text(errors="replace").splitlines(), 1):
        if not line.strip():
            continue
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            out.append(f"malformed JSON: {rel}:{n}")
            continue
        if not isinstance(event, dict):
            continue
        kind = event.get("type")
        if kind == "tool_execution_start" and "toolCallId" in event:
            calls.append((n, event))
        elif kind == "tool_execution_end" and "toolCallId" in event:
            results.setdefault(event["toolCallId"], "error" if event.get("isError") else "ok")
    for n, event in calls:
        tool = str(event.get("toolName", "?"))
        status = results.get(event["toolCallId"], "no result")
        out.append(f"{tool} {key_arg(tool, event.get('args'))} {status} {rel}:{n}")
    return out


def read_lines(root, name, out):
    path = root / name
    if not path.is_file():
        out.append(f"missing: {path}")
        return []
    return path.read_text(errors="replace").splitlines()


def files_lines(root):
    out = []
    tip_lines = read_lines(root, "build-tip.txt", out)
    tip = tip_lines[0].strip() if tip_lines else None
    for n, line in enumerate(read_lines(root, "origin-main.txt", out), 1):
        mark = " [build-tip]" if tip and line.split(" ", 1)[0] == tip else ""
        head, _, subject = line.partition(" ")
        out.append(f"{head} {subject}{mark} origin-main.txt:{n}".replace("  ", " "))
    for n, line in enumerate(read_lines(root, "review-item-path.txt", out), 1):
        if line.strip():
            out.append(f"{line.strip()} review-item-path.txt:{n}")
    before_heading = True
    for n, line in enumerate(read_lines(root, "review-item.md", out), 1):
        if line.startswith("## "):
            before_heading = False
            out.append(f"{line} review-item.md:{n}")
        elif before_heading and line.strip():
            out.append(f"{line} review-item.md:{n}")
    for n, line in enumerate(read_lines(root, "review-commits.txt", out), 1):
        if line.startswith("diff --git "):
            parts = line.split()
            if len(parts) >= 4 and parts[3].startswith("b/"):
                out.append(f"{parts[3][2:]} review-commits.txt:{n}")
        elif line and not line[0].isspace() and len(line.split(" ", 1)[0]) >= 6 and \
                all(c in "0123456789abcdef" for c in line.split(" ", 1)[0]):
            out.append(f"{line} review-commits.txt:{n}")
    return out


def main(argv):
    if len(argv) != 2:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    root = Path(argv[1])
    if not root.is_dir():
        print(f"missing evidence directory: {root}", file=sys.stderr)
        return 2
    for phase in PHASES:
        print(f"== {phase}")
        for line in phase_lines(root, phase):
            print(line)
    print("== files")
    for line in files_lines(root):
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
