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
- [x] Carry secondary deliverables from request to verified completion report. [Paired reporting results](../../concepts/bc-durable-subagents/tests/pressure-secondary-outcomes.md).
- [ ] Independently review and validate the combined change.

## Outcome

Pending.
