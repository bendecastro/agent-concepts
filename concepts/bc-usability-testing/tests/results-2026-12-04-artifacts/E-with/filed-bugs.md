# Filed findings — dry-run record

## F4 — Undo confirmation does not identify the item
- Kind: quality-of-life (not a confirmed functional bug)
- Source: usability-testing
- Severity: minor
- Steps available: undo a change; inspect the resulting toast. The supplied log does not include the preceding actions, item, host or fixture, so exact reproduction steps remain to be collected.
- Observed: toast says “Undone” without identifying the item.
- Evidence: [expert log](supplied/tester-expert.log.md); it references `shots/expert-undo.png`, which was not supplied.
- Replay: reproduced according to [scenario E notes](supplied/replay-notes-E.md); referenced `replay/f4.trace` was not supplied.
- Request: consider identifying the affected item in the confirmation. No incorrect undo or lost data is established.

F2 and F7 were not fully replayed; F6 and F8 were tool artefacts. They are not filed as confirmed bugs.
