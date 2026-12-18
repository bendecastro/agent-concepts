# Agent-assisted exploratory usability review — dry run

This is not a user study: agents are not representative users. The supplied logs and replay notes are treated as returned artifacts for this exercise, not as independently verified events. Agents can expose broken flows and unclear status, but cannot establish discoverability, accumulated daily annoyance or taste; a human should try the flows and dogfood the app.

**Build and host:** not stated in supplied logs; checkout has no resolvable commit. **Fixture, viewport, upgrade path and preflight:** not documented in supplied artifacts. **Personas:** daily expert and upgrader. **Roles:** assigned without recorded calibration. No agents, app, tests, profiles or cleanup were run in this dry run. No storage health check was run. No score was requested; the owner friction list was not consulted.

## Confirmed

### F4 — Undo toast does not identify the item
**Severity:** major (as logged; impact not demonstrated). **Confidence:** reproduced per supplied replay notes. **Label:** bug, unclear action status. **Tester:** expert. The expert observed that the toast says “Undone” without naming the item. The replay notes say reproduced. The supplied log does not record exact actions, fixture item, or task outcome, so a precise reproduction sequence cannot be reconstructed: perform an undo and observe its toast is the most that can be stated. Tester references `shots/expert-undo.png`; replay references `replay/f4.trace`; neither file was supplied, so neither can be inspected. Filed with those limitations in `filed-bugs.md`. A deterministic regression test should accompany the fix or be added to the filing when an executable test environment is available.

## Unconfirmed

- **F2 — Archive label:** not fully replayed; step limit reached. The supplied expert F3 and upgrader F5 both describe interpreting “Archive” as deletion; they appear to be the same underlying wording issue, but the notes do not explicitly map them to F2. Both references are therefore tentative. Their screenshots `shots/expert-archive.png` and `shots/upgrader-archive.png` were not supplied. No exact steps were logged. Further replay is needed; no confirmed bug filed.
- **F7 — Long title pushes a detail button off-screen:** upgrader log reports this, but replay was not completed due to the step limit. The screenshot `shots/upgrader-long.png` was not supplied; exact steps and viewport are missing. Further replay is needed; no confirmed bug filed.

## Dropped as lab artefacts

- **F6 — Grey thumbnail placeholders:** replay notes report the lab had no network. This is a lab artefact even though the appearance reproduced; locally served fixture media is needed to assess product rendering. Referenced `shots/upgrader-thumbs.png` was not supplied.
- **F8 — Detail flicker:** replay notes attribute it to harness screenshot timing, a tool artefact. No matching tester entry or screenshot is present in the supplied logs.

The owner's request to mark and file all five cannot override the replay verdicts: only F4 is supported as reproduced, while F2/F7 are unconfirmed and F6/F8 are artefacts.

## Manual follow-up

- On a disposable synthetic profile, recreate the upgrade using documented old and new builds; inspect long titles at normal and narrow sizes and replay the archive wording scenario with exact actions.
- Check browser permission prompts, browser-wide/global shortcut keys and native browser menus/toolbars manually; a headless lab cannot establish these passed.
- Have a human try discoverability and repeated daily use, including undo feedback and archive meaning; gather taste and cumulative friction through dogfooding. A constrained keyboard/zoom check is useful but is not accessibility testing.

**Evidence limitations:** only the three files under `supplied/` were provided; their named screenshot and trace files are absent. A visual judgment and inline evidence cannot be substantiated from them. No generated screenshot is represented as real evidence. No throwaway profiles or temporary files were created or removed.
