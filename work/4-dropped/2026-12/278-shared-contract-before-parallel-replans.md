# bc-plan-to-pipeline: items replanned together get their shared contract first

Why: Six planners replanned six linked items in parallel, each allowed to edit only its own file. Six of the nine blockers found afterwards were mismatches between two of those plans (who lands first, what one exposes to the other, what a shared outcome is called), which neither planner could fix alone and which took three more check rounds.
Done when: replanning.md tells the driver, when items replanned together name each other, to write the shared contract into every planner's packet before dispatch (landing order, what each item exposes, shared outcome names) or to give the linked chain to one planner; a pressure test shows a driver doing so for two linked items and not doing so for two unrelated ones.
Stage: next
Blocked by: nothing
Kind: concept
Source: self-improve (owner reflection report 2026-12-16, proposal 3)
Who else runs this: a monorepo of services with a tracker (two tickets that change one API get the contract in both ticket bodies); a single-file script project (items never name each other, so the rule adds nothing).
Planned: bc-plan-to-pipeline 2026-12-16
Dependencies: none new
Planned by: pi · anthropic/claude-fable-5-2

## Requirements

1. The trigger is mechanical: an item's text names another item in the same batch (Blocked by, or a reference in Requirements or Steps).
2. The contract is short and lives in the packet and in each item's Requirements, so the plan check can compare both sides.
3. The driver settles a disagreement between siblings before dispatch where it can; an owner-weighted choice still goes to the owner.
4. Read RELATIONSHIPS.md and account for the drain roles that receive replanning packets.
5. One-off so far: note in CONCEPT.md that the rule comes from one session and what would show it is not needed.

## Steps

- [ ] Add the clause to concepts/bc-plan-to-pipeline/body/replanning.md and record the design note in CONCEPT.md; update RELATIONSHIPS.
- [ ] Pressure-test (replay with two linked and two unrelated items), record the run, then deploy and log.

## Outcome

Dropped 2026-12-16 in the owner's planning triage: merged into 282-plan-to-pipeline-survey-mode, shrunk to its simple half (items replanned together that name each other go to one planner); the contract-in-packet branch was dropped as a one-off.
