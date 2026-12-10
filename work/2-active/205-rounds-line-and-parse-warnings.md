# Rounds line and parse warnings

Why: the owner's dashboard always shows a collapsed box of 36 parse warnings in the busiest project, so nobody reads it. Every one is a `Rounds:` line in a different form (`0 blocking reviews.`, notes in brackets, `1 review, 1 fix`). The drain rule says to raise `Rounds:` but does not show its format, `work_index.py --check` skips finished items, and the final value is written in the commit that finishes the item, so a malformed line is never caught. Attribution lines (`Built by:`) had the same gap.
Done when: the drain rule shows the exact `Rounds:` format where it says to write it; `--check` checks attribution and `Rounds:` lines in items finished in the current month; the reader accepts a trailing full stop, a missing replans count (0) and a trailing note in brackets; the dashboard's owner-facing warning box lists open items only; tests and a pressure test of the drain rule change.
Stage: next
Blocked by: 203-drafts-and-ready-work-folders
Kind: feature
Source: owner request 2026-12-09 (dashboard screenshot)
Planned: drain session 2026-12-10 (Done when is the step contract)
Held by: pi drain-209 since 2026-12-09 23:59 +00:00

## Steps

- [x] `bc-pipeline-to-done` source-work-items: spell out `Rounds: <n> blocking reviews, <m> replans` where the driver writes it; pressure test with and without.
- [x] `work_index.py` (scaffold and project copies): tolerant `Rounds:` parsing; `--check` covers attribution and `Rounds:` lines in items finished this month; tests first.
- [x] `--json` gains a top-level `warnings` list (path, message, severity) so the dashboard can read warnings instead of parsing them itself (moved here from `209-richer-work-data`).
- [ ] Dashboard (separate item in its repository): the warning box shows open items only; closed-item parse problems stay in `--check` output.
