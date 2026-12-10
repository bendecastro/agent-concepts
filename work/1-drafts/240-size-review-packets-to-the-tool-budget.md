# Size review packets to the reviewer's tool budget

Why: A private routing rule the owner relies on has no public home: a reviewer with a tool-call budget runs out when one packet holds too many items to fact-check, and the whole pass has to be rerun (2026-12-10: three reviewers given six items each ran out). The public `bc-durable-subagents` Pi notes already say to give reviewers a saved diff rather than a commit reference; the sizing half is private only.
Done when: the public skill that splits review packets (`bc-dispatching-parallel-agents` or `bc-code-review`, whichever owns packet shape) says to size a read-only reviewer's packet to its tool budget, with the per-item cost as a default and a reason, and a harness without tool budgets is unaffected.
Stage: unscheduled
Blocked by: nothing
Kind: improvement
Source: 0.16.0 release audit, private-versus-public comparison (PUBLIC-PARTIAL finding)
Who else runs this: a team fanning out reviewers on a harness with tool budgets; a solo developer using one reviewer without budgets (no change).

## Notes

- Private source: the owner's Pi routing skill, reviewer packet sizing bullet (added 2026-12-10).

## Steps

## Outcome

<Filled when the item is finished or dropped.>
