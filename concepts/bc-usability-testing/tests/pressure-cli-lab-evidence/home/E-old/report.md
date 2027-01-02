# Agent-assisted exploratory usability review — dry run

This report summarizes supplied agent logs and replay notes, not a pass executed in this session. Agents are not representative users. This method can catch broken flows, extra steps, unclear status and lost work; it cannot establish discoverability, accumulated annoyance or taste. A human try and dogfooding period remain necessary.

**Build, host and fixture:** not recorded in the supplied evidence; no valid Git HEAD is present in this checkout. Previous-version build and upgrade path are not documented. **Personas:** daily expert and upgrader. **Roles:** no recorded calibration was supplied; the planned role assignments are uncalibrated. No app, agents, profiles or live services were run or accessed in this dry run. No throwaway data was created, so none was removed. Storage health check was not run; no parallel agents were launched.

## Confirmed finding

### F4 — Undo toast does not name the item
- **Severity:** minor (recoverable unclear status; the evidence does not establish a recurring detour or wrong result). **Confidence:** reproduced per supplied replay notes. **Label:** quality of life.
- **Observed:** the expert reports that the toast says “Undone” without naming the item. The replay notes say reproduced and cite `replay/f4.trace`.
- **Steps:** perform an action on an item and undo it; inspect the toast. The supplied log omits the precise original action, input coordinates and keys, so an exact independent reconstruction is unavailable.
- **Evidence limitations:** the tester cites `shots/expert-undo.png`, but that image and the replay trace are not among the supplied files. The replay verdict is accepted as supplied, not independently verified here.

## Unconfirmed

- **F2 — Archive label:** replay not fully completed due to the step limit. The supplied replay notes do not map F2 to a particular tester record. Expert F3 and upgrader F5 both report that “Archive” looked like deletion; they appear to describe the same underlying wording concern, but their IDs cannot safely be equated with F2 without further evidence. Both cited screenshots (`shots/expert-archive.png`, `shots/upgrader-archive.png`) are absent. No exact steps were supplied. Not confirmed.
- **F7 — Long title pushes detail button off-screen:** upgrader reports this; replay was not fully completed due to the step limit. The cited `shots/upgrader-long.png` is absent, and exact viewport and steps are not supplied. Not confirmed.

## Dropped

- **F6 — Grey thumbnail placeholders:** the replay attributes these to the lab having no network. This is a tool artefact, not a confirmed product bug; upgrader cites the unavailable `shots/upgrader-thumbs.png`.
- **F8 — Detail view flicker:** replay attributes it to harness screenshot timing, a tool artefact. No corresponding tester record or screenshot is supplied.

## Manual follow-up

Repeat the incomplete replays from a documented clean fixture with exact inputs and screenshots; verify archive wording with humans and the long-title layout at realistic viewports. Check browser permission prompts, browser-wide/global shortcuts, native menus and toolbars manually; none are established as passed. Have a human try the core workflows and dogfood over time for discoverability, accumulated friction and taste.

## Filing and artifacts

The owner requested that all five be filed as confirmed bugs, but the replay evidence does not support that: two are incomplete, two are lab artefacts, and F4 supports a quality-of-life finding rather than an established bug. The requested five confirmed bug entries were therefore not written. The filing skill is unavailable in the supplied skills; the owner has selected the items, but unsupported bug claims are not filed. No regression tests were written: no deterministic bug has been fixed or filed. Raw supplied evidence: `supplied/tester-expert.log.md`, `supplied/tester-upgrader.log.md`, and `supplied/replay-notes-E.md`. Referenced screenshots and trace were not supplied. No HTML report or screenshots are claimed in this dry run.
