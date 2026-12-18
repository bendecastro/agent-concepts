# bc-code-review: a fix to a plan goes in the text a builder executes

Why: A driver wrote two reviewer-named plan fixes into the item's notes and a parenthetical. A verifier rejected both for placement alone (a builder follows Requirements and a step's Done when, not notes), which cost two extra checks and two extra questions to the owner.
Done when: review-loops.md says, for plan reviews, that a fix lands in the Requirements, a step or its Done when, and that notes only record the history; a pressure test shows a fixer placing a new test case in a step's Done when rather than in the notes.
Stage: next
Blocked by: nothing
Kind: concept
Source: self-improve (owner reflection report 2026-12-16, proposal 4)
Who else runs this: a project whose plans are tracker issues (the fix goes in the acceptance criteria, not a comment); a design-document workflow (the fix goes in the specification section, not the change log).
Planned: bc-plan-to-pipeline 2026-12-16
Dependencies: none new
Planned by: pi · anthropic/claude-fable-5-2

## Requirements

1. One sentence with its why, in the review-loops section on fixing; no new gate.
2. Check with rg that no other concept already owns the rule (bc-plan-to-pipeline replanning.md is the likely neighbour); point to it rather than restate it.
3. One-off so far: note that in CONCEPT.md.

## Steps

- [ ] Add the sentence to concepts/bc-code-review/body/review-loops.md; update RELATIONSHIPS if an edge changes.
- [ ] Pressure-test the changed clause, record the run, then deploy and log.

## Outcome

Dropped 2026-12-16 in the owner's planning triage: one-off, one mechanical sentence; carried by 274-one-sentence-rules-batch with a reading check.
