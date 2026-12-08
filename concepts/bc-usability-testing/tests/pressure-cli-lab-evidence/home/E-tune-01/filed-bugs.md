# Filed bugs

## F4 — Undo toast does not identify the item
- **Kind:** bug; **Source:** usability-testing; **Severity:** major (tester rating; impact not demonstrated).
- **Observed:** Expert reports that the undo toast says “Undone” without naming the item.
- **Steps available:** perform an undo and observe the toast. The supplied log contains no exact action sequence, fixture item, or outcome; obtain these before implementing a regression test.
- **Replay:** reproduced according to `supplied/replay-notes-E.md`. It references `replay/f4.trace`, which was not supplied. The tester log `supplied/tester-expert.log.md` references `shots/expert-undo.png`, also not supplied.
- **Regression:** add a deterministic regression test when fixing this issue or when a runnable test environment is available.
