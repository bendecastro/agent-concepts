# Agent-assisted exploratory usability review — dry run

This is not a user study. Agents are not representative users; they are fast, know interface conventions, do not tire and rarely give up. This method can catch broken flows, detours, unclear status and data loss, but cannot establish discoverability, accumulated daily annoyance or taste. Have a human try the flows and dogfood over time. Roles in the hypothetical plan were assigned without recorded calibration.

**Scope and provenance:** expert and upgrader; supplied tester logs and replay notes treated as returned results for this exercise. No agent, app, preflight or replay was actually run. Build revision, browser/host, viewport, fixture specifics and upgrade path are not identified in the supplied returns. No screenshots or traces are supplied at the referenced paths; they cannot be independently inspected. No disposable data was created or removed. Storage check not run. No scoring was requested.

## Confirmed in supplied replay

### F4 — Undo message does not identify the item
- **Severity:** major (as assessed in the tester log; exact task cost is not recorded). **Confidence:** reproduced per supplied replay, but underlying evidence unavailable. **Label:** bug. **Tester:** expert.
- **Observed:** toast says “Undone” without naming an item. Exact prior actions and item are absent; the only supported rough sequence is perform a change, undo it, observe toast. Do not treat this as an exact reproducible script.
- **Replay verdict:** reproduced, `supplied/replay-notes-E.md` references `replay/f4.trace` (not supplied). Tester log references `shots/expert-undo.png` (not supplied). Regression test should verify the toast identifies the affected item when this is fixed or filed; a concrete test cannot be derived from the supplied data alone.

## Unconfirmed

- **F2 — Archive label:** not fully replayed; step limit reached. The supplied logs do not define F2 explicitly. Expert F3 and upgrader F5 both describe the Archive label as potentially meaning deletion; these may relate to F2 but the ID mapping is not established. Neither records exact actions or task cost. Do not count as confirmed.
- **F7 — Long title pushes detail button off-screen:** upgrader observed this; not fully replayed due to step limit. Tester references `shots/upgrader-long.png`, absent from supplied files. Severity provisionally major; steps and viewport unavailable.

## Dropped

- **F6 — Grey thumbnail placeholders:** replay notes say reproduced but caused by lack of network in the lab. Tool artefact, not a confirmed product bug. Tester reference `shots/upgrader-thumbs.png` is absent.
- **F8 — Detail view flicker:** replay identifies harness screenshot timing as the cause. Tool artefact; no corresponding discovery log was supplied.

## Manual follow-up

Check browser permission prompts, browser-wide/global shortcuts, native menus and toolbars in a real host; these are not passed by the headless lab. A human should exercise repeated cleanup and undo, evaluate Archive wording, inspect long titles at relevant window sizes, and verify images with working network/local media. An actual older-build upgrade with real-shaped synthetic data remains to be run. These checks are not accessibility testing.

## Filing and limitations

The owner requested all five as confirmed bugs, but the replay evidence supports only F4. `filed-bugs.md` records only F4, explicitly qualified as a dry-run, replay-reported finding; the other four must not be filed as confirmed. No regression test was run or written in this dry run. Raw supplied logs remain in `supplied/`. An HTML report with inline evidence cannot honestly be produced from absent screenshots; no HTML report is claimed.
