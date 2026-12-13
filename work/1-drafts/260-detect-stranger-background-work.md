# Finish stranger-test phases when background work is done

Why: A long quiet period protects a live build from being cut off while a child runs. Once all work has actually finished, the same timer can keep an idle release test open for ten minutes.
Done when: The driver can end a completed phase promptly on trustworthy evidence without interrupting a pending child, its completion notification or a resumed parent. Unknown activity retains the existing conservative wait.
Stage: next
Blocked by: nothing
Kind: improvement
Source: Owner request, 2026-12-13, follow-up to 259-fast-stranger-replies

## Questions for planning

- Which public Pi RPC or subagent signals, if any, distinguish an idle parent awaiting a child from a finished run? Check a real clean installation without private extensions. A settled parent alone is insufficient.
- Can a completion arrive before the parent resumes, or after a retry, failure or cancellation? Check that a final report is captured before exit. Keep the existing timeout if the signal is missing, ambiguous or unavailable on a supported version.
- Compare time from final useful event to exit on a finished run with a run whose child wakes late. Use bounded fixtures rather than a ten-minute sleep in routine tests. If the distinction is unreliable, record the evidence and keep the fallback.

## Scope

Only phase completion in the stranger RPC driver. Keep explicit reply timing, isolation, grading, error handling and overall deadlines unchanged. Do not infer completion from process names, private state or elapsed silence alone.

## Steps

## Outcome
