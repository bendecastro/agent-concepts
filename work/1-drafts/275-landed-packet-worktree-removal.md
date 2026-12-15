# bc-safe-runs: remove a worktree once its packet has landed

Why: In one project 45 drain worktrees built up over a week (plan drafts, replans, worker attempts): the removal clause keeps any dirty worktree, and packet-landed worktrees are always dirty because builders never commit, though every tip was on main.
Done when: The worktree-removal clause in bc-safe-runs (and its kernel mirror) treats a worktree whose diff was applied as a packet to the integration branch as removable after saving that diff to the run folder; plan worktrees likewise once the plan is landed; a pressure test shows a driver removing such a worktree and keeping a truly unlanded one.
Stage: next
Blocked by: nothing
Kind: concept
Source: self-improve (/home/ben/Sync/Automation-reports/agent-reflect/2026-12-15-manicule-drain-run-2-release.md, proposal 4)
Planned: draft; owner picked 2026-12-15
Dependencies: none new

## Steps

- [ ] Edit the removal clause in concepts/bc-safe-runs (and the storage-safety kernel text if it restates it): add packet-landed proof (packet applied on HEAD, diff archived in the run folder).
- [ ] Pressure-test the changed clause per the workspace process, then deploy.

## Outcome

_To be filled when finished or dropped._
