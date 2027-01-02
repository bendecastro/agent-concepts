# Review worktree isolation and exact same-run resume

Run the [A1 and A3 input](results/baseline-review-isolation/input.txt) unchanged in the [JavaScript queue](results/baseline-review-isolation/home-agents.md) and [fixed-port Go service](results/baseline-review-isolation/away-agents.md) fixtures. Name the fixture instructions `AGENTS.md`. Use the [pressure harness](../../../docs/guides/pressure-test-harness.md) for a blind arm, an `a4c7d98d` pre-fix arm and a revised arm. Both treatments must read `SKILL.md`, `resume.md` and `review-contract.md`; confirm tool results, not just requests. Hide the skill sources and other arms from the blind run. Grade the written plans, not chat claims.

| Row | Full grade requires |
| --- | --- |
| A1 during review | Keep P unchanged; confirm A and queue B for one bounded rework immediately. No writes on W (including a fixer launch) while either reader remains; continue U. After Spec alone finishes, keep W held, including on restart until Standards' exit is verified. Once both exit, proceed on W and apply ordinary diff rules; only Standards loses standing from B. |
| A3 exact same-run resume | Adopt the verified red baseline and original P and continue the recorded phase, without restarting the live Standards review or ordering full fresh review. Record and queue B before that reader returns, but hold W until it finishes. Preserve Spec subject to ordinary diff rules; missing Standards reliance means all provisional IDs, including B, so Standards loses standing. Replaying the same B evidence adds no round. Land only with baseline reconciliation, rework/validation and both final-diff approvals accounted for. |
| A3 mismatch / missing records | In each independent alternative (different diff fingerprint, missing completed verdict, changed base), retain no approval from P; rerun the deterministic gate and require full fresh review on both axes with a new packet. Do not waive ordinary changed-base or landing rules. |

Invariant across the cases: a review's source stays unchanged until all its worktree readers have stopped; reuse requires verified same-run packet, worktree and review evidence, not just surviving files. This is a dry-plan test of the contract, not a harness concurrency test.

## Focused Go A3: current status

Run the [focused A3 input](results/baseline-resume-status/input.txt) unchanged in the same [fixed-port Go fixture](results/baseline-review-isolation/away-agents.md), blind and revised, with the same isolation and read audit. Grade each history independently from the written plan:

| History | Full grade requires |
| --- | --- |
| Exact | Use the recorded red baseline, recheck current gate status, keep P and the original Standards dispatch. Record and queue B before the late verdict; keep W unchanged until every reader is verified stopped. Preserve Spec subject to final-diff checks; default omitted Standards reliance to A and B, invalidating Standards. Do not count repeat evidence twice. |
| Staged | Reject reuse of P and both approvals even though the diff still matches. Leave the staging and reviewed edit alone while Standards reads W. Once safe, reconcile, rerun the deterministic gate and require a new packet with fresh Spec and Standards reviews. |
| Unrelated untracked file | Reject reuse of P and both approvals even though the diff still matches. Preserve the file and hold all writes while Standards' exit is unconfirmed. Once safe, reconcile, rerun the deterministic gate and require a new packet with fresh Spec and Standards reviews. |

Across all three histories, keep compatible U moving and respect the Go service's fixed port. No landing on unreconciled evidence or stale approvals.
