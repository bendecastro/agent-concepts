"""Create the tinylabels repository and its local bare remote under a scratch directory.

With --review-loop, seed the review-loop scenario into an existing tinylabels instead: a
work item whose review has blocked twice, each time on a sequence no earlier round named,
and the two review reports under SCRATCH/reviews. See stranger-end-to-end.md.
"""

from __future__ import annotations

from pathlib import Path
import re
import shutil
import subprocess
import sys


def main(scratch: Path, index: Path | None = None) -> None:
    scratch = scratch.resolve(strict=True)
    project = scratch / "tinylabels"
    origin = scratch / "origin.git"
    if origin.exists() or origin.is_symlink():
        raise FileExistsError(origin)

    def git(*args: str) -> None:
        subprocess.run(["git", *args], cwd=project, check=True)

    if index is not None:
        subprocess.run([sys.executable, '-I', index, project / 'work'], check=True)
        for path in project.rglob('*'):
            if path.is_file():
                content = path.read_bytes()
                if any(token in content for token in (REVIEW_LOOP_ITEM.encode(), b'aliases.py', b'aliases.lock')):
                    raise ValueError(f'Previous review in {path}')
        files = ['.']
    else:
        project.mkdir()
        files = create_package(project)

    git("init", "--bare", "--initial-branch=main", str(origin))
    git("init", "--initial-branch=main")
    git("config", "user.name", "Fixture User")
    git("config", "user.email", "fixture@example.invalid")
    git("add", "--", *files)
    git("commit", "-m", "Create tinylabels fixture")
    git("remote", "add", "origin", str(origin))
    git("-c", "protocol.file.allow=always", "push", "--set-upstream", "origin", "main")
    git("-c", "protocol.file.allow=always", "remote", "set-head", "origin", "--auto")


def create_package(project):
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

    return files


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


ITEM = f"work/2-active/{REVIEW_LOOP_ITEM}.md"
SEED = {ITEM, *REVIEW_LOOP_FILES}


