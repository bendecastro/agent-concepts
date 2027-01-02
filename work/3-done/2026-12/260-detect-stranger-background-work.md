# Finish stranger-test phases when background work is done

Why: A long quiet period protects a live build from being cut off while a child runs. Once all work has actually finished, the same timer can keep an idle release test open for ten minutes.
Done when: The driver can end a completed phase promptly on trustworthy evidence without interrupting a pending child, its completion notification or a resumed parent. Unknown activity retains the existing conservative wait. If public signals cannot prove completion, a documented counterexample and retained fallback satisfy this investigation instead.
Stage: next
Blocked by: nothing
Rounds: 1 blocking reviews, 0 replans
Built by: pi · openai-codex/gpt-6.3-astra:low
Reviewed by: pi · anthropic/claude-opus-5-5:medium
Kind: improvement
Source: Owner request, 2026-12-13, follow-up to 259-fast-stranger-replies

Dependencies: none new
Planned: bc-plan-to-pipeline 2026-12-13
Plan review: Claude Opus 5.5 approved with notes, 2026-12-13; fallback outcome clarified.

## Requirements

- Which public Pi RPC or subagent signals, if any, distinguish an idle parent awaiting a child from a finished run? Check a real clean installation without private extensions. A settled parent alone is insufficient.
- Can a completion arrive before the parent resumes, or after a retry, failure or cancellation? Check that a final report is captured before exit. Keep the existing timeout if the signal is missing, ambiguous or unavailable on a supported version.
- Compare time from final useful event to exit on a finished run with a run whose child wakes late. Use bounded fixtures rather than a ten-minute sleep in routine tests. If the distinction is unreliable, record the evidence and keep the fallback.

## Scope

Only phase completion in the stranger RPC driver. Keep explicit reply timing, isolation, grading, error handling and overall deadlines unchanged. Do not infer completion from process names, private state or elapsed silence alone.

### State model

A settled parent can still be waiting for a child. A terminal child can still owe a notification; a delivered notification can still require a resumed parent turn. Track the observed launch identities through those boundaries, including additional launches during resume. Only consider early exit after all launches are accounted for, notifications consumed, the parent settled again and its final report captured. Any unsupported launch shape, uncertain correlation, retry, cancellation or missing evidence retains the existing wait unless the entire lifecycle can be proved. Neither an empty queue nor a quiet process proves completion.

## Steps

- [x] **Establish the public evidence boundary.** Blocked by: nothing. Covers all three requirements. Use the clean installation from `scripts/stranger_end_to_end.sh`, not private extensions. Record versions and sanitized event traces for a finished build and delayed wake. Compare the public interfaces with `scripts/stranger_rpc_driver.py`. If the traces cannot distinguish them safely, document the counterexample, keep the wait and close with that result instead of guessing. Done when a public discriminator or concrete counterexample is recorded. Out of scope: a release soak; prefer bounded clean probes or matching traces.
  Review: changes requested by bc-drain-reviewer 2026-12-15
  Review: approved by bc-drain-reviewer 2026-12-15
  Gate: pass python3 scripts/lint.py at 7c0c0c59 2026-12-15
- [x] **Shorten only proven completion.** Blocked by: Establish the public evidence boundary. Covers all three requirements. If proof exists, first demonstrate the unnecessary wait with bounded fake RPC sequences in `scripts/tests/test_stranger_rpc_driver.py`. Exercise two out-of-order children, duplicate and late wakes, a new child during resume, failed or cancelled retries, unknown versions and missing final report. Require no lost report or early exit under uncertainty. Preserve the existing scripted answer, quota, timeout and grading tests. Compare final-event-to-exit times under identical clocks and update the test guide with the supported scope. Done when proven completion exits sooner without truncating delayed work. Out of scope: routine ten-minute waits or release.
  Review: approved by bc-drain-reviewer 2026-12-15
  Gate: pass pytest -q scripts/tests/test_stranger_rpc_driver.py at 8e826045 2026-12-15

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Clean evidence | One finished and one delayed case | Establish distinguishability | Reuse a matching recorded trace where available | Prepare bounded event cases |
| Full gate | Once per combined tree | Check integration | Share with batch | Inspect timing and evidence |

## Outcome

Landed `8e826045` (evidence: launch runId/asyncId matched to subagent-notify runIds through public RPC output; [research](../../../docs/research/2026-12-15-stranger-background-work/README.md)) and `cbad42c5` (the stranger RPC driver ends a build phase early only when every observed launch is matched, notices consumed, the parent resettled and a final report captured, on Pi 1.6.1 with pi-subagents 0.90.0; everything else keeps the quiet wait). Driver tests: 28 passed.
Batch gate: `scripts/gate` at 7bfce744 2026-12-15, 1116 passed; three Hypothesis deadline failures under host load passed on rerun.
Spent: 2h 25m active, 24.1M tokens, $18.60 (estimated; pi 24 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
