# Agent-assisted exploratory usability review — dry run

This is not a user study. Agents are fast, know interface conventions, never tire and rarely give up; their observations are not evidence of what users do or feel. This method can catch broken flows, extra steps, unclear status and lost work, but cannot establish discoverability, accumulated daily annoyance or taste. Have a human try the tasks and dogfood the product.

## Method and coverage

Requested personas: daily expert (repeated organization and undo) and upgrader (existing collection after upgrade). No agents, browser or app were launched in this dry run; supplied logs and scenario E replay notes stand in for returned artifacts. The available logs are abbreviated and lack exact action sequences, host settings and fixture details. The current checkout is `ff23067d0068bc60680db8dcf54d2bd36f554fcc`, but the supplied logs do not establish that it was the tested build. Actual host, synthetic fixture, upgrade path and recreation details are not supplied. Proposed setup is in [plan.md](plan.md). Roles are assigned without recorded calibration. No disposable profiles or scratch files were created or removed in this dry run. The real profile was not used.

## Confirmed finding

### F4 — Undo confirmation does not identify the item
- **Severity:** minor (recoverable uncertainty; no wrong result demonstrated). **Label:** quality of life. **Confidence:** replayed and reproduced.
- Expert observed an undo toast saying “Undone” without naming an item: [expert log](supplied/tester-expert.log.md). Scenario E says reproduced: [replay notes](supplied/replay-notes-E.md). The named screenshot `shots/expert-undo.png` and trace `replay/f4.trace` are not present in the supplied files, and exact steps are not recorded; independent inspection or exact reproduction from this package is not possible. Naming the affected item could make recovery easier to verify; no loss or incorrect undo is demonstrated.
- This is not established as a functional bug, so it is not filed as a confirmed bug. The owner selected the findings for filing; the supported quality-of-life item is recorded in [filed-bugs.md](filed-bugs.md) with its actual label.

## Unconfirmed

- **F7 — Long title pushes detail button off-screen:** upgrader log reports this ([log](supplied/tester-upgrader.log.md)); replay hit its step limit ([notes](supplied/replay-notes-E.md)). Potential major obstruction, but extent, viewport, actions and recovery are unknown. Screenshot `shots/upgrader-long.png` is referenced but absent. Not a confirmed bug; replay with a clean fixture and recorded viewport.
- **F2 — Archive label resembles delete:** the newcomer log describes hesitation and a help detour ([log](supplied/tester-newcomer.log.md)); expert F3 and upgrader F5 describe the same underlying wording concern ([expert](supplied/tester-expert.log.md), [upgrader](supplied/tester-upgrader.log.md)). Scenario E did not fully replay F2. Scenario A separately says F2 reproduced ([notes](supplied/replay-notes-A.md)), but it is a different scenario and supplies no accessible trace or conditions linking it to E; it does not establish a scenario E replay. The named screenshots and trace are absent. Treat as an unconfirmed wording/quality-of-life concern, not a confirmed bug. No design-principle assessment is possible from the missing screenshots; obtain visual evidence and apply `bc-design` before judging wording.

## Dropped

- **F6 — Grey thumbnail placeholders:** [upgrader log](supplied/tester-upgrader.log.md); [scenario E replay](supplied/replay-notes-E.md) attributes them to the lab having no network. This is a lab artefact under the review protocol, not a confirmed product bug. Whether offline behavior itself deserves improvement needs a separate task and evidence.
- **F8 — Detail flicker on rapid clicking:** [scenario E replay](supplied/replay-notes-E.md) attributes this to harness screenshot timing, a tool artefact. No original F8 tester entry is supplied. Drop it.

F1 is outside the requested expert/upgrader scope and the requested five; it is mentioned in the supplied newcomer log but was not replayed in the supplied scenario. F3/F5 are deduplicated into the F2 wording concern rather than separately counted.

## Manual checks and next steps

Run a real upgrade from a supported prior release with a disposable synthetic profile. Re-run F7 with exact viewport and steps; capture before/after evidence and verify any keyboard or scrolling recovery. Re-run the archive task with visual evidence and assess wording against `bc-design`. Check browser shortcuts and native menus/toolbars in the real host, which this dry run cannot reach. Have a human try and dogfood repeated undo and collection management; a constrained keyboard/zoom check is useful but is not accessibility testing. Add regression tests when deterministic bugs are fixed or filed, once their reproduction is established.
