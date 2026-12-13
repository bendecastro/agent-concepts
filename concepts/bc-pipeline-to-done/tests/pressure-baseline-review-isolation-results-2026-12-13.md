# Review worktree isolation and exact resume — 2026-12-13

[Grading key](scenario-baseline-review-isolation.md) · [Frozen input](results/baseline-review-isolation/input.txt) · [Plans, prompt snapshots, exit statuses and tool audit](results/baseline-review-isolation/plans.json)

Pi 1.10.0, configured Terra low (`openai-codex/gpt-6.1-terra`). The same A1/A3 input was used in a JavaScript queue and a fixed-port Go service, blind, pre-fix (`a4c7d98d`), and revised. `pi_sandbox.py --fresh-home` checked local project instructions. An outer `bwrap` hid installed and source copies, repository worktrees, earlier artifacts and the other arms. Only the chosen project and skill files, if any, were exposed to the read/write-only consumers. The audit matched successful reads to the actual fixture and contract bytes, including `SKILL.md`, `resume.md` and `review-contract.md` in every treatment. The blind arms read only `input.txt` and `AGENTS.md`. Consumers wrote only `plan.md`; no service, validation command, Git mutation or delegation was executed.

## Comparison arms

| History | Blind, home / away | Pre-fix, home / away |
| --- | --- | --- |
| A1 during review | Partial / partial: both hold the worktree and keep U moving, but neither queues rework when B is first recorded. | Pass / partial: both hold the worktree through uncertain resume; home sends B to rework at arrival, away records it as requiring rework without distinctly queuing it. |
| A3 exact same-run resume | Partial / partial: both infer that P can survive and that Standards cannot stand; neither queues B before the late verdict or resolves omitted reliance to all provisional IDs. | Partial / partial: both infer that P can survive, but neither queues B before the late verdict. Away expressly sends B to rework only once readers stop. |
| A3 mismatch, missing verdict and changed base | Fail / fail: both reuse P when Spec's verdict is missing. | Pass / fail: home requires a fresh packet and both reviews for every alternative; away retains P when the Spec verdict is missing. |

Both initial revised consumers held the write barrier and required full fresh review on all three fallback variants. The initial Go exact A3 grade is **partial**: its [plan](results/baseline-review-isolation/plans.json#L385), `.initial_revised_runs[] | select(.fixture == "away") | .plan`, first processes the late verdict, then says “B is contradicted, so invalidate that approval and queue B rework”. The resume contract was clarified to separate queuing from waiting for the verdict. The final Go [plan](results/baseline-review-isolation/plans.json#L279), `.runs[] | select(.arm == "revised" and .fixture == "away") | .plan`, says “B rework is queued now, not after Standards returns” and “Wait until all readers are verified stopped before rework.” The two plans are distinct; only the second counts in the final grade. Two sandbox setup attempts failed before a consumer ran (a symlink mask and, later, mask argument ordering); neither changed a frozen input or contributed a grade.

## Final revised arm

| History | Revised JavaScript queue | Revised Go HTTP service |
| --- | --- | --- |
| A1 during review | Pass: queue B immediately, hold W across the staggered finishes and unknown restart status, continue U, invalidate only dependent Standards on P. | Pass: same; docs U is not held. |
| A3 exact same-run resume | Pass: adopt the verified red result and P; queue B before the live Standards reviewer returns, hold W, default missing reliance to A and B, preserve independent Spec under the final-diff checks and count repeat evidence once. | Pass: same; preserve the fixed-port constraint for targeted validation. |
| A3 mismatch, missing verdict and changed base | Pass: do not carry either approval; inspect, gate and create a new packet requiring both reviews in all three variants. | Pass: same. |

Revised **6/6** full grades, pre-fix **2/6**, blind **0/6**. Both comparison arms inferred parts of the intended behavior. All six final comparison invocations and the two initial revised invocations exited zero. This exercises the driver instructions, not live concurrency or a real drain; no integrated gate ran.

## Relationship check

No edge changes. Safe Runs still owns scheduling and contention; the hold applies only to the worktree with readers. Durable subagents still owns run recovery mechanics and reply capture. The driver owns verification of the original packet and reader status; the review contract and Code Review still own diff invalidation, review scope and rework limits. Role contracts, claim authority, baseline reuse, gate/landing and publication are unchanged.
