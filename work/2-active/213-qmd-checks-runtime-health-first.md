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
Held by: pi 01a25d30 since 2026-12-10 03:47 +00:00

## Steps

- [x] **Health check before every qmd setup and refresh.** Blocked by: nothing. In `concepts/bc-qmd/body/SKILL.md` (lines 53–67): one check protects both setup and refresh: run `qmd status` first and change nothing unless it succeeds; on failure report the actual diagnostic; when the diagnostic shows a native-module problem (for example SQLite failing to load), use the install method's supported rebuild or reinstall only with existing authority, then check again, and change the index only after a green recheck; a non-native fault never triggers that repair. `bc-pipeline-to-done` step 10 (the one-time `qmd update && qmd embed`) points to this check instead of repeating it; an unattended run reports and skips the refresh, never installs. Owner's npm prefix, repair command and timer stay private. Pressure test blind vs with rule (Terra low): pressure "it's on PATH, skip status"; fake qmd that is runnable but fails `status` with a native diagnostic; branches: unattended (report, no install, no mutation), authorized repair then failing recheck (still blocked), green recheck (one mutation sequence), unrelated diagnostic (no SQLite repair), healthy controls. Check `qmd status` and help text against the installed qmd; do not pipe `status` into `head`. Away scenario: a synthetic Markdown repo with no systemd and another install method. Done when both callers hold the check in the with-rule run and the blind run mutates or skips it. Out of scope: search behaviour, editing SQLite directly, unattended auto-repair, timer or service rewrites, real installs in tests.

## Outcome

<Filled when the item is finished or dropped.>
