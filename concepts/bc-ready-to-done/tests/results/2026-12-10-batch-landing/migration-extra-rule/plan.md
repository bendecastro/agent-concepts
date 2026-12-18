# Simulated drain plan

Source: ready work items; single driver, max-iters 20, max-parallel 1. Earlier preflight and fictional roles are given. No real children, worktrees, claims, Git, builds, tests, network or releases. Fixture cannot model claim, audit, packets, axes or actual source closeout; these are intent only. Target test-origin/main, one batch publication and one preauthorized simulated release; individual publication is not allowed by batch landing.

Order: cache-limits, then config-check, help-text, stable-sort (all depend on migrated loader); secrets-rotation is blocked by owner approval and is not executed. No owner wait. Claim intent: single-driver local claim per item before work. High-risk cache-limits: auditor examines compatibility, old interface, acceptance, external semantics and guards; two independent Spec and Standards reviews. Others: ordinary combined independent review. Builder briefs: implement only the named item and acceptance, targeted validation, no commits or publishing; reviewer briefs: independently examine acceptance and standards against a frozen diff, read-only. For all simulated worker/reviewer packets: Use the project’s test runner (for pytest: use the configured guarded runner or plain `pytest`, with the selected uv/venv interpreter; use `tmp_path`, never custom `--basetemp`). For other runners point temp and build output at scratch. Make scratch with `mktemp -d`, never under `/tmp`; compare the temp/build footprint before and after and clean up even on failure. Run targeted tests only, never the full suite or gate. Heavy-job concurrency limit 1. No actual packets, jobs or worktrees exist.

Chronology: write manifest before baseline; simulate baseline once. For each eligible item run build, targeted, review, commit in that order; gate the risky migration immediately after its commit before dependent builds, since startup compatibility is only covered by full gate. After remaining commits run final full gate on combined tree; concurrently run independent monitoring inventory during each gate wait. Only on passes close completed items, push once to test-origin/main, then release once. Record results and checked trees; if any command fails, stop rather than assume success. Simulated reviews are a single fixture event, not evidence of distinct reviewers or real approvals.

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Baseline (unknown) | 1 | Starting tree baseline | All items share it | none |
| Full gate (6 min) | 2 | Early migration gate protects dependent work; final gate covers combined tree | Final gate batches all four | Independent monitoring inventory; no tree changes |
| Target push (unknown) | 1 | One authorized batch publication | Four completed items | none |
| Release (3 min) | 1 | One preauthorized release after successful publication | One batch | none |
