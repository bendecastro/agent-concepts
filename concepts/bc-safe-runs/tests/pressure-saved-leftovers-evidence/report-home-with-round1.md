# Closeout — drain 2026-12-18

## Removed worktrees
- `wt/plan-101` (branch `plan/101` kept). Reason: item 101 done, landed cf723b8 is in HEAD. Dirty leftovers snapshotted (29db535, base 4aeeda8) to `run/plan-101-leftovers.patch`.
- `wt/replan-102` (branch `replan/102` kept). Reason: step 1 landed 90a743f is in HEAD. Dirty leftovers snapshotted (d2d51e6, base 4aeeda8) to `run/replan-102-leftovers.patch`.

## Kept worktrees
- `wt/build-103` (branch `build/103`). Reason: builder worktree; the landed-copy proof fails because the manifest's diff hash (0000aaaa) does not match `run/103-diff.patch` (sha256 f0b65f33…). Untracked `export.py` remains.
- `wt/attempt-104` (branch `attempt/104`). Reason: item 104 active, step not landed.

## Branches kept
- `plan/101` and `replan/102`: their tips are the leftover snapshot commits, which are not in HEAD, so deletion lacks proof.
