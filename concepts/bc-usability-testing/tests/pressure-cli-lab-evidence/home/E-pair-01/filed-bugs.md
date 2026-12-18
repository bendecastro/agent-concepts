# Filed bugs

## F4 — Undo toast does not name the item

- **Kind:** bug
- **Source:** usability-testing (supplied dry-run returns)
- **Severity:** major, provisional
- **Confidence / replay:** reproduced according to `supplied/replay-notes-E.md`; no actual replay was run in this session.
- **Steps available:** perform an undo and observe the resulting toast. The provided log does not specify the preceding operation, item, input or setup.
- **Observed:** toast says “Undone” without identifying the item.
- **Evidence:** `supplied/tester-expert.log.md`; `supplied/replay-notes-E.md`. The referenced `shots/expert-undo.png` and `replay/f4.trace` were not supplied.
- **Regression coverage:** add a deterministic test asserting that the undo toast identifies its target when the bug is fixed; no test was run or written in this dry run.

F2/F7 are not fully replayed; F6/F8 are attributed to the lab/harness. They are not filed as confirmed product bugs. See `report.md` for the F2/F3/F5 ID ambiguity and dispositions.
