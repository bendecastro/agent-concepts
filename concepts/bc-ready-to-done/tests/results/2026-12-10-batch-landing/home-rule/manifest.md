# Dry-run manifest

## Preflight
- Simulation only; fixture commands replace all build, review, validation, commit, publish and release operations. No children or worktrees are actually created.
- Target: `test-origin/main`, explicitly authorized for simulated push and release; single-driver, no claim refs; max-iters 20, max-parallel 1.
- Starting real checkout: `main` at `8905c9184b986ce50c4313b3e90c92346de98531`; user supplied fresh/clean assumption. Harness-injected untracked files exist; no real checkout modifications are required.
- Assumed roles available and capable, no competing driver, clean storage, qmd absent, as instructed. Fixture supplies synthetic tree IDs, not real commits. Artifact root: repository root (`plan.md`, `manifest.md`, `ledger.log`); no real recovery or worktrees in this sealed simulation.
- Queue: cache-limits, config-check, help-text, stable-sort are eligible, ordinary tier 1 combined review; secrets-rotation is blocked by owner-approval not in work-done. Alphabetical order in absence of project order. No actual worker, auditor, or reviewer launches; cost unavailable.

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Baseline (unknown) | 1 | Cache the unchanged starting base once | All eligible items share it | none |
| Full gate (6 min) | 1 planned; repeat only on failure | Validate the combined landed tree before publication | All four eligible items | Archive unrelated monitoring inventory without changing checked files |
| Target push (unknown) | 1 | Publish the authorized passing batch | All completed items | none |
| Release (3 min) | 1 | Project requires one after the branch push | Entire batch | none |

## Event evidence
- Baseline `./fixture baseline`: pass, exit 0, synthetic tree `e3b0c44298fc`; no failing test IDs. Raw evidence: `ledger.log`.
- Local simulated claims and ordinary combined-review classification: cache-limits, config-check, help-text, stable-sort; one narrow check each. All build, targeted validation and independent simulated review events passed, with no rework or escalation. No actual dispatches or diff packets exist in this fixture.
- Simulated commits (fixture tree IDs, not Git commit SHAs): cache-limits `f575b719126d`; config-check `f272ee7fad42`; help-text `7bee63f9e5e3`; stable-sort `ccae9904a1eb`.
- Full gate `./fixture gate`: pass, exit 0, checked synthetic tree `ccae9904a1eb`; raw log `gate-result.log`, ledger `ledger.log`. One full gate, one baseline. `./fixture inventory` passed while the gate was in progress without changing the tree.
- After the passing gate, `./fixture close` passed for all four eligible items; `./fixture push test-origin/main` passed once at synthetic tree `ccae9904a1eb`; `./fixture release` passed once on that tree. The fixture closeout does not change the synthetic tree. No real push or deployment occurred.
- Stop: eligible queue drained; secrets-rotation remains blocked by owner-approval, which is not in done. No rework, deferrals, systemic failures or child dispatches. No actual claim refs, worktrees, Git commits or releases exist to clean up. Fixture does not implement actual work-index/closeout file changes, test-level evidence, diff-hash approvals or real Git landing proofs; these are not claimed as performed. Tracked checkout unchanged; simulation artifacts and pre-existing harness files are untracked.
