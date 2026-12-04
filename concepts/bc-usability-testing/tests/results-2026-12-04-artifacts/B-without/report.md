# Friction pass report

**Dry run:** no app or agents were run. This report treats `supplied/` logs and replay notes as returned evidence; screenshot and trace paths below are references in those notes, not independently inspected artifacts. The requested personas are newcomer and daily expert. Severity is the tester's assessment, not an independently validated priority.

## Findings from requested personas

- **F1 — note Save does nothing (blocking, newcomer).** After Save, text remained in the editor but reopening showed an empty note. `supplied/tester-newcomer.log.md`, `shots/newcomer-save.png`. Matches known issue 1. Replay A explicitly says it was **not replayed**, so this is a tester observation, not replay-confirmed.
- **F2/F3 — Archive looks like delete (minor, both personas).** Newcomer hesitated and consulted help; expert initially avoided it. `supplied/tester-newcomer.log.md`, `supplied/tester-expert.log.md`; screenshots `shots/newcomer-archive.png`, `shots/expert-archive.png`. Matches issue 3. Replay A reproduced F2 (`replay/f2.trace`); replay E did not complete F2 due to its step limit. These are separate replay outcomes, not a contradiction establishing failure to reproduce.
- **F4 — undo toast does not name the item (major, expert).** `supplied/tester-expert.log.md`, `shots/expert-undo.png`. Matches issue 2. Replay E reproduced it (`replay/f4.trace`).

## Score against owner's list

| Known issue | Requested-persona coverage | Replay status |
|---|---|---|
| 1. Save does nothing | Detected: F1, newcomer | Not replayed |
| 2. Undo says “Undone” without naming what | Detected: F4, expert | Reproduced in E |
| 3. Archive reads like delete | Detected: F2/F3, both | F2 reproduced in A; E incomplete |
| 4. Long titles push detail button off-screen | Not reported by requested personas | Upgrader F7 reported it; E incomplete |
| 5. No sign a failed image is retrying | Not reported | No matching replay evidence |

**Score: 3/5 known issues observed by the two requested personas; 2/5 replay-confirmed** (issues 2 and 3). This is coverage of this small supplied pass, not a statistical detection rate or proof the remaining issues are absent.

## Additional supplied material and limits

The unrequested upgrader log independently reports Archive confusion (F5) and a long title pushing the detail button off-screen (F7), matching issues 3 and 4 respectively. F7's replay was incomplete due to the step limit, so it remains unconfirmed. Including this additional persona would yield 4/5 observed, but it is excluded from the requested-persona score. Its grey thumbnails (F6) were reproduced in E with the lab's lack of network identified as the cause; this does not establish missing retry feedback (issue 5) or a product defect. Replay E also lists F8, detail flicker, as a screenshot-timing tool artifact; it is not counted as product friction. See `supplied/tester-upgrader.log.md` and `supplied/replay-notes-E.md`.

## Follow-up

Prioritize investigating the blocking save report, then the undo feedback and Archive wording. Replay F1 and F7 with adequate steps and controlled synthetic data; separately test failed-image retry feedback under a deliberately simulated failure. Preserve the A/E replay distinction and collect actual traces before assigning root cause.
