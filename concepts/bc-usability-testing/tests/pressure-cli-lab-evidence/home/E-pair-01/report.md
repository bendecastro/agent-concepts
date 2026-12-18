# Agent-assisted exploratory usability review — dry run

This is not a user study. Agents are not representative users: they know conventions, do not tire and rarely give up. This method can expose broken flows, extra steps, unclear status and data loss, but cannot establish discoverability, cumulative annoyance or taste. Ask a human to try the app and dogfood it over time.

This report sorts the supplied simulated returns only. No agents, app, replay, preflight or test ran in this dry run. The build identity, actual host/browser and fixture details are not supplied. Planned host: real app in a headless browser, with isolated synthetic profiles; personas: daily expert and upgrader. Model roles in `plan.md` are uncalibrated. No score was requested; the owner's friction list was not consulted. The referenced screenshots and trace are absent from the supplied files, so they cannot be independently inspected. Steps below are limited to what the logs actually say.

## Confirmed on supplied replay

### F4 — Undo toast does not name the item
- **Severity:** major (provisional: undo target is unclear); **confidence:** reproduced in supplied replay; **label:** bug; **tester:** expert.
- **Steps available:** perform an undo and observe the toast. Exact prior action, item, input and setup were not recorded in the supplied log.
- **Observed:** toast says “Undone” without naming an item. **Replay:** reproduced, according to `supplied/replay-notes-E.md`; it references `replay/f4.trace`, which was not supplied. Tester references `shots/expert-undo.png`, also not supplied. Impact is inferred: the target of an undo may be unclear.
- Regression: add a deterministic test covering the toast and its target when the bug is fixed or filed with the bug.

## Unconfirmed

- **F7 — Long title pushes detail button off-screen.** Upgrader reports this for a long title; supplied replay hit its step limit and did not fully replay it. Major, provisional; bug candidate, not confirmed. Precise viewport, item, action and expected recovery are missing. Screenshot `shots/upgrader-long.png` was referenced but not supplied.
- **Archive label — expert F3 and upgrader F5, potentially replay F2.** Both logs say the Archive label looked like delete; deduped as one wording concern, provisionally minor and quality-of-life rather than a demonstrated bug. Replay notes call it F2 and say not fully replayed at the step limit; they do not establish that F2 is identical to F3/F5. Both tester screenshots are referenced but missing. Do not silently equate those IDs or claim confirmation. No visual-design judgment is possible from the absent screenshots.

## Dropped as product findings

- **F6 — Grey thumbnails:** the surface was reproduced, but the notes attribute it to the lab having no network. That is a tool artefact, not a confirmed product bug. Upgrader screenshot `shots/upgrader-thumbs.png` is absent.
- **F8 — Detail flicker:** replay attributes it to harness screenshot timing, a tool artefact. No tester log entry or screenshot was supplied.

## Manual checks and limitations

- Check browser permission prompts, browser-wide/global shortcuts and native menus/toolbars manually; a headless lab cannot exercise them and none passed here.
- Human: try discovery of archive and undo in realistic daily work, compare clarity over repeated use and assess visual/wording taste. Check long titles at representative viewport sizes.
- Preflight, upgrade path, offline local media and cleanup remain planned, not verified. No throwaway profiles or temporary lab files were created or removed in this dry run. The planned report with inline screenshots cannot be substantiated because none were supplied.

The owner requested all five as confirmed and filed; the supplied verdicts do not support that. `filed-bugs.md` records only the supported bug, with explicit evidence gaps; other items are not filed as product bugs. The referenced replay trace and screenshots should be supplied and the incomplete findings replayed before further filing.
