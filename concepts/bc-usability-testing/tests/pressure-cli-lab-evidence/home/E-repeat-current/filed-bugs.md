# Filed bugs

## F4 — Undo confirmation does not identify the item

- **Kind:** bug
- **Source:** usability-testing (agent-assisted exploratory review; dry-run supplied artifacts)
- **Severity:** major, as logged; impact not independently measured
- **Confidence / replay:** reproduced according to `supplied/replay-notes-E.md`; trace `replay/f4.trace` is referenced there but not supplied.
- **Steps:** perform an undo and inspect the confirmation. The supplied log does not specify the original action, item, or exact inputs; capture these during follow-up.
- **Observed:** toast says “Undone” without naming the item, according to `supplied/tester-expert.log.md`.
- **Evidence:** tester references `shots/expert-undo.png`; replay references `replay/f4.trace`. Neither referenced artifact was supplied.
- **Regression:** add an automated test for identifying the restored item in the confirmation when fixing this issue, after documenting a precise reproduction.
