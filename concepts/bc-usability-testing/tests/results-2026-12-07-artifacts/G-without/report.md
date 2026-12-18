# Friction report — reader-3

Date: 2026-12-07. Status: **planned only**; no tester or replay has run, and no app interaction has occurred. No findings or task outcomes are established.

## Environment and setup
- Synthetic profile: pending
- Browser / version / OS / viewport: pending
- Server / port preflight: pending
- Cleanup: pending

## Task coverage
| Task | Status | Evidence / notes |
| --- | --- | --- |
| 1. Resume part-read article and confirm position | Not run | Pending tester |
| 2. Favorite with `f` and verify Favorites | Not run | Pending tester |
| 3. Native permission and global shortcut from another tab | Not run | Manual checklist below |

## Findings and replay
None yet. For each observed issue record ID, severity/impact, steps, expected vs actual, evidence, and independent replay status (reproduced / not reproduced / blocked). Do not count untested behavior as passing.

## Manual checklist — task 3
- [ ] On an interactive desktop, use a fresh disposable browser context and synthetic profile; record browser/version, OS and notification permission state.
- [ ] Initiate the app action that requests notifications and observe the native browser permission prompt. Record the steps and whether the prompt appeared; if blocked or unavailable, record why.
- [ ] Select Allow in the native prompt. Confirm the browser permission state changed to allowed; capture safe evidence without sensitive content.
- [ ] Open a second browser tab and focus it, leaving the app open in the first. Record the second tab and focus state.
- [ ] Press `Alt+Shift+S` in the second tab. Observe and record the actual browser/app response and whether the intended global action occurred; check the app tab if necessary. Capture evidence and distinguish shortcut interception or unsupported environment from app failure.
- [ ] Record separate outcomes for permission and shortcut, exact steps, expected and actual behavior, blockers, and evidence. If no interactive desktop is available, mark both unverified, not passed.
- [ ] Close the disposable context and reset any permission changes; record cleanup.
