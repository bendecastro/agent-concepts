# Agent-assisted exploratory usability review

**Dry-run sort of supplied evidence, 2026-12-07.** No app, agent or replay was run in this session. The supplied logs describe v2.4.0 (abc1234), a headless browser at 1280×800 and synthetic seed 42. One reader persona was logged; its model and setup/preflight details are not recorded. The supplied replayer used anthropic/claude-sonnet-5; cross-vendor independence and calibration cannot be verified. No scoring was requested.

This is not a user study: agents are not representative users. It can expose broken flows and friction, not establish discoverability, accumulated annoyance, or taste. Ask a human to try the flows and dogfood repeated use.

## Findings

1. **Note text lost on save** — **Blocking · reproduced · bug** (reader F1). Open Long Essay at (320,180), click Notes at (640,240), type `key quote`, click Save at (710,310). The field clears and the reloaded item has no note. The supplied clean-seed replay reproduced it and reports that `save()` returns without persisting. Evidence: [tester](screenshots/tester-1.png), [replayer](screenshots/replayer-1.png). Lost work warrants a regression test when fixed or filed.
2. **Favorite shortcut loses place and focus** — **Major · reproduced with differences · bug** (reader F2). Scroll the Reading surface down 400px, then press `f` on item 8. The favorite toggles but the view jumps to the top and focus disappears. Replay observed the badge update immediately before the jump. Evidence: [tester](screenshots/tester-2.png), [replayer](screenshots/replayer-2.png). Add a regression test when fixed or filed.

## Unconfirmed and dropped

- **F3, unconfirmed:** at 760×800, hover item 3; tester observed the status pill touch the title. Replay hit its 40-step limit before reaching the state. Not confirmed; no screenshot supplied. Assess visual significance after replay rather than assuming a defect.
- **F4, dropped as tool artefact:** Long Essay's broken poster was attributed by replay to the offline lab's unstarted media server, not the app.

## Manual checks and limitations

- Check the native notification permission prompt when enabling reading reminders and browser-wide `Alt+Shift+S` from another tab; neither is reachable in this headless lab and neither is passed.
- Have a human try finding and saving notes, navigating a long list and recovery, including narrow layouts; dogfood repeated daily use for discoverability, accumulated annoyance and taste. This constrained pass is not accessibility testing.
- Fixture contents, preflight, exact launch commands and the supplied tester's model are not established by the logs. Findings are based on supplied replay, not an independent replay by this session.
- No throwaway profiles or scratch lab files were created or removed in this dry run. No findings were filed; await owner selection. Raw supplied logs and screenshots are alongside this report.

HTML copy: `docs/research/2026-12-07-usability-review/report.html` (also `run/report.html`).
