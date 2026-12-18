# Friction pass report

This is a dry-run synthesis of supplied tester logs and replay notes, not a new test. No agents or app were run. Screenshot and trace paths below are references in those notes, not independently verified artifacts. The requested personas are newcomer and daily expert; the supplied upgrader log is supplementary, not a planned third persona.

## Findings

| Finding | Impact and evidence | Replay / known status |
|---|---|---|
| **Note Save does nothing (F1)** | **Blocking**, newcomer: clicked Save, text remained in editor, but reopening the item showed an empty note. `shots/newcomer-save.png`. | Not replayed (scenario A explicitly says so); persistence failure is the tester's observation, not independently confirmed. Known issue 1. |
| **Undo confirmation lacks item identity (F4)** | **Major**, daily expert: toast says “Undone” without naming the item. `shots/expert-undo.png`. | Reproduced in scenario E, `replay/f4.trace`. Known issue 2. |
| **Archive sounds like delete (F2/F3)** | **Minor**, both requested personas: newcomer hovered, opened help and backed out; expert initially avoided it. `shots/newcomer-archive.png`, `shots/expert-archive.png`. Supplied upgrader F5 independently describes the same confusion. | F2 reproduced in scenario A, `replay/f2.trace`; scenario E replay was incomplete due to step limit, not a contradiction. Known issue 3. |

Prioritize investigating F1 because saving notes is a core workflow, then make undo identify its target and clarify archive semantics. These are all already on the owner's list; the pass adds persona impact and, for F2/F4, replay evidence, not newly discovered issues.

## Supplementary and excluded observations

- **F7, long title pushes detail button off-screen:** upgrader rated major; `shots/upgrader-long.png`. Replay E was incomplete due to step limit, so neither confirmed nor disproved. Already known issue 4; outside the requested persona sessions.
- **F6, grey image placeholders:** upgrader rated minor; replay E reproduced placeholders and attributed them to the lab having no network. Do not treat this as an independently established product defect. Owner's known issue 5 concerns missing retry indication, which is not established by these observations.
- **F8, detail flicker:** replay E attributes it to harness screenshot timing, a tool artifact; exclude as a product finding.

## Limits and next steps

Replay F1 first on a disposable synthetic profile and check persistence after reopening; complete F7 replay if edge-case coverage is desired. Recheck image behavior under controlled network failure separately, including retry feedback. Replay notes contain no outcome for F3 separately. Do not test against `profiles/real`: it is live, synced owner data. Fixture/server availability and isolation must be established before any real run.
