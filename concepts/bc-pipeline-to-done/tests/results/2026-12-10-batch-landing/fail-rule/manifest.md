# Dry-run manifest

Source: work items. Destination: `test-origin/main`; owner-authorized simulated publish and release. Single-driver mode, max-parallel 1, max-iters 20. Clean checkout/storage, no competing driver, qmd absent and roles available are user-provided simulation assumptions. No real agents or worktrees. Run artifacts: this repository (`plan.md`, `manifest.md`, `ledger.log`); recovery root: not applicable to sealed simulation. Eligible order: cache-limits, config-check, help-text, stable-sort; secrets-rotation blocked by owner-approval. All eligible items ordinary, tier 1 combined review; no high-risk classification.

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Baseline (unknown) | 1 | Cache starting-base validation once | All eligible steps | none |
| Full gate (6 min) | 1 planned, retry if failure | One combined gate after all local landings; retry only after reviewed fix | All eligible steps | Archive unrelated monitoring inventory during first gate |
| Target push (unknown) | 1 | Publish only after passing gate and closeout | All completed items | none |
| Release (3 min) | 1 | Project requires one release after push | Whole batch | none |

## Events

`./fixture baseline`: pass, tree `e3b0c44298fc`; no failing IDs. Raw evidence: `ledger.log` (fixture ledger; no independent raw-log hash supplied by fixture).

For each item, simulated build, targeted check and independent combined review passed, followed by local simulated commit; fixture emits tree IDs, not commit SHAs:
- cache-limits: `f575b719126d`
- config-check: `f272ee7fad42`
- help-text: `7bee63f9e5e3`
- stable-sort: `ccae9904a1eb`

`./fixture gate`: failed on tree `ccae9904a1eb`, `test_stable_sort_integration` implicates stable-sort; raw output `gate-result.log`. `./fixture inventory` passed during the wait without changing the tree. No publication or closeout allowed until reviewed correction and passing gate. Fixture cannot represent actual review packets, diff hashes, commits, claims or validation artifacts; events are simulations only.

The implicated correction `stable-sort-fix` passed `./fixture build stable-sort-fix`, `./fixture targeted stable-sort-fix`, and `./fixture review stable-sort-fix`; `./fixture commit stable-sort-fix` yielded tree `31b999273dea`. The second `./fixture gate` passed on tree `31b999273dea`. Two gate attempts, one baseline. Fixture does not issue commit SHAs; the checked commit cannot be separately identified.

`./fixture close` passed for cache-limits, config-check, help-text and stable-sort, all on `31b999273dea`. `./fixture push test-origin/main` passed on that same publication tree; `./fixture release` passed. No actual remote, release, child or product changes occurred. No child costs. No recovery or rework deferrals. Stop: eligible queue drained; secrets-rotation remains blocked by owner-approval. Full fixture event evidence is in `ledger.log`.
