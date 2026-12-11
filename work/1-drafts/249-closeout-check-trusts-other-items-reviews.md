# The closeout check trusts other items' reviews of later changes

Why: When several items that touch the same files close together, `work_index.py --check` marks each earlier item's review stale, because later items changed its files after its review. The only way through is a driver-attested `Review: approved by driver at <base>..<final>` line on each item. That line proves nothing new and weakens the check. In one Manicule drain (2026-12-11) all five closing items needed it, and the first attempt also put the `Gate:` line in the item header and used the full release command, which the check rejects without saying where the line goes or which command it accepts.
Done when: a reviewed path that changed after an item's review is not stale when every commit that changed it after the review is inside the approved `Review:` range of another item in the same closeout. The errors for a missing or misplaced `Gate:` line say that records go in a step's Notes and name the accepted command (`closeout.full_gate`). The project copies receive the change through the usual scaffold sync.
Stage: next
Blocked by: nothing
Kind: tests
Source: self-improve ~/Sync/Automation-reports/agent-reflect/2026-12-11-manicule-fill-in-drain-session.md (proposal 4)
Who else runs this: a project whose items close one at a time sees no change. A project that drains chained items in one closeout stops needing driver-attested review lines.

## Steps

- [ ] Plan with bc-plan-to-pipeline.

## Outcome

<Filled when the item is finished or dropped: what happened, or why it was dropped.>
