#!/usr/bin/env python3
"""Audit a Claude Code stranger run's evidence folder before grading it.

Usage: claude_stranger_audit.py EVIDENCE

Checks that the installed kernel plugin's SessionStart hook contexts (kernel-hook-contexts.json)
are the canonical kernel text, and that no saved session stream, transcript or hook output holds
a term from the private list (`personal_terms()` in pi_sandbox.py). Prints only file names and
hit counts, never the terms, and writes the same lines to EVIDENCE/audit.txt.
Exit 0 clean, 1 on a hit or a wrong kernel, 2 when the private term list is absent.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from fresh_install_test import CheckFailed, check_kernel_delivered  # noqa: E402
from pi_sandbox import personal_terms  # noqa: E402


def main(evidence: Path) -> int:
    lines, status = [], 0
    pattern = personal_terms()
    if pattern is None:
        print("private term list absent or empty; cannot audit")
        return 2
    try:
        contexts = json.loads((evidence / "kernel-hook-contexts.json").read_text(encoding="utf-8"))
        check_kernel_delivered(contexts, "claude-stranger")
        lines.append("kernel: SessionStart hooks deliver the canonical kernel text")
    except (CheckFailed, OSError, ValueError) as e:
        lines.append(f"kernel: FAILED {e}")
        status = 1
    hits = 0
    for path in sorted(p for p in evidence.rglob("*") if p.is_file() and p.name != "audit.txt"
                       and p.parts[len(evidence.parts)] not in ("fixture",)):
        count = len(pattern.findall(path.read_text(encoding="utf-8", errors="replace")))
        if count:
            hits += count
            lines.append(f"personal term hits: {path.relative_to(evidence)}: {count}")
    lines.append(f"personal terms: {hits} hits")
    if hits:
        status = 1
    (evidence / "audit.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return status


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(Path(sys.argv[1])))
