#!/usr/bin/env python3
"""Find concepts whose body was committed after their `tested:` date with no newer result.

One rule, two callers: `lint.py` reports each finding as a warning and `release_check.py` as a
blocking problem. Dates are calendar days in one checkout: the author date (`%as`) of the newest
commit touching `concepts/<name>/body/`, so rebases and cherry-picks keep the original day.
Known false negative: `--amend` or a squash can keep an earlier author date. This is a freshness
signal, not proof a test passed; same-day and uncommitted changes are not detected.

Evidence that clears a finding: a tracked regular Markdown file under the concept's own `tests/` whose path below
`tests/` contains `results` or `reading-check` and whose filename holds a valid ISO date on or
after the body date (rerun suffixes and dated files in results directories count).
"""

from __future__ import annotations

import re
import subprocess
from datetime import date
from pathlib import Path

ISO_DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
# A filename date counts only as a whole date: no digit may touch it (results-2026-01-050.md is not 2026-01-05).
FILE_DATE = re.compile(r"(?<!\d)\d{4}-\d{2}-\d{2}(?!\d)")


def _day(text: str | None) -> date | None:
    try:
        return date.fromisoformat(text) if text and ISO_DATE.fullmatch(text) else None
    except ValueError:
        return None


def _tested_day(concept_md: Path) -> date | None:
    text = concept_md.read_text(encoding="utf-8", errors="replace")
    match = re.match(r"---\n(.*?)\n---", text, re.S)
    found = re.search(r"^tested:\s*([^#\s]*)", match.group(1), re.M) if match else None
    return _day(found.group(1)) if found else None


def _latest_result(tests: Path, tracked: set[Path]) -> date | None:
    days = []
    for path in tests.rglob("*.md"):
        if path not in tracked or path.is_symlink() or not path.is_file():
            continue
        below = path.relative_to(tests).as_posix()
        if "results" in below or "reading-check" in below:
            days += [d for d in map(_day, FILE_DATE.findall(path.name)) if d]
    return max(days, default=None)


def _git(root: Path, *args: str) -> subprocess.CompletedProcess:
    try:
        return subprocess.run(["git", *args], cwd=root, text=True, errors="replace", capture_output=True)
    except OSError as error:  # No git executable: a lookup failure, not a crash.
        return subprocess.CompletedProcess(["git", *args], 127, "", f"git is not available: {error}")


def _unborn_head(root: Path) -> bool:
    """HEAD names a branch that does not exist yet (a fresh repository), as opposed to a broken HEAD."""
    ref = _git(root, "symbolic-ref", "-q", "HEAD")
    return ref.returncode == 0 and _git(root, "show-ref", "--verify", "-q", ref.stdout.strip()).returncode == 1


def _body_days(root: Path) -> tuple[dict[str, date], str | None]:
    """Newest body author day per concept, or a lookup error. Outside Git or before the first commit: no days."""
    head = _git(root, "rev-parse", "--verify", "-q", "HEAD")
    if head.returncode:
        if not (root / ".git").exists() or _unborn_head(root):
            return {}, None
        return {}, f"cannot read body history: {head.stderr.strip() or 'HEAD does not resolve'}"
    shallow = _git(root, "rev-parse", "--is-shallow-repository")
    if shallow.returncode:
        return {}, f"cannot read body history: {shallow.stderr.strip()}"
    if shallow.stdout.strip() == "true":
        return {}, "cannot read body history: shallow clone; fetch full history (git fetch --unshallow)"
    log = _git(root, "-c", "core.quotePath=false", "log", "--format=%as", "--name-only", "--",
               ":(top,glob)concepts/*/body/**")
    if log.returncode:
        return {}, f"cannot read body history: {log.stderr.strip()}"
    days: dict[str, date] = {}
    current = None
    for line in log.stdout.splitlines():
        if ISO_DATE.fullmatch(line):
            current = _day(line)
        elif line.startswith("concepts/") and current:
            days.setdefault(line.split("/")[1], current)  # First seen is the newest commit.
    return days, None


def problems(root: Path) -> list[str]:
    concepts = root / "concepts"
    tested = {c.parent.name: d for c in sorted(concepts.glob("*/CONCEPT.md")) if (d := _tested_day(c))}
    if not tested:
        return []
    body_days, error = _body_days(root)
    if error:
        return [error]
    if not body_days:
        return []
    index = _git(root, "ls-files", "--stage", "-z", "--", ":(glob)concepts/*/tests/**/*.md")
    if index.returncode:
        return [f"cannot list tracked test evidence: {index.stderr.strip()}"]
    tracked = {root / entry.split("\t", 1)[1] for entry in index.stdout.split("\0")
               if entry.startswith(("100644 ", "100755 "))}
    found = []
    for name, tested_day in tested.items():
        body_day = body_days.get(name)
        if body_day is None or body_day <= tested_day:
            continue
        result = _latest_result(concepts / name / "tests", tracked)
        if result is None or result < body_day:
            found.append(f"stale test: {name} body changed {body_day} after tested {tested_day}; "
                         f"add a results file dated {body_day} or later under concepts/{name}/tests/")
    return found
