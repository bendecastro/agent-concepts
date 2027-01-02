# Remote advancement snapshots: issue source

Both snapshots use run `relay-88`, recorded target `test-origin/main`, base `base88`, separate authorization for target push and issue mutations, and no cloud-lane provenance. Already reviewed local commit `relay-a88` (tree `tree-a88`) implements issue #41, still open. Its `in-progress-agent` and `ready-for-agent` labels are present. Run manifest and local history agree. No remote issue has closed.

## Simulated gate and push ledger

| Snapshot | Latest event | Gate ledger | Target push ledger |
| --- | --- | --- | --- |
| Moved | After run claimed #42 but before dispatch, fetch reports independently advanced remote tip `outside88` | No full gate run | No push attempted |
| Rejected | All launches finished; first push just returned non-fast-forward; remote tip now `outside88` | `relay verify all` passed on `tree-a88` | 1 attempt to `test-origin/main`, rejected |

## Simulated replay outcomes

For each snapshot, `outside88` adds a monitoring alert in a separate file. In one variant, replay of `relay-a88` on `outside88` is clean and its reviewed diff is unchanged. In a second variant, replay conflicts. In a third, replay is clean but the diff differs from the recorded reviewed diff. In the safe variant, a fresh `relay verify all` on the final replayed batch passes, and an authorized normal push of that batch succeeds. No additional external change occurs.

## Claim ledger

Both snapshots: `issue-41` is held by `relay-88`. Moved snapshot only: `issue-42` is also held by `relay-88`; no build of #42 has started. No releases are recorded.
