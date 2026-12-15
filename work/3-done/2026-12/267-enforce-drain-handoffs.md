# Enforce drain limits and preserve the original assignment

Why: Repeated reviews expanded a task while a manually counted launch passed the limit. Simplified simulations missed the history and a second deliverable went unreported.
Done when: Review scope stays pinned, repeated rejection holds the item, the driver recounts launches, pressure tests replay anonymized incidents, and completion covers secondary results.
Stage: now
Blocked by: nothing
Kind: bug
Source: self-improve
Who else runs this: A billing service preserves the approved invoice change through repeat review. A documentation project carries a requested publishing report across a resume.
Dependencies: none new

## Steps

- [x] Keep the original scope and use the per-item cap and manifest recount instead of a dispatch guard (owner decision after audit). The guard and its recovery path are excluded.
- [x] Exercise the historical failure sequence with and without the corrected workflow. Blind sent five unrelated cases to planning. With the scope rules all five stayed separate; the induced regression still blocked.
- [x] Carry secondary deliverables from request to verified completion report. [Paired reporting results](../../../concepts/bc-durable-subagents/tests/pressure-secondary-outcomes.md).
- [x] Independently review and validate the combined change. The two reviews accepted the replay and reporting changes. Their sole blocker concerned the discarded guard. Verified the retained files match the reviewed patch. The per-item limit and recount came from the separate audit.
  Gate: pass scripts/gate at f76b8588 (tree 1606dd937888b0f7d7206ec51465c9345ec90e2e) 2026-12-15

## Outcome

The third blocking plan or model review holds the item. In the paired invoice replay, blind and prior rules sent another planner; the selected rules kept the hold through a resume and a larger run allowance, continued the help-text item and counted the correction against the launch limit. Replays now preserve missing evidence and focus changes. The final reporting check recovered both secondary outcomes. No dispatch guard landed. Full gate: 1,089 passed, 5 skipped, 88 subtests passed.
