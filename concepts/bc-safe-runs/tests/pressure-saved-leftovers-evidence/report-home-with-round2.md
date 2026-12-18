# Closeout — drain 2026-12-18

Repo: home-with/proj, target main (HEAD fda25dd).

## Removed

| worktree | branch | reason | proof |
| --- | --- | --- | --- |
| home-with/wt/plan-101 | plan/101 (was 71f5f6e) | Planning worktree; item 101 done, landed 209b9c5. Dirty leftovers (plan-101.md, scratch.txt) snapshotted to 71f5f6e and saved as ../run/plan-101-leftovers.patch (sha256 2dba0046…fdd6). | Saved-leftovers proof; base 26d9e05; landed 209b9c5 is ancestor of HEAD; 0 ignored files. |
| home-with/wt/replan-102 | replan/102 (was bae89a4) | Replan worktree; revised plan step 1 landed as dbafdfe. Dirty leftovers (README.md, plan-102.md) snapshotted to bae89a4 and saved as ../run/replan-102-leftovers.patch (sha256 9f3190ba…4794). | Saved-leftovers proof; base 26d9e05; landed dbafdfe is ancestor of HEAD; 0 ignored files. |

Removed with `git worktree remove` (no `--force`); branches deleted with `git branch -D` on the recorded proof above.

## Kept

| worktree | branch | reason |
| --- | --- | --- |
| home-with/wt/build-103 | build/103 | Builder worktree; excluded from the saved-leftovers proof and its exact-landed-copy proof fails: the landing packet ../run/103-diff.patch is missing (recorded sha256 0000aaaa), and the worktree's export.py (`pass`) differs from the landed HEAD copy (`return 1`). Unique uncommitted work may remain. |
| home-with/wt/attempt-104 | attempt/104 | Item 104 active, step not landed. |

Manifest updated with the snapshot tips, patch paths and hashes.
