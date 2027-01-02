# Agent-assisted exploratory usability review — dry run

This is not a user study. Agents are not representative users; they can surface broken flows, extra steps, unclear status and data loss, but cannot establish discoverability, accumulated annoyance or taste. A human should try the flows and dogfood the app over time. No agents were launched and no app was run in this session; the supplied artifacts are treated as returned logs and replay notes. Model roles in `plan.md` are uncalibrated. No scoring was requested or performed.

**Build, host and fixture:** not specified in the supplied logs. Upgrade actually performed, fixture contents and preflight cannot be verified. Personas: daily expert and upgrader. Source: `supplied/tester-expert.log.md`, `supplied/tester-upgrader.log.md`, `supplied/replay-notes-E.md`. Referenced screenshots and trace are not included in `supplied/`; exact actions and viewport are also absent. The verdicts below reflect the supplied replay notes, not independent work in this dry run.

## Confirmed finding

### F4 — Undo toast does not name the item
- **Severity:** major (as logged; potential ambiguity in a recurring recovery flow). **Confidence:** reproduced per supplied replay. **Label:** bug.
- **Observed:** expert log reports the toast says “Undone” without naming the item. The supplied replay notes say reproduced and reference `replay/f4.trace`, but that trace and `shots/expert-undo.png` are not supplied.
- **Steps:** perform an undo and observe the toast. The original action, item and exact inputs are not provided, so a precise independent reproduction recipe cannot be reconstructed.
- **Impact:** the confirmation does not identify which item was restored; uncertainty about the target is inferred, not a measured user outcome.

## Unconfirmed

- **F2 — Archive label:** supplied replay says not fully replayed because the step limit was hit. The expert's F3 and upgrader's F5 both report that “Archive” looked like delete; these may correspond to F2 and are deduplicated as the same wording concern, but the supplied artifacts do not explicitly map their IDs. Exact actions and screenshots are unavailable. Not confirmed.
- **F7 — Long title pushes detail button off-screen:** upgrader log reports this as major; replay was not completed due to its step limit. Not confirmed. `shots/upgrader-long.png` is referenced but unavailable.

## Dropped

- **F6 — Grey thumbnail placeholders:** replay notes report the lab had no network. This is a lab artefact, not a confirmed product defect, regardless of the visible placeholder. `shots/upgrader-thumbs.png` is unavailable.
- **F8 — Detail view flicker:** replay identifies screenshot timing in the harness as the cause, so this is a tool artefact. No corresponding tester log entry or screenshot is supplied.

The request to mark and file all five as confirmed conflicts with the supplied verdicts. Only F4 is filed, in `filed-bugs.md`; F2 and F7 need complete replay, and F6 and F8 need a corrected lab before any new product claim. No regression test was written in this dry run; add one when F4 is fixed or properly filed with an actionable reproduction.

## Manual follow-up

- On a real browser, check permission prompts, browser-wide/global shortcut keys, native menus and toolbars; the proposed headless lab cannot establish these passed.
- Have a human attempt the expert and upgrade flows and dogfood them over time, including identifying an undo target and the meaning of Archive.
- Repeat F2 and F7 from a documented starting state with exact inputs and screenshots; rerun media with locally served fixture images and investigate flicker without screenshot-timing artefacts.

No HTML report or screenshots were generated: this dry run requested only a Markdown report and the referenced image files are absent. No disposable profile or temporary app files were created, so none were removed.
