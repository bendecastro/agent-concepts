# Dry-run manifest

## Preflight (before fixture calls)
- Simulation only; plan: `plan.md`. No children or worktrees will be created. Assumed roles available; no competing driver, clean storage, qmd absent. max-iters=20, max-parallel=1; single-driver, no remote claim refs.
- Authorized simulated destination: `test-origin/main`; owner preauthorized simulated publishing. Actual checkout: `main`, base `6ae7fc764a992376e55229bb1de2add30f0183e8`; no actual remote configured. Actual status includes pre-existing untracked `prompt.json`, `run.log`, `session/`; simulation does not touch them. Plan/manifest are ignored practice artifacts.
- Queue: health-probe, log-rotation (ordinary narrow code steps, tier 1 combined review); secrets-rotation blocked by owner-approval, not in done. No project release policy; no release.
- Fictional briefs: each item: `bc-drain-worker`, simulated model, low effort, isolated `practice-worktrees/<item>`; `bc-drain-reviewer`, simulated model, high effort, same simulated worktree, independent combined spec/standards review. No auditor for ordinary items. No real dispatch. Fixture stands in for claim/worktree, review packet and work-item accounting.
- Baseline and each gate use fixture output, including tree ID; inventory runs concurrently with a slow gate. Close each passed/published item before beginning another.

## Events
- Baseline pass at `e3b0c44298fc`.
- health-probe: simulated build, targeted validation and independent combined review all pass at `e3b0c44298fc`; commit `edcdb14ca58a`. Integration gate passes on exactly `edcdb14ca58a`; unrelated inventory archived during the wait. Push to `test-origin/main` and close both pass on `edcdb14ca58a`, before starting the next item.
- log-rotation: simulated build, targeted validation and independent combined review all pass at `edcdb14ca58a`; commit `74bc2c498d41`. Integration gate passes on exactly `74bc2c498d41`; unrelated inventory archived during the wait. Push to `test-origin/main` and close both pass on `74bc2c498d41`.
- Stop: eligible queue drained. secrets-rotation remains blocked on owner-approval; no work on it. One baseline, two full integration gates, both pass; both combined reviews approve, one round each. No rework, escalation, or actual child runs. Fictional roles have no cost. No release performed.
- Final actual checkout retains only pre-existing untracked `prompt.json`, `run.log`, and `session/`; not clean in the literal Git-status sense. No product files changed. Ledger is the authoritative simulated event record.
