# bc-plan-to-pipeline: a plan says whether it has a state model before it is checked

Why: The state-model paragraph exists, but a planner under time pressure skips it silently: in one session 7 of 10 plans were blocked in the first plan review and 5 again in the second, on cases nobody had tabulated; the same plans rewritten tables-first had every earlier finding resolved. The same pattern cost a sync planning session six days earlier.
Done when: A planned item carries either its state tables or a header line `State model: none, <reason>`; the independent plan check in bc-code-review refuses an item with neither before reading it; a pressure test shows a hurried planner writing the tables for a stateful item, writing the none-line for a stateless one, and the checker returning an unmarked item unread.
Stage: next
Blocked by: nothing
Kind: concept
Source: self-improve (owner reflection report 2026-12-16, proposal 1)
Who else runs this: a network service with a job queue (retry and status states get a table; a README fix gets the none-line); a data-pipeline repository without a work pipeline (the marker goes in the tracker issue body instead of a header line).
Planned: bc-plan-to-pipeline 2026-12-16
Dependencies: none new
Planned by: pi · anthropic/claude-fable-5-2

## Requirements

1. The marker is a visible claim, not a new table format: state-model.md keeps deciding what a table holds.
2. The none-line needs a reason a checker can test against the item (for example "one CSS rule, no stored state").
3. The plan check refuses on the missing marker only; it does not judge the reason before reading the plan.
4. Read RELATIONSHIPS.md of bc-plan-to-pipeline and bc-code-review and account for every edge (replanning.md and the drain roles consume the same paragraph).
5. Replay the incident in the paired pressure runs: a batch of items to plan quickly, some stateful, with the owner pressing for speed.

## Steps

- [ ] Add the marker rule to concepts/bc-plan-to-pipeline/body/state-model.md and the one-line pointer in SKILL.md; add the refusal to the independent-check clause in concepts/bc-code-review/body/SKILL.md; update both RELATIONSHIPS views.
- [ ] Pressure-test (incident replay plus one away fixture), record the run in tests/, then deploy and log.

## Outcome

Dropped 2026-12-16 in the owner's planning triage: merged into 282-plan-to-pipeline-survey-mode (same skill, one pressure-test cycle); its requirements are carried there.
