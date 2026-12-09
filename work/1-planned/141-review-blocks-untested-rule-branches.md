# Review blocks rule branches that land without a test

Why: the 0.11.0 release audit found three changed rules with no held pressure test, all from items closed earlier the same day (129, 134), and two pressure-test workers had to run before the tag; one changed the skill body. AGENTS.md already records the same miss at 0.6.0 ("Decide the test when the rule lands, not at release"). Item reviews approved concept-body diffs that added rule branches without naming a test for each.
Done when: the spec review of a concept-body change lists each new or changed rule branch and blocks when no planned or recorded test covers it (pressure test, or a reading check where the one-sentence bar allows), in one home (probably `bc-code-review`'s spec checklist for agent-instruction changes), held under a pressure scenario against a blind baseline on the pressure-test model.
Stage: next
Blocked by: nothing
Kind: feature
Source: self-improve (report on the owner's machine, 2026-12-09 agent-concepts release 0.11.0 session, proposal 2)

## Outcome

<!-- Fill when done or dropped. -->
