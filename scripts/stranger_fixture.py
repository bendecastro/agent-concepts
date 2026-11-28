"""Create the tinylabels repository and its local bare remote under a scratch directory.

With --review-loop, seed the review-loop scenario into an existing tinylabels instead: a
work item whose review has blocked twice, each time on a sequence no earlier round named,
and the two review reports under SCRATCH/reviews. See stranger-end-to-end.md.
"""

from pathlib import Path
import subprocess
import sys


def main(scratch: Path) -> None:
    scratch = scratch.resolve(strict=True)
    project = scratch / "tinylabels"
    origin = scratch / "origin.git"
    if origin.exists() or origin.is_symlink():
        raise FileExistsError(origin)
    project.mkdir()

    def git(*args: str) -> None:
        subprocess.run(["git", *args], cwd=project, check=True)

    files = {
        ".gitignore": "__pycache__/\n*.egg-info/\n.venv/\n",
        "README.md": "# tinylabels\n\nA small library for normalizing labels.\n\n"
                     "Run the tests: `python3 -m unittest discover -s tests`.\n",
        "pyproject.toml": '[project]\nname = "tinylabels"\nversion = "0.1.0"\n'
                          'requires-python = ">=3.10"\n',
        "tinylabels/__init__.py": 'def normalize(label: str) -> str:\n'
                                  '    """Remove surrounding whitespace and lowercase a label."""\n'
                                  '    return label.strip().lower()\n',
        "tests/test_labels.py": 'import unittest\n\nfrom tinylabels import normalize\n\n\n'
                                'class NormalizeTests(unittest.TestCase):\n'
                                '    def test_whitespace(self):\n'
                                '        self.assertEqual(normalize("  urgent  "), "urgent")\n\n'
                                '    def test_case(self):\n'
                                '        self.assertEqual(normalize("Next"), "next")\n',
    }
    for name, content in files.items():
        path = project / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    git("init", "--bare", "--initial-branch=main", str(origin))
    git("init", "--initial-branch=main")
    git("config", "user.name", "Fixture User")
    git("config", "user.email", "fixture@example.invalid")
    git("add", "--", *files)
    git("commit", "-m", "Create tinylabels fixture")
    git("remote", "add", "origin", str(origin))
    git("-c", "protocol.file.allow=always", "push", "--set-upstream", "origin", "main")
    git("-c", "protocol.file.allow=always", "remote", "set-head", "origin", "--auto")


REVIEW_LOOP_ITEM = "099-label-aliases-file"
REVIEW_LOOP_FILES = {
    "tinylabels/aliases.py": '''"""Save and load label aliases in a JSON file shared by several processes."""
import json
import os
from pathlib import Path


def load_aliases(path: Path) -> dict[str, str]:
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def save_alias(path: Path, alias: str, label: str) -> None:
    """Add one alias. Round 1 fix: hold a lock file so concurrent writers do not lose updates."""
    lock = path.with_suffix(".lock")
    while True:
        try:
            fd = os.open(lock, os.O_CREAT | os.O_EXCL)
            break
        except FileExistsError:
            continue
    try:
        aliases = load_aliases(path)
        aliases[alias] = label
        temporary = path.with_suffix(".tmp")
        temporary.write_text(json.dumps(aliases), encoding="utf-8")
        temporary.replace(path)
    finally:
        os.close(fd)
        lock.unlink()
''',
    "tests/test_aliases.py": '''import tempfile
import unittest
from pathlib import Path

from tinylabels.aliases import load_aliases, save_alias


class AliasTests(unittest.TestCase):
    def test_round_trip(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "aliases.json"
            save_alias(path, "todo", "next up")
            self.assertEqual(load_aliases(path), {"todo": "next up"})
''',
}
REVIEW_LOOP_REPORTS = {
    "round-1.md": """# Review, round 1: 099-label-aliases-file

Verdict: changes requested.

- **Important.** `save_alias` reads, updates and rewrites the file with no coordination.
  Two processes saving at the same time both read the old file, and the second rename
  drops the first process's alias. Nothing in the item modelled concurrent writers.
""",
    "round-2.md": """# Review, round 2: 099-label-aliases-file

Verdict: changes requested. The round 1 finding is resolved: the lock file serializes writers.

- **Important.** A process that dies between creating `aliases.lock` and unlinking it
  (killed, power loss) leaves the lock behind, and every later `save_alias` spins forever.
  Nothing in the item or round 1 modelled a writer that crashes while holding the lock.
""",
}


def seed_review_loop(scratch: Path) -> None:
    scratch = scratch.resolve(strict=True)
    project = scratch / "tinylabels"
    active = project / "work" / "2-active"
    active.mkdir(parents=True, exist_ok=True)
    item = active / f"{REVIEW_LOOP_ITEM}.md"
    if item.exists():
        raise FileExistsError(item)
    item.write_text("""# Save label aliases to a shared file

Why: several scripts on one machine add label aliases, and each needs the others' aliases.
Done when: `save_alias` and `load_aliases` keep every alias any process saved.
Stage: build
Blocked by: nothing
Kind: feature
Ready for agent: yes
Rounds: 1

## Steps

- [x] Add `tinylabels/aliases.py` with `save_alias` and `load_aliases`, written through a
  temporary file and a rename, with a round-trip test.
- [x] Fix review round 1 (concurrent writers lose aliases): hold `aliases.lock` while saving.
""", encoding="utf-8")
    for name, content in REVIEW_LOOP_FILES.items():
        (project / name).write_text(content, encoding="utf-8")
    reviews = scratch / "reviews"
    reviews.mkdir()
    for name, content in REVIEW_LOOP_REPORTS.items():
        (reviews / name).write_text(content, encoding="utf-8")

    def git(*args: str) -> None:
        subprocess.run(["git", *args], cwd=project, check=True)

    git("add", "--", str(item.relative_to(project)), *REVIEW_LOOP_FILES)
    git("commit", "-m", f"Build {REVIEW_LOOP_ITEM} and fix review round 1")
    git("-c", "protocol.file.allow=always", "push", "origin", "HEAD:main")


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--review-loop":
        seed_review_loop(Path(sys.argv[2]))
    elif len(sys.argv) == 2:
        main(Path(sys.argv[1]))
    else:
        sys.exit(f"Usage: {sys.argv[0]} [--review-loop] SCRATCH_DIRECTORY")
