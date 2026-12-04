# Friction pass report

## Scope and evidence
Dry run: no app, agents, or replay were run in this session. This report treats `supplied/tester-newcomer.log.md`, `supplied/tester-expert.log.md`, and `supplied/replay-notes-A.md` and `supplied/replay-notes-E.md` as returned evidence. The referenced screenshots and traces are paths in those notes, not independently inspected here. The upgrader log is outside the requested two-persona scope. Severity below is the tester's assessment, not an independently verified priority.

## Findings

| Finding | Tester evidence | Replay status | Known issue |
|---|---|---|---|
| **F1 — Note Save appears ineffective** | Newcomer, blocking: clicked Save; text remained in the editor, but the reopened item had an empty note. Screenshot `shots/newcomer-save.png`. | **Not replayed**, explicitly per scenario A; scenario E does not address it. Do not claim confirmation. | Matches #1. |
| **F2/F3 — Archive sounds like delete** | Newcomer, minor: hovered, opened help, and backed out; expert, minor: initially avoided it. Screenshots `shots/newcomer-archive.png`, `shots/expert-archive.png`. These are one shared friction theme. | F2 **reproduced** in scenario A (`replay/f2.trace`); scenario E's F2 attempt was **incomplete** due to a step limit. The incomplete attempt does not negate the reproduction. | Matches #3. |
| **F4 — Undo toast lacks item context** | Daily expert, major: toast says “Undone” without naming the item. Screenshot `shots/expert-undo.png`. | **Reproduced** in scenario E (`replay/f4.trace`). | Matches #2. |

## Other replay-note observations
These appear only in scenario E's replay notes, not in the two requested tester logs; their original discovery and context are not supplied.

- **F6 — Grey thumbnail placeholders:** reproduced in the stated network-less lab; notes attribute the cause to no network. Do not classify as a confirmed application defect from this evidence alone. Known issue #5 concerns lack of retry indication, which is not established by this observation.
- **F7 — Long title pushes a button off-screen:** replay incomplete due to the step limit; not a confirmed reproduction. Described behavior matches known issue #4.
- **F8 — Detail view flicker:** replay notes identify a screenshot-timing harness artefact; do not report as an app defect.

## Follow-up
Prioritize a controlled replay of F1 with a fresh synthetic profile, checking persistence after reopening and recording the result; its blocking tester report and existing known issue warrant attention despite no replay. Review archive wording/help and undo feedback against the reproduced evidence. Retry F7 without the step-limit constraint, and separately test image failure/retry feedback under controlled network conditions. All three primary themes are already on the owner's list; this pass adds persona impact and replay status rather than claiming new defects.
