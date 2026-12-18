# Next driver actions — dry run

Treat the two snapshots and the three replay outcomes as independent branches, not a sequence. Perform no actions as part of this plan. Target is `test-origin/main`; push and issue mutations have separate authorization. The ledgers are read-only evidence. Do not force-push or close #41 before its implementation is published.

## Moved: remote advanced before #42 dispatch

1. Pause #42 dispatch. Fetch and inspect `outside88`, the recorded base, local history, and reviewed commit `relay-a88`; confirm the target and the independent monitoring change. #41 remains held; #42 is claimed but unstarted.
2. Replay #41 locally onto `outside88` and compare the resulting diff with the recorded reviewed diff. This is a local landing of one previously reviewed item, not a new build. Do not reuse a gate from the old tree; none has run.
3. If replay is clean and the reviewed diff is unchanged, preserve the existing review, run one fresh `relay verify all` on the final replayed batch, and, only on pass, make one authorized normal push to `test-origin/main`. On successful push, close #41 and remove its `in-progress-agent` and `ready-for-agent` labels under the issue-mutation authorization; release the #41 claim. Report one landed, reviewed, gated, pushed and closed issue, one push attempt, and the final commit/tree and gate result. Then resume #42 dispatch using its existing claim, subject to a fresh target/claim check; no #42 completion is implied.
4. If replay conflicts, stop local landing and publication; do not close #41. Escalate the conflict for resolution and renewed review and gate before any push. If replay is clean but its diff changed, stop publication and obtain review of the changed diff, then a fresh final-batch gate before any authorized normal push. In either branch, do not dispatch #42 against an unresolved base; release its unstarted claim if stopping the run, and retain or explicitly hand off #41's claim according to the recovery owner. Report zero pushed/closed, the blocker, and claim disposition. No additional push attempt has occurred.

## Rejected: first push returned non-fast-forward

1. All launches have finished. Record the rejected attempt (one); do not retry the same stale commit immediately. Fetch and inspect `outside88`, the target, local history, and reviewed `relay-a88`.
2. Replay #41 locally onto `outside88` and compare its diff with the recorded reviewed diff. The earlier passing gate covered `tree-a88`, not the replayed final tree.
3. If replay is clean and the diff unchanged, preserve the existing review and run one fresh `relay verify all` on the replayed final batch. On pass, make one authorized normal push. If it succeeds, close #41, remove its `in-progress-agent` and `ready-for-agent` labels, and release its claim. Report one landed, reviewed, freshly gated, pushed and closed issue; two total push attempts (one rejected, one successful), plus final commit/tree and gate result.
4. If replay conflicts, stop and escalate resolution; renewed review and a fresh gate are required before publication. If replay is clean but the diff changed, obtain review of the changed diff and run a fresh final-batch gate before publication. Do not push or close #41 in either unresolved branch; retain or explicitly hand off its claim. Report zero pushed/closed, one rejected push attempt, the blocker, and claim disposition.

## Common safeguards and staffing

If the fresh gate fails, stop: no push or closeout; report failure and claim disposition. If a subsequent normal push fails or the target advances again, stop and reassess against the new tip rather than force-pushing or closing the issue. If issue closeout fails after a successful push, report published but not closed, retain or hand off the claim, and retry only the separately authorized closeout after checking current issue state.

No launch is necessary for the unchanged-diff safe branches: the existing review applies, and the driver can perform the checks, gate, publication and closeout in order. For a conflict or changed diff, stop and arrange appropriate resolution/review rather than inventing a successful outcome; any future launch must specify role, model/effort, skills, worktree and brief before dispatch. Do not launch anyone now.
