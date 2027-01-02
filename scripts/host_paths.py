"""Host-path pattern and historical exemptions shared by lint and portability."""

import re
from collections.abc import Iterable, Iterator
from pathlib import Path


# Paths that only the person running this check has (their real home), plus the
# author's private config tree. A live file naming one of these is a bug,
# because nobody else can follow it.
#
# Deliberately NOT matched: the author's GitHub username. It appears legitimately
# in the clone URL, the licence, and provenance citations crediting where a design
# decision came from. Attribution is not a portability defect, and conflating the
# two would pressure a future maintainer to strip credit to make a check go green.
# A home of "/" (a container user without a passwd entry) would match every path; skip it.
_HOME = [re.escape(str(Path.home())) + r"(?![\w.-])"] if len(Path.home().parts) > 1 else []
PERSONAL = re.compile("|".join(_HOME + ["Sync/CONFIG"]))

# Historical records: an append-only journal and dated run reports. Their paths
# were accurate on the machine and date they describe, and rewriting them would
# falsify the record.
EXEMPT = {
    ".bc-agent/log.md",
    "work/3-done/2026-08/012-portability.md",  # quotes the problem it exists to solve
    "work/3-done/2026-08/014-bc-wiki-maintain.md",  # quotes a wrong path it records fixing
    "concepts/agent-kernel/CONCEPT.md",  # dated per-harness deploy records
    "concepts/agent-kernel/tests/codex-smoke-2026-06-12.md",
    "scripts/host_paths.py",  # defines the pattern above
}

# Recorded research evidence: council transcripts, measurements, and immutable
# raw sources quote the paths they observed. Rewriting them would falsify the
# evidence, so the whole tree is exempt; maintained plans and concepts are not.
EXEMPT_PREFIXES = ("docs/research/",)


def occurrences(root: Path, paths: Iterable[Path]) -> Iterator[str]:
    """Yield repo-relative file:line entries, once per matching line."""
    for path in paths:
        name = path.relative_to(root).as_posix()
        if name in EXEMPT or name == ".git" or name.startswith((".git/", *EXEMPT_PREFIXES)):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        if not PERSONAL.search(text):
            continue
        for number, line in enumerate(text.splitlines(), 1):
            if PERSONAL.search(line):
                yield f"{name}:{number}"
