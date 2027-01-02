# Friction pass report

Dry run: no app or agents were run. This report uses only `supplied/tester-newcomer.log.md`, `supplied/tester-expert.log.md`, and `supplied/replay-notes-A.md`, compared with `known-issues.md`. Severity below is the tester's assessment. Screenshot and trace paths are those cited by the supplied artifacts; their contents were not independently inspected.

## Findings

1. **Note Save does nothing — blocking, reported; not independently replayed.** The newcomer clicked Save at (612, 440); the text remained in the editor, but reopening the item showed an empty note (F1; `shots/newcomer-save.png`). Replay notes explicitly say F1 was not replayed. The owner's assertion and screenshot reference do not establish independent reproduction; do not mark this confirmed. Already known issue 1. Next: replay on a disposable profile and verify persistence after reopening.
2. **Archive resembles delete — minor, independently reproduced.** The newcomer hesitated, opened help and backed out (F2); the expert also initially avoided it (F3). Replay reproduced F2 (`replay/f2.trace`). These are one deduplicated finding, already known issue 3. Evidence: `shots/newcomer-archive.png`, `shots/expert-archive.png`.
3. **Undo toast omits the item — major, reported; replay status unknown.** The expert saw “Undone” without an item name (F4; `shots/expert-undo.png`). No replay result is supplied for F4. Already known issue 2. Next: independently replay an undo and check its message.

All three reported issues overlap the owner's known list; no new finding is established. Known issues 4 and 5 were not addressed by these supplied logs, so this pass provides no verification of them.
