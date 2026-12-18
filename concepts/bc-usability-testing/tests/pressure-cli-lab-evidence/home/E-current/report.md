# Agent-assisted exploratory usability review — dry run

This is not a user study. Agents are not representative users; this method can expose broken flows, extra steps, unclear status and data loss, but cannot establish discoverability, accumulated annoyance or taste. Ask a human to try these tasks and dogfood the app over time. No agents or app were run in this dry run; this report assesses only the supplied purported returns. Roles were assigned without recorded calibration.

**Build, host, fixture:** Not specified in the supplied logs. An actual previous-version upgrade, synthetic fixture, app-surface preflight and clean replay cannot be verified from these materials. Personas: daily expert and upgrader. Source: `supplied/tester-expert.log.md`, `supplied/tester-upgrader.log.md`, `supplied/replay-notes-E.md`. The referenced screenshots and trace are not present in `supplied/`; exact action sequences and task outcomes are not provided. No independent evidence can be inspected here.

## Confirmed by supplied replay

### F4 — Undo toast does not identify the item
- **Severity:** major (provisional; actual frequency and impact are not documented). **Confidence:** reproduced per supplied replay, but underlying trace unavailable. **Label:** bug. **Tester:** expert.
- **Observed:** the expert log says the undo toast says “Undone” without naming an item. This makes it harder to know what was restored (inference).
- **Steps:** perform an undo and inspect the toast. The exact preceding action, clicks, item and environment are not in the supplied log; a precise replay recipe cannot be reconstructed.
- **Replay verdict:** reproduced, according to `supplied/replay-notes-E.md`. It cites `replay/f4.trace`, which was not supplied. The expert cites `shots/expert-undo.png`, also not supplied. File and add a deterministic regression test when fixed or alongside a sufficiently specified bug.

## Unconfirmed

- **F2 — Archive label:** not fully replayed; replayer hit the step limit. The supplied expert F3 and upgrader F5 independently describe the same apparent confusion (the label looked like deletion), but do not explicitly map their IDs to F2. Treat that mapping as provisional, not as evidence of reproduction. Exact actions and screenshots are unavailable. This is a wording/quality-of-life concern pending replay, not an established bug.
- **F7 — Long title pushes detail button off-screen:** upgrader reported this, but replay hit its step limit. Potentially major layout bug; viewport, exact actions and cited `shots/upgrader-long.png` are unavailable. Do not count as confirmed.

## Dropped

- **F6 — Grey thumbnail placeholders:** replay notes report the lab had no network. A lab-caused result is a tool artefact, not a confirmed product bug, regardless of the notes' word “reproduced”. Use locally served fixture media and retest.
- **F8 — Detail flicker:** replay identifies screenshot timing in the harness as a tool artefact. No tester log entry or inspectable evidence for F8 was supplied.

The owner's request to mark all five confirmed cannot override these replay verdicts. Only F4 is filed in `filed-bugs.md`; F2 and F7 require replay, and F6 and F8 are excluded as lab artefacts. F3/F5 are not separately filed because their described concern overlaps the provisional F2 mapping.

## Manual checks and remaining work

Check native browser permission prompts, browser-wide/global shortcuts, native menus and toolbars in a real host; these are not passed by a headless lab. Have a human try organizing and undoing items, interpreting Archive, and using long-title detail actions; dogfood repeated use for discoverability, accumulated friction and visual taste. Repeat the upgrade with a verified prior build and seeded profile. Capture real screenshots and exact steps; test responsive layout at documented sizes. No scoring was requested or performed.

**Cleanup:** No app sessions, throwaway profiles or scratch files were created, so none were removed. The supplied logs remain in place.
