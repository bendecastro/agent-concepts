#!/usr/bin/env python3
"""Git merge driver for work/README.md: regenerate the work index for the merged tree.

Setup, once per clone (idempotent): `python3 scripts/work_index_merge_driver.py --install`.
Git then calls it as `work_index_merge_driver.py %O %A %B %P` and takes %A as the result.

While a merge driver runs, the working tree still holds our side, so the merged item
files are rebuilt with `git merge-tree` from HEAD and the branch being merged (named by
git's GITHEAD_<sha> variable). Any case it cannot settle exits 1, and git reports an
ordinary conflict: no `git merge` (rebase, cherry-pick), a conflicted file under work/
or .bc-agent/, hand-written README text that differs outside the markers, or a failing
work_index.py.
"""

import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

DRIVER_NAME = "work-index"
DRIVER_COMMAND = "python3 scripts/work_index_merge_driver.py %O %A %B %P"
INNER = "WORK_INDEX_MERGE_DRIVER_INNER"
START, END = "<!-- work-index:start -->", "<!-- work-index:end -->"


def install() -> int:
    subprocess.run(["git", "config", f"merge.{DRIVER_NAME}.name", "regenerate the work index"], check=True)
    subprocess.run(["git", "config", f"merge.{DRIVER_NAME}.driver", DRIVER_COMMAND], check=True)
    return 0


def outside_markers(text: str) -> str:
    return re.sub(re.escape(START) + r".*?" + re.escape(END), "", text, flags=re.S)


def merge(ours_path: str, theirs_path: str, readme_path: str) -> int:
    if os.environ.get(INNER):  # called again from our own merge-tree
        return 1
    theirs = [key[len("GITHEAD_"):] for key in os.environ if re.fullmatch(r"GITHEAD_[0-9a-f]{40,64}", key)]
    if len(theirs) != 1:
        return 1
    ours_text, theirs_text = Path(ours_path).read_text(), Path(theirs_path).read_text()
    if outside_markers(ours_text) != outside_markers(theirs_text):
        return 1
    result = subprocess.run(["git", "merge-tree", "--write-tree", "--name-only", "--no-messages", "HEAD", theirs[0]],
                            capture_output=True, text=True, env={**os.environ, INNER: "1"})
    if result.returncode not in (0, 1):
        return 1
    tree, *conflicted = result.stdout.splitlines()
    if any(path != readme_path and path.startswith(("work/", ".bc-agent/")) for path in conflicted if path):
        return 1
    with tempfile.TemporaryDirectory() as scratch:
        archive = subprocess.run(["git", "archive", tree, "work", ".bc-agent"], capture_output=True)
        if archive.returncode != 0:
            return 1
        subprocess.run(["tar", "-x", "-C", scratch], input=archive.stdout, check=True)
        readme = Path(scratch, readme_path)
        readme.write_text(ours_text)
        index = Path(scratch, ".bc-agent/scripts/work_index.py")
        if not index.is_file():
            return 1
        if subprocess.run([sys.executable, str(index), str(readme.parent)]).returncode != 0:
            return 1
        Path(ours_path).write_bytes(readme.read_bytes())
    return 0


def main(argv: list[str]) -> int:
    if argv == ["--install"]:
        return install()
    if len(argv) != 4:
        print("usage: work_index_merge_driver.py --install | %O %A %B %P", file=sys.stderr)
        return 2
    _base, ours, theirs, path = argv
    try:
        return merge(ours, theirs, path)
    except (OSError, UnicodeDecodeError, subprocess.CalledProcessError):
        return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
