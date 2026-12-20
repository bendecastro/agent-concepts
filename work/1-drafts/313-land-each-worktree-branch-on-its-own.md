# Land each worktree branch as its own commit

Why: In a session in another project on 2026-12-20 three worker branches were landed as one combined cherry-pick. Afterwards neither ancestry nor `git cherry` could prove any of them landed, so `bc-safe-runs` rightly refused their removal and three worktrees were left behind.
Done when: `bc-durable-subagents` tells the integrating parent to land each completed worktree branch as its own merge or cherry-pick, so the removal proof in `bc-safe-runs` holds; a pressure test shows an agent with several finished branches lands them separately.
Stage: next
Blocked by: nothing
Kind: concept
Source: self-improve, private reflection report of 2026-12-20 (simplicity-map session) (proposal 6; the owner's pick, 2026-12-20)
Who else runs this: a project that squashes on purpose (the clause must allow a recorded squash with the per-branch tips noted in the manifest); a harness with no worktrees (clause does not apply).
Settled:
- Owner, 2026-12-20: picked proposal 6 of the report.

## Evidence

- That project's commit `d65b3ac4b` combined branches `fix-front`, `fix-app`, `fix-rest`; at close `git cherry HEAD <tip>` printed one `+` line for each, while their diffs against `d65b3ac4b` were empty.
- Run manifest: the 2026-12-20 map-steps swarm run manifest on the owner's machine ("Kept …").

## Steps

- [ ] Plan this item (bc-draft-to-ready).

## Outcome

