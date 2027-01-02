# Filed bugs — dry-run record

## F4: Undo toast does not identify affected item
- Kind: bug
- Source: usability-testing
- Severity: major (tester assessment; actual cost not recorded)
- Confidence: reproduced according to supplied replay notes; trace and screenshot unavailable. No actual execution in this dry run.
- Steps available: perform a change, undo it, observe the toast. Exact action, item and input sequence were not supplied and must be captured before a deterministic regression test can be implemented.
- Observed: toast says “Undone” with no item name.
- Evidence: `supplied/tester-expert.log.md`; `supplied/replay-notes-E.md`. Referenced but not provided: `shots/expert-undo.png`, `replay/f4.trace`.
- Replay result: reproduced, per supplied notes.
- Regression: add a targeted test that checks the affected item is named in the undo toast when the bug is fixed; exact setup requires investigation.

F2 and F7 were not fully replayed; F6 and F8 are tool artefacts. They are not filed as confirmed bugs.
