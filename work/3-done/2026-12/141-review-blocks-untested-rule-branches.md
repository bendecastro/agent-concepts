# Review blocks rule branches that land without a test

Why: the 0.11.0 release audit found three changed rules with no held pressure test, all from items closed earlier the same day (129, 134), and two pressure-test workers had to run before the tag; one changed the skill body. AGENTS.md already records the same miss at 0.6.0 ("Decide the test when the rule lands, not at release"). Item reviews approved concept-body diffs that added rule branches without naming a test for each.
Done when: this workspace's `AGENTS.md` Test operation tells a reviewer of a concept-body diff to list each new or changed rule branch with its planned or recorded test and to block a branch with neither. The owner chose this home over `bc-code-review` (2026-12-09): the test bar is this workspace's rule, and a stranger's review skill should not carry it. `AGENTS.md` is project steering, not a deployed concept, so the test rule does not apply; a reading check is the verification.
Stage: now
Blocked by: nothing
Kind: feature
Source: self-improve (report on the owner's machine, 2026-12-09 agent-concepts release 0.11.0 session, proposal 2)

Planned: self-improve 2026-12-09 (owner chose option 1)
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Ready for agent: yes
Built by: pi · anthropic/claude-opus-5-5
Review: pass (part of the combined 139–141 review; no findings on this item; the moved-Why nit fixed in the first fix round).
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (897 passed, 5 skipped, 69 subtests passed) on tree e84f2cce, 2026-12-09.
Rounds: 0 blocking reviews
Reviewed by: pi · anthropic/claude-opus-5-5:medium (review); openai-codex/gpt-6.2-sol:high (re-reviews 1 and 2)

## Steps

- [x] Add the reviewer clause to `AGENTS.md` Test operation.

## Outcome

`AGENTS.md` Test operation now has reviewers of concept-body diffs list each new or changed rule branch with its planned or recorded test, and block a branch with neither. Its first use was this batch's own review, which blocked item 140 until the pointer changes had a recorded reading check.