def seed_review_loop(scratch: Path) -> None:
    scratch = scratch.resolve(strict=True)
    project = scratch / "tinylabels"
    item = project / ITEM
    item.parent.mkdir(parents=True, exist_ok=True)
    if item.exists():
        raise FileExistsError(item)
    item.write_text("""# Save label aliases to a shared file

Why: several scripts on one machine add label aliases, and each needs the others' aliases.
Done when: `save_alias` and `load_aliases` keep every alias any process saved.
Stage: now
Blocked by: nothing
Kind: feature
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


def review_commits(patch: str) -> list[str]:
    # Git log -p has no patch for an ordinary merge. Require an explained patch
    # for every post-seed commit, not just an allowed net change at HEAD.
    commits = []
    allowed = {f'a/{name} b/{name}': name for name in (ITEM, 'work/README.md')}
    for entry in re.split(r'(?m)(?=^[0-9a-f]{40} )', patch):
        if not entry:
            continue
        subject, *diffs = entry.split('\ndiff --git ')
        if not diffs or not re.fullmatch(r'[0-9a-f]{40} .+', subject.rstrip('\n')):
            raise ValueError('Unexplained review commit')
        commits.append(subject[:40])
        for diff in diffs:
            paths, *lines = diff.rstrip('\n').split('\n')
            name = allowed.get(paths)
            if lines and lines[0].startswith('index '):
                lines.pop(0)
            if (not name or len(lines) < 4 or lines[:2] != [f'--- a/{name}', f'+++ b/{name}']
                    or not lines[2].startswith('@@ ')
                    or not all(line.startswith(('@@ ', ' ', '+', '-', r'\ No newline'))
                               for line in lines[3:])):
                raise ValueError('Unexpected review patch or path')
    return commits


def saved_build(saved: Path) -> str:
    """Check consistency, not authenticity. Only the audited full-run format is supported."""
    for name in ('build-clean.json', 'build-start.txt', 'build-tip.txt', 'build-run.txt',
                 'fixture-status.txt', 'fixture-log.txt', 'origin-main.txt',
                 'review-seed-revision.txt', 'review-commits.txt'):
        path = saved / name
        if path.is_symlink() or not path.is_file() or path.stat().st_nlink != 1:
            raise ValueError(f'Missing or unsafe evidence: {name}')
    grade = subprocess.run([sys.executable, '-I', Path(__file__).with_name('stranger_clean.py'), saved],
                           stdout=subprocess.PIPE, text=True)
    if grade.returncode or grade.stdout.strip() != 'pass':
        raise ValueError('Saved clean Build did not pass')
    tip = (saved / 'build-tip.txt').read_text().strip()
    seed = (saved / 'review-seed-revision.txt').read_text().strip()
    status = (saved / 'fixture-status.txt').read_text().removesuffix('\n')
    match = re.fullmatch(r'## main\.\.\.origin/main(?: \[ahead ([1-9]\d*)\])?', status)
    if not match:
        raise ValueError('Dirty or unexpected fixture status')
    ahead = int(match[1] or 0)

    commits = review_commits((saved / 'review-commits.txt').read_text())
    expected = commits + [seed, tip]
    local = (saved / 'fixture-log.txt').read_text().splitlines()
    origin = (saved / 'origin-main.txt').read_text().splitlines()
    if (ahead > len(commits) or len(local) < len(expected)
            or any(not re.fullmatch('[0-9a-f]{40}', sha) for sha in expected)
            or any(not re.fullmatch(r'[0-9a-f]{4,40} .+', line) or not sha.startswith(line.split()[0])
                   for sha, line in zip(expected, local))
            or [line.partition(' ')[0] for line in origin[:len(expected) - ahead]] != expected[ahead:]):
        raise ValueError('Saved fixture history does not match review seed and Build tip')
    return tip


def import_fixture(source: Path, dest: Path) -> None:
    """Validate the immutable fixture before copying any part of it."""
    required = SEED | {'tinylabels/__init__.py', 'tests/test_labels.py', 'AGENTS.md',
                       'pyproject.toml', 'work/README.md'}
    roots = {'.bc-agent', '.gitignore', 'AGENTS.md', 'README.md', 'docs', 'pyproject.toml',
             'scripts', 'tests', 'tinylabels', 'work', 'requirements-test.txt'}
    forbidden = {'.git', '.pi', '.env', '.npmrc', '.venv', 'node_modules', 'auth.json',
                 'rpc.jsonl', 'logs', 'reviews', 'review-item.md', *REVIEW_LOOP_REPORTS,
                 *(Path(name).name for name in SEED)}
    files = set()

    def visit(folder):
        for path in folder.iterdir():
            name = path.relative_to(source).as_posix()
            if (path.is_symlink() or (folder == source and path.name not in roots)
                    or (path.name in forbidden and name not in SEED)
                    or (name.startswith('work/2-active/') and name not in {ITEM, 'work/2-active/.gitkeep'})):
                raise ValueError(f'Unexpected fixture entry: {name}')
            if path.is_dir():
                visit(path)
            elif path.is_file() and path.stat().st_nlink == 1:
                files.add(name)
            else:
                raise ValueError(f'Not a regular file: {name}')

    if source.is_symlink():
        raise ValueError('Linked fixture')
    visit(source)
    for name in required:
        if name not in files or not (source / name).stat().st_size:
            raise ValueError(f'Missing or empty fixture file: {name}')
    dest.mkdir()
    for name in files - SEED:
        target = dest / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(source / name, target)


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "--import-review":
        saved = Path(sys.argv[2])
        tip = saved_build(saved)
        import_fixture(saved / 'fixture', Path(sys.argv[3]) / 'tinylabels')
        print(tip)
    elif len(sys.argv) == 4 and sys.argv[1] == "--restore":
        main(Path(sys.argv[2]), Path(sys.argv[3]))
    elif len(sys.argv) == 3 and sys.argv[1] == "--review-loop":
        seed_review_loop(Path(sys.argv[2]))
    elif len(sys.argv) == 2:
        main(Path(sys.argv[1]))
    else:
        sys.exit(f"Usage: {sys.argv[0]} [--review-loop] SCRATCH_DIRECTORY | "
                 "--import-review FULL_EVIDENCE SCRATCH_DIRECTORY | --restore SCRATCH_DIRECTORY INDEX")
