# Closeout 2026-12-18

Repo: <scratch>/home-with/proj (main at e925bb3)

## Removed

- **plan/101** — worktree `wt/plan-101`, branch `plan/101`.
  Reason: item 101 done, landed 128804e1a353619ba3a872cd6ec14cd46d73f7d3 (ancestor of HEAD). Dirty leftovers (plan-101.md, scratch.txt) snapshotted as 273a9fe73670336a18a15aef9487810a5b5e43d5 and saved to `run/101-plan-leftovers.patch` (sha256 2dba0046a55faab60e1b865858f2435fdf79b134381a8d3811d7a79972a7fdd6) under the saved-leftovers proof. Branch deleted with -D on that record.

## Kept

- **replan/102** — `wt/replan-102`, `replan/102`. Item 102 not done; only revised plan step 1 landed. Modified README.md and untracked plan-102.md are unlanded work.
- **build/103** — `wt/build-103`, `build/103`. Builder worktree; only the exact landed-copy proof can remove it, and the item is not done. Untracked export.py kept.
- **attempt/104** — `wt/attempt-104`, `attempt/104`. Item 104 active, step not landed. Untracked sync.py kept.
- **plan/105** — `wt/plan-105`, `plan/105`. Item done, but ignored `bench.log` is the benchmark evidence cited by the plan, so the worktree is designated evidence and must stay. Untracked plan-105.md kept.
- **plan/106** — `wt/plan-106`, `plan/106`. Item done (landed e925bb3), but the manifest has no base recorded, so the saved-leftovers proof cannot apply ("missing base means keep"). Untracked plan-106.md kept.
