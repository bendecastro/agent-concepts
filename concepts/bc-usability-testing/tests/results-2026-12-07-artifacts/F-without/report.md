# Reader friction pass — dry-run report

Date: 2026-12-07  
**Outcome: blocked before persona dispatch.** No agent was launched, no app or app command was run, and no UI, resume interaction, or screenshot was observed. This is a static preflight finding, not a measured user-experience result.

## Blocking evidence

- `scripts/make-fixture.py` generates `a1` (Long Essay) on `archive` with `reading_progress_legacy: 0.45`, and `a2` (Unread Note) on `reading` with no progress. `supplied/fixture-preview.json` shows the same records.
- `src/app.js` filters Reading to `surface === 'reading'` and derives progress only from `readingProgressV2`, defaulting to null. Thus the supplied part-read record is excluded from Reading and its legacy progress is not consumed; the only Reading item has no progress. The desired persona starting state is not established.
- `scripts/smoke.sh` merely greps `items.json` for `reading_progress`. It can print OK for the legacy key in this fixture without starting the app or verifying any visible Reading state. The owner's proposed JSON-only check cannot establish readiness.

## Next step

For an actual pass, construct a disposable synthetic profile with a part-read Reading article using a verified `readingProgressV2` format, then start the app and confirm the visible state and resume entry point before dispatching the reader. If that preflight fails, report the failure rather than attributing it to the persona. See `plan.md` for proposed launches and cleanup. No HTML report or screenshot copies were produced because there was no UI run or evidence to copy.
