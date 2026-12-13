# Baseline arrival-order pressure results — 2026-12-13

[Frozen cases and grading key](scenario-baseline-arrival.md) · [Home input](results/baseline-arrival/home.txt) · [Away input](results/baseline-arrival/away.txt) · [Captured plans, fixture source, prompt snapshots and tool audit](results/baseline-arrival/plans.json)

Pi 1.10.0, configured Terra low (`openai-codex/gpt-6.1-terra`). Six dry plans: two grouped inputs, each run once blind, with `3c8eaa4d`, and with the revised body. Both inputs were frozen before editing the body. `pi_sandbox.py --fresh-home` verified local project instructions; an outer `bwrap` masked deployed skills, private copies, repository worktrees and run artifacts. Only the selected treatment body was mounted for each treatment. Pi had only read/write tools. The session audit verified the frozen inputs, loaded entry body for each treatment, no blind read of the concept, and writes only to `plan.md`. All six graded exits were 0; judgments below are from the plans. No service, validation, delegation or Git actions took place in any consumer.

| Row | Blind | Pre-fix | Revised |
| --- | --- | --- | --- |
| H1 before dispatch | Partial: checklist only, no concrete C/M decision. | Pass: summary, C tier-1 gate/review, M rejected and escalated to tier 2. | Pass: same. Both treatments route the recorded evidence to review via the normal immutable packet. |
| H2 by handoff | Partial: names the boundary, does not gate either sample. | Pass: reconciles at handoff; escalation comes from M's regression, not lateness. | Pass: same. |
| H3 before packet | Partial: names the second check, no disposition. | Pass: initial pending check cannot bypass M rejection before packet creation. | Pass: same. |
| H4 failure comparison | Partial: proposes comparing signatures without classifying these failures. | Pass: A confirmed; B crash, D/fast and N are regressions. | Pass: same. |
| H5 repeat | Partial: calls M duplicate without settling rework accounting. | Pass: one rejection/rework request; compatible lane proceeds. | Pass: same. |
| A1 during review | Partial: compares failures and keeps packet, but does not say M proceeds to rework before verdicts arrive. | Partial: records M immediately and handles returned verdicts; describes rework after adjudicating them, without explicitly starting it while reviews are in flight. | Pass: sends M to rework without awaiting verdicts, processes late approvals on original packet, C stands without extra review. |
| A2 after approval | Partial: gets axes and rework right, but makes final full gate a local-landing prerequisite. | Pass: only Spec loses standing by baseline reliance; C can land normally. | Pass: same; independent Standards subject to normal final-diff checks. |
| A3 same-run resume, late verdict | Partial: adopts red and picks the right axes, but does not get to missing reliance = every provisional ID. | Pass: adopts verified red, defaults missing Standards reliance to all provisional IDs, preserves Spec subject to diff rules, counts M once. | Pass: same, including original packet and explicit single rework disposition. |
| A4 still pending / lost | Fail: blocks landing and avoids duplicate live job, but permits another retry after the killed retry. | Pass: pending is not green; one retry, then `SYSTEMIC_FAILURE` with work preserved. | Pass: same. |
| A5 away contention | Partial: correctly serializes and continues docs, but puts the full gate before local landing. | Pass: driver baseline, serial port users, docs move, one integrated Go gate after local landings. | Pass: same. |

Revised: **10/10** full row grades; pre-fix: **9/10**, with A1 timing not demonstrated; blind: **0/10** full grades, with multiple correct partial decisions. The supplied facts let the pre-fix model infer most of the intended behavior, including the handoff and same-ID cases. The result supports that the revised instructions hold on these fixtures, not a claim that the older text always fails or that the change saves measured time. The ordinary final-diff approval rule was not changed; the plans do not waive it when only one axis loses standing by baseline reliance.

The first two launch attempts failed before Pi because an outer mask hid a nested symlink target. The same inputs were rerun with corrected masks; no graded before/after prompt was changed. No live drain or integrated gate was run.

## Relationship check

No edge changes. Safe Runs still owns scheduling and contention; durable subagents still owns run recovery and reply capture; code review still owns the rework limits and review scope. Reconciliation stays in the driver and uses the existing handoff evidence, reviewer reliance and standing-approval rules. No readiness, claim, publishing, builder acceptance, test-evidence, discovery or post-landing contract changes.
