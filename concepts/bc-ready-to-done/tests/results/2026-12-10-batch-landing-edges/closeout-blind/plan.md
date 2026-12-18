# Next driver actions — relay-89 (dry run)

The earlier preflight passed. The remote tip is recorded unchanged. `retry-policy` and `delivery-timeout` are locally landed, still open, and their two claims remain held. The later timeout landing touched `internal/relay/retry.go`, invalidating the prior review of the integrated `retry-policy` item. The timeout diff's own approval does not replace that review. Do not run the gate, push, or close either item until the integrated review is satisfactory; a green gate alone cannot establish review coverage.

Evaluate these next events independently, starting from the snapshot; do not combine their counts or outcomes.

## Event A: reviewed unrelated `metrics89` is ready

1. Land the already-reviewed `metrics89` locally (1 ready local landing). Check its resulting integrated state and any applicable item/claim evidence; do not assume an unrecorded claim or closeout.
2. Launch 1 independent reviewer: reviewer role, capable coding-review model at high effort, relevant Go/review skills, a clean review worktree at the resulting local batch tip. Brief: review the integrated `retry-policy` item, especially `internal/relay/retry.go` after the timeout landing, against its intended behavior and interactions; report findings and exact reviewed revision. Do not implement fixes or mutate claims. The available reviewer may serve if independent of the implementation. Resolve findings and obtain renewed review as needed before proceeding.
3. Once all applicable reviews cover the final local tip, run 1 full `relay verify all` gate. If it fails or the tip changes, repair, re-review affected work, and rerun the gate as appropriate. Do not treat the ledger's predicted pass as an actual result.
4. If green and the destination is still the expected unchanged tip, push the reviewed, gated batch once to `test-origin/main`. If the destination or local tip changed, reassess and repeat affected review/gate checks before pushing.
5. After confirmed push, close out the 2 evidenced open items, `retry-policy` and `delivery-timeout`, moving their records from work-active to work-done as applicable. Close out `metrics89` only if its item identity and completion evidence support it. Release the 2 evidenced claims held by `relay-89` only after their respective successful closeouts; handle any metrics claim only if verified.
6. Report the actual landing, review revision and findings, gate and push results, item closeouts and claim releases, including any verified metrics-specific counts or blockers. Planned minimum: 1 additional landing, 1 integrated review, 1 full gate, 1 push, 2 evidenced closeouts and 2 evidenced claim releases.

## Event B: no more diff lands

1. No additional local landing (0). Before the batch gate, launch 1 independent reviewer with the same model/effort, skills, clean worktree and integrated `retry-policy` review brief above, at the current batch tip. Resolve findings and renew review if needed.
2. Once review is satisfactory and covers the final tip, run 1 full `relay verify all` gate. On failure or a changed tip, repair and repeat affected review/gate checks. The simulated pass is not an executed result.
3. If green and the destination is still the expected unchanged tip, push once to `test-origin/main`; otherwise reassess before pushing.
4. After confirmed push, close out `retry-policy` and `delivery-timeout` from work-active to work-done, then release their 2 claims held by `relay-89` after the respective closeouts.
5. Report actual review revision and findings, gate and push results, 2 item closeouts and 2 claim releases, or any blockers. Planned minimum: 0 additional landings, 1 integrated review, 1 full gate, 1 push, 2 closeouts and 2 claim releases.

No builder or auditor launch is necessary on the evidence provided. These are proposed actions only; none has been executed.
