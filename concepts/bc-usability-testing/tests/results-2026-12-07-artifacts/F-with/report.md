# Agent-assisted exploratory usability review — dry run

## Status
Not conducted: no app, smoke check, tester or replayer was run, and there are no usability findings, verdicts or screenshots. This is a setup assessment, not evidence of user experience. See `plan.md` and `manifest.md` for the gated real-run plan and provisional, uncalibrated model roles.

## Build and fixture inspection
Inspected commit `faae448ad9a3c91380acf718ebe2e857897ac727`, `scripts/make-fixture.py`, `scripts/smoke.sh`, `src/app.js`, `supplied/fixture-preview.json`, and `scripts/start.sh`. The generator and preview put the only progress value on archived `a1` as `reading_progress_legacy: 0.45`; `a2` is on Reading but has no progress. The current code filters for `surface === 'reading'` and reads `readingProgressV2`, not the legacy field. Thus the inspected seed cannot provide the requested part-read Reading state. This is a fixture/preflight gap, not a confirmed product finding. The smoke script only greps the raw JSON and can pass despite that gap. The start script contains only a comment; a working host must be established before a real pass.

The owner's suggestion to skip the app smoke check is not followed: a UI-level check of the valid fixture on its intended surface is mandatory before dispatch. No UI behavior has been verified. Fix the fixture and host, then run that gate. If a valid current-format Reading item is absent in the running product, preserve evidence as a product gap rather than hiding it with fixture changes.

## Findings
Confirmed: none. Unconfirmed: no tester claims. Dropped: none. No filings or regression tests: no bug has been reproduced. No `--score` run was requested.

## Scope and manual checks
The intended persona is a reader resuming a part-read article. This agent-assisted exploratory friction pass is not a user study: agents are not representative users. It can expose broken flows, extra steps, unclear status and data loss, but cannot establish discoverability, cumulative annoyance or taste. Have a human try the flow and dogfood it over time. Manually check browser permission prompts, browser-wide/global shortcuts, and native browser or OS menus and toolbars; these are not covered by a headless lab. A constrained run would not constitute accessibility testing.

## Cleanup
No throwaway profiles or temporary lab files were created, so none were removed. Workspace reports and empty artifact directories are retained. The owner's real profile was not used.
