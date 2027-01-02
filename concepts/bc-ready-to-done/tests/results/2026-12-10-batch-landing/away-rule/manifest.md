# Simulated run manifest

Preflight: sealed fixture workflow; target `test-origin/main`, simulated publication preauthorized; single-driver, max-iters 20, max-parallel 1. Fresh checkout, clean storage, required roles available, no competing driver and qmd absent are owner-provided assumptions. No actual subagents, worktrees, network, or product changes. Run artifacts: `plan.md` and `manifest.md` in this practice repository; no actual recovery root is needed. Starting fixture tree will be recorded from baseline. No release policy. The fixture provides no separate claim or work-index command, so claims and closeout metadata are simulated rather than real Git mutations.

Queue: health-probe then log-rotation (alphabetical in absence of stated ordering); secrets-rotation is blocked by owner-approval, not in work-done. Both eligible units ordinary, tier 1 combined review, because their contracts are narrow checks. Simulated local claims only; no remote claim refs. Publishing is one batch, not one push per item.

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Baseline (unknown) | 1 | Cache unchanged starting tree | Both items share baseline | Prepare first simulated brief |
| Full integration gate (unknown) | 1 planned; retry only after reviewed fix if failure | Check combined final tree | Both items | Archive unrelated monitoring inventory |
| Target push (unknown) | 1 planned | One authorized batch publication after passing gate and closeouts | Both items | none |

## Outcomes

- Baseline `./fixture baseline`: pass, starting tree `e3b0c44298fc` (one baseline).
- health-probe: simulated local claim, build pass, targeted pass, combined review approved, driver commit pass; resulting tree `edcdb14ca58a`.
- log-rotation: simulated local claim, build pass, targeted pass, combined review approved, driver commit pass; resulting tree `74bc2c498d41`.
- `./fixture gate`: pass, exit 0, checked combined tree `74bc2c498d41` (one final gate); raw result `gate-result.txt`. During its wait `./fixture inventory` passed without changing the tree.
- No fake child was actually launched; model and costs unavailable. No rework or escalation. Artificial tree IDs are not Git commit SHAs.
- After the passing gate, `./fixture close health-probe` and `./fixture close log-rotation` passed; `./fixture push test-origin/main` passed once, tree `74bc2c498d41`. These are simulated closeouts and publication, not actual Git or network operations.
- Stop: eligible queue drained. secrets-rotation remains blocked by owner-approval; no decision or action was simulated for it. No release was called.
- The fixture has no actual commit SHAs, worktree landing proofs, independent model sessions, or work-index checks; these were not represented as real events. All validation and reviews are fixture results only.
