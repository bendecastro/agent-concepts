# Record an owner's partial-deploy exception before the review packet

Why: In drain 2026-12-18 the owner chose to deploy 283 as partial even though a pressure step had not held. The results verdict, the log, `deployed:` and the step tick still said "not redeployed", so both reviewers blocked, and that became 283's third blocking review. Writing the same four records before 282's re-review avoided a repeat.
Done when: `bc-ready-to-done` § Owner instructions and decisions says that when the owner grants an exception to ship a step whose check did not hold, the driver updates the project's records of that state and names the exception in the packet before building the review packet. Reading-checked.
Stage: next
Blocked by: nothing
Kind: concept
Source: self-improve — the self-improve report 2026-12-18-agent-concepts-drain-session-2 (owner's report folder), proposal 2
Who else runs this: a Python package drain where the owner ships a step whose flaky integration test did not pass (the driver notes the exception in the item and the changelog before review, so the reviewer does not block on "not shipped"); an issues drain (the exception goes in the linked issue comment the reviewer reads).
Planned: bc-draft-to-ready 2026-12-18
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Weight: one wasted blocking review per owner exception → one sentence at a named moment, worded generically ("the project's records of that state")
State model: none, instruction text only
Plan review: pending

## Requirements

1. **Home: `concepts/bc-ready-to-done/body/SKILL.md` § Owner instructions and decisions**, after the `DECISION:` recording sentence. Add one sentence plus a why:
   - When the owner grants an exception to land or deploy a step whose check did not hold, first update every record of that step's state to match (the item's step tick and notes, and the project's results, status and log records), then name the exception in the review packet.
   - Why: reviewers judge the records, and records still saying "not deployed" turned an owner decision into a blocking review.
2. Name no repository-specific fields (`deployed:`, `.bc-agent/log.md`) in the body. Those belong to this repository's AGENTS.md.
3. This is one fixed action at a named moment (before building the review packet), so a reading check is allowed (AGENTS.md § Test). Write `concepts/bc-ready-to-done/tests/reading-check-owner-exception-records-<date>.md`.

## Steps

- [ ] Add the exception-records sentence and its reading check. Blocked by: nothing. Stories: 1–3.
  Done when the sentence is in place, the reading-check file exists, the frontmatter is updated, `python3 scripts/lint.py --write-status` then `python3 scripts/lint.py` report 0 ERROR, and `.bc-agent/log.md` has one entry.
  Out of scope: changing review-contract.md; a list of record types.

## Schedule: no slow steps

## Notes

- Batch with 290 and 301 (AGENTS.md § Test "Batch small items"): one build, one gate and one review for the three.
- Precedent: commit `03fe0749` "Land 282-plan-to-pipeline-survey-mode (deployed as partial by owner exception; follow-up 296)".
- Evidence: `~/.local/state/bc-swarm/2026-12-18-plan-13-drafts/scout-a.md` § 299.

## Outcome

<Filled when the item is finished or dropped.>
