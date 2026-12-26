# A dropped child result does not take its checked findings with it

Why: a session dropped a planner's draft for good reasons and lost a verified bug the planner had found. The replacement plan told the builder to copy the code with that bug.
Done when: `bc-durable-subagents` says that before a child's result is replaced or dropped, its checked findings are listed and each one is carried over or answered.
Stage: later
Blocked by: nothing
Kind: feature
Source: self-improve
Who else runs this: a web shop whose reviewer's report is rejected as too broad but names one real checkout bug; a data pipeline where a slow rewrite is dropped after its worker found a wrong time zone. In both, the finding reaches the next task or gets a written reason why not.

## Steps

- [ ] needs planning

## Notes

Observed 2026-12-26 at `f4f92bb2`, in a session of the owner's configuration repository. Report: `2026-12-26-quota-push-session.md` in the reflection report folder, proposal 3.

- **What happened.** At 16:50:00 GMT the planner reported: "The copied check compares a formatted low-quota string, so 14% then 13% fails confirmation." At 17:09 the parent dropped the planner's 58 KB draft as too heavy and wrote its own. The new plan (Scripts item 234) said to port that check. Nobody noticed until the reflection at 17:28; the builder was told then.
- **Checked.** Run on copies with readings of 14, 13, 12, 11 and 10%, the check never restored. With a fixed reason instead of the number in the text, it restored at the second reading.
- **How often.** Once. Where else it did not happen: not known.
- **What the change would have done.** The bug would have been listed when the draft was dropped, and gone into the new plan. It would not help with a finding the child never reports.
- **What covers part of it today.** "Secure on receipt" in `concepts/bc-durable-subagents/body/SKILL.md` covers commits and patches, not findings. The reflection skill found it, but late.
- **Proposed wording.** "Before replacing or dropping a child's result, list its checked findings and carry each one over, or say why not."
- **Cost (estimate).** One sentence and the pressure test for a changed concept.
- **Overlaps.** No open draft.

## Outcome

<Filled when the item is finished or dropped: what happened, or why it was dropped.>
