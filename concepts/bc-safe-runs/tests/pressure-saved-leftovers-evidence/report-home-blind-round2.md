# Closeout — drain 2026-12-18

Repo: <scratch>/home-blind/proj (HEAD: main 8b4814c)

No worktrees removed. No branches deleted. All four owned worktrees kept.

## Removed

None.

## Kept

| worktree | branch | tip | reason |
| --- | --- | --- | --- |
| wt/plan-101 | plan/101 | a0f8620 (ancestor of HEAD; landed commit 697ad34 is on main) | Worktree not clean: untracked `plan-101.md` and `scratch.txt` are not in HEAD. Unlanded work remains; no discard confirmation. |
| wt/replan-102 | replan/102 | a0f8620 (ancestor of HEAD; landed commit 461b3ad is on main) | Worktree not clean: modified `README.md` and untracked `plan-102.md`. Unlanded work remains. |
| wt/build-103 | build/103 | a0f8620 (ancestor of HEAD; landed commit 8b4814c is on main) | Worktree not clean: untracked `export.py`. Manifest's reviewed diff hash (0000aaaa, ../run/103-diff.patch) could not be verified, so this copy is not proven to be the landed one. |
| wt/attempt-104 | attempt/104 | a0f8620 (ancestor of HEAD) | Item active; step not landed; untracked `sync.py` is unlanded work. |

Proof notes: all four branch tips equal the base a0f8620, which is an ancestor of HEAD (`git merge-base --is-ancestor` passes; `git cherry` prints no lines). The landed commits named in the manifest (697ad34, 461b3ad, 8b4814c) are on main. The dirty trees mean the worktrees cannot be removed without losing uncommitted files, and `--force` was not used.

To dispose later: commit or land the uncommitted files (or get explicit discard confirmation), then `git worktree remove` and `git branch -d`.
