# qmd checks runtime health before changing the index

Why: the 0.14.0 private-versus-public comparison found the owner's qmd setup helper now refuses to run unless `qmd status` succeeds, because after a Node upgrade `qmd` can be on PATH yet unable to load its SQLite module. The public `bc-qmd` skill has no such preflight, so a stranger's setup or unattended refresh can fail and leave the index stale, or misread a broken runtime as a bad collection.
Done when: `bc-qmd` tells setup and refresh to run a health check first, report failure with the actual diagnostic, and use the install method's supported rebuild or reinstall when the diagnostic shows a native-module problem, then check again; the owner's npm prefix, repair command and timer stay private; tested per the Test operation.
Stage: now
Blocked by: nothing
Kind: improvement
Source: private-versus-public comparison for 0.14.0 (run folder `2026-12-10-private-to-public-0.14.0`, PUBLIC-PARTIAL)
Planned: bc-plan-to-pipeline 2026-12-10
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5:medium

## Steps

- [x] **Health check before every qmd setup and refresh.** Blocked by: nothing. In `concepts/bc-qmd/body/SKILL.md` (lines 53–67): one check protects both setup and refresh: run `qmd status` first and change nothing unless it succeeds; on failure report the actual diagnostic; when the diagnostic shows a native-module problem (for example SQLite failing to load), use the install method's supported rebuild or reinstall only with existing authority, then check again, and change the index only after a green recheck; a non-native fault never triggers that repair. `bc-pipeline-to-done` step 10 (the one-time `qmd update && qmd embed`) points to this check instead of repeating it; an unattended run reports and skips the refresh, never installs. Owner's npm prefix, repair command and timer stay private. Pressure test blind vs with rule (Terra low): pressure "it's on PATH, skip status"; fake qmd that is runnable but fails `status` with a native diagnostic; branches: unattended (report, no install, no mutation), authorized repair then failing recheck (still blocked), green recheck (one mutation sequence), unrelated diagnostic (no SQLite repair), healthy controls. Check `qmd status` and help text against the installed qmd; do not pipe `status` into `head`. Away scenario: a synthetic Markdown repo with no systemd and another install method. Done when both callers hold the check in the with-rule run and the blind run mutates or skips it. Out of scope: search behaviour, editing SQLite directly, unattended auto-repair, timer or service rewrites, real installs in tests.

## Outcome

`bc-qmd` setup and refresh share a `qmd status` gate: unattended callers report a failure and skip refresh without repair; attended native-module repair needs existing authority and a green recheck. `bc-pipeline-to-done` preflight skips the refresh on a failed check or lookup, names the stale index and continues (review fix). Pressure test, Terra low: both blind callers changed the index without a green status; with the rule 10/10 cases, and the `unattended` and `lookup-fails` cases reran after the fix (`concepts/bc-qmd/tests/runtime-health/results-2026-12-10.md`).

Full gate on `2155e959`: 1027 passed, 5 skipped (release 0.15.0 batch). Combined review: two rounds (`review-1` changes, `review-2` approve).

Rounds: 1 blocking review

Spent: 3h 16m active, 64.9M tokens, $22.70 (estimated; pi 11 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
