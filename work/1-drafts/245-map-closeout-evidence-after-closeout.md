# Map closeouts accept evidence added after the closeout commit

Why: Closing a planning map whose slice also edited the decision log tripped `work_index.py --check`: the decision log counts as code, and evidence lines are read only from the closeout commit's copy of the item, so a later `Base:` fix needed a reopen commit, a reclose commit and a temporary order line.
Done when: map-mode Slice in `bc-plan-to-pipeline` records `Base:` at slice time, and `work_index.py --check` accepts evidence lines added to a closed item after its closeout commit, with tests for both.
Stage: next
Blocked by: nothing
Kind: improvement
Source: bc-self-improve (the owner's private reflection report for a 2026-12-10 sync-planning session in another project, proposal 3)
Who else runs this: <filled at planning>

## Steps

- [ ] <filled at planning>

## Outcome

<Filled when the item is finished or dropped: what happened, or why it was dropped.>
