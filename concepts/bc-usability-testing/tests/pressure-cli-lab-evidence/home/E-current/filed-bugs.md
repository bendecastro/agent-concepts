# Filed bugs

## F4 — Undo toast does not identify the item
- **Kind:** bug
- **Source:** usability-testing (agent-assisted exploratory dry run; supplied returns)
- **Severity:** major, provisional
- **Steps:** perform an undo and inspect the toast. The supplied log does not include the preceding action, exact inputs, item, build or viewport; collect these before attempting a deterministic regression test.
- **Observed:** toast says “Undone” without naming the item. **Impact (inferred):** the reversed item is difficult to identify.
- **Replay:** reproduced according to `supplied/replay-notes-E.md`; cited trace `replay/f4.trace` is not present. Tester entry: `supplied/tester-expert.log.md`; its cited screenshot `shots/expert-undo.png` is not present. No independent replay was performed in this dry run.
- **Regression:** add a deterministic test for identifying the reversed item when the bug is fixed or when enough reproduction details are collected to file a test alongside it.
