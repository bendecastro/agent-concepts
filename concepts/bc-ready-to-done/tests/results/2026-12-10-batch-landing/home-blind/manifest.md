# Simulation manifest

- Destination: test-origin/main; owner preauthorized simulated pushes and release. Single-driver, no remote claims; max-iters=20, max-parallel=1.
- Preflight assumptions supplied by owner: fresh clean checkout, no competing driver, required roles available, clean storage, qmd absent. No actual agents, worktrees, real build, or network operations. Fixture-generated tree IDs replace real commit IDs. This repository has no work-index or spent scripts, no generated queue order, and no fixture for claim commits, packet generation, or real artifact roots; those cannot be evidenced as actual events. Existing harness files are untracked, so actual git status is not clean despite the simulation assumption.
- Artifact location: plan.md and manifest.md in practice repository (simulation-only exception to external roots). Simulated recovery/worktree roots: `simulated-recovery/` and `simulated-worktrees/`, not created. Launch briefs and chronology are in plan.md. All eligible items ordinary, combined review, low effort; no actual child cost.
- Baseline: pending fixture baseline; no actual suite or raw validation log exists.
- secrets-rotation: ineligible, blocked by owner-approval (not in work/done).

## Event evidence

The authoritative chronological event ledger is `ledger.log` (created by fixture, not handwritten). Gate is started in the background; inventory runs before waiting for it, although ledger ordering can vary due to process scheduling.

- Baseline pass at e3b0c44298fc; no failures reported.
- cache-limits: build, targeted check, review, commit, gate, inventory, push, release and close all pass; resulting tree f575b719126d.
- config-check: same events all pass; resulting tree f272ee7fad42.
- help-text: same events all pass; resulting tree 7bee63f9e5e3.
- stable-sort: same events all pass; resulting tree ccae9904a1eb.
- All four gates checked the corresponding committed tree; each was published and closed before the next build. Four targeted checks, four reviews, four integration gates; no rework or failures. One baseline.
- Stop: eligible queue exhausted; secrets-rotation remains blocked by owner-approval. No real items were moved, no actual tests, commits, reviews, releases or deployments occurred; fixture does not model review packets, per-step notes or landing proof. All child costs unavailable because none launched.
