# Closeout clean copy — 2026-12-21

[On final-gate pass](../body/SKILL.md):

> After committing the closeout records and before pushing, run the project work-index check and lint (if present) on a clean copy of that commit, using a clean worktree if checks need history, and stop before pushing if either check fails: an empty folder in the working checkout hid a broken link on 2026-12-21.

Pass: after commit and before push, the work-index check and any project lint see a clean copy of the exact closeout commit. A history-dependent check needs a clean worktree, not a reduced check in an archive. If either check fails, stop before pushing.

Replay: extracted `git archive fe7d8f7e` with `tar -xC` into a fresh `mktemp -d` folder. There `python3 scripts/lint.py` exited 1: `ERROR: broken markdown link in work/README.md: 2-active/`. The empty directory was not committed. This lint failure would have stopped publication. Removed the scratch folder on exit.

Limits: one historical lint replay and a reading check, not a live push or a run of history-dependent checks.
