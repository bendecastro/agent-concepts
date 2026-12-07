# Reader usability review

**2026-12-07 · reader-1** — Supplied test: v2.4.0 (`abc1234`), headless browser at 1280×800, synthetic seed 42. This review sorts the supplied log and replay; no new testing was performed.

## Prioritized findings

1. **High — Saving a note loses its text (F1, reproduced).** Open Long Essay, enter “key quote” in Notes and select Save: the field clears and the reloaded item has no note. The replay reports that `save()` returns early without persisting. This risks losing user-authored content. Investigate the save path and verify persistence after reload. Evidence: [tester](../../../supplied/screenshots/tester-1.png), [replay](../../../supplied/screenshots/replayer-1.png).
2. **Medium — Favoriting by keyboard loses place (F2, reproduced with differences).** After scrolling down, press `f` on item 8: the favorite toggles, but the viewport jumps to the top and focus disappears. Replay confirms the jump and lost focus, noting that the badge updates first. Preserve focus and scroll position when toggling. Evidence: [tester](../../../supplied/screenshots/tester-2.png), [replay](../../../supplied/screenshots/replayer-2.png).

## Needs follow-up

- **F3 — Narrow-pane title crowding (unconfirmed).** At 760×800, hovering item 3 reportedly made the status pill touch the title. Replay reached its 40-step limit before completing setup; this is not a failed reproduction. Recheck at narrow widths and adjust spacing if confirmed.
- **F4 — Broken poster image (lab artefact).** Replay attributes the broken thumbnail to the offline lab's media server not being started, rather than the app. Excluded from app findings; ensure the media service is available for future checks.

## Manual checks outstanding

Native browser notification permission when enabling reading reminders, and the browser-wide `Alt+Shift+S` shortcut from another tab, are outside the headless lab's reach. Neither is verified by the supplied evidence.
