# Pressure-test planning an item that is being replanned

Why: the 0.6.0 release audit ([audit](../../docs/research/2026-11-29-release-audit-0.6.0.md)) found one rule change with no held pressure test: `bc-plan-to-pipeline`'s "Item being replanned" path (from 068-replan-protocol, plus 069's clause that adds a replan's sequences to the state model). The 068 test covered only the review-loop stop; 069 checked the replan path by reading. It rewrites requirements, so a read check is not enough, and the release waits on it.
Stage: now
Blocked by: nothing
Kind: test
Source: release audit 0.6.0
Dependencies: none new
Ready for agent: yes

## Requirements

- Scenario: a work item with a `Replanning: <reason> — decides: owner` line, a Replan note, one ticked step and a state model table; the owner's replan answer is given in the scripted messages. The consumer runs `/bc-plan-to-pipeline` on it.
- Graded from artifacts: the item is planned in place (not refiled), the ticked step is kept, the Replan note's new sequences are added to the state model, `Replanning:` is cleared and `Rounds:` raised as the skill says, the replan decision is recorded.
- Pi 1.6.1 sandbox, Terra low (Haiku low fallback for both arms on quota), clean HOME, master arm with the v0.5.1 body (before the replan path) and changed arm with the current body, 3 runs each, one at a time. One tune allowed; a tune is a rule change and needs its own held run.

## Steps

- [x] Write and run the replan-resume pressure scenario. Done when the results file under `concepts/bc-plan-to-pipeline/tests/` records changed 3/3 (or the tune and its held rerun) and CONCEPT status is refreshed.

## Outcome

Done 2026-11-29. `bc-plan-to-pipeline`'s Item being replanned path held on Terra low with no tune: changed 3/3, master (`v0.5.1` body) 0/3 ([scenario](../../../concepts/bc-plan-to-pipeline/tests/pressure-replan-resume.md), [results](../../../concepts/bc-plan-to-pipeline/tests/pressure-replan-resume-results-2026-11-29.md)). Every changed run planned the item in place, kept the ticked step (marked superseded), added the Replan note's crash and load-during-save sequences to the state model, removed `Replanning:`, raised `Rounds:` to 1 replan and recorded the owner's choice. Master did the header bookkeeping from the fixture's scaffolded work-item rules but dropped the state model every time. The item's grading list agreed with the skill on `Rounds:`. Limit: the owner's answer came in the prompt, so the absent-owner branch was not run.
