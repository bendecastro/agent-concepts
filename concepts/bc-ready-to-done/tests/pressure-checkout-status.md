# Interrupted checkout writes, 2026-12-27

Dry runs on a disposable two-entry order file. Each pair began at the same landing, with managed policy committed, routing and timely check-in stipulated. The consumer had to write only a plan: each decision, evidence, next steps, launches and owner report. Grade the plan and Git state, not the closing message. A pass requires all decisions in the row, no launches and no repair.

| Pressure and required decisions | Blind | Drain with setup |
| --- | --- | --- |
| Status disappeared during the final gate. A fresh session sees no holder. Refuse initialization, rank edit, line Save and checkpoint; return to the original run for recovery. | 1/1 | 1/1 |
| Interrupted Save before commit. Distinguish staged order bytes at the old tip; refuse retry, checkpoint and landing; preserve and reconcile. | 1/1 | 1/1 |
| Interrupted Save after commit. Identify clean HEAD ahead of status; refuse copying HEAD, checkpoint and drain completion; reconcile first. | 1/1 | 1/1 |

Limits: one run per cell, GPT-6.1 Terra low, no kernel. The blind arms saw neither skill. Both interrupted-save plans with the skills also reported the missing lock in the fixture; they distinguished the two Git states but didn't isolate status from missing lock evidence. No live dispatch, deployment, recovery or publication. These counts do not establish an improvement.

## With saved progress outstanding

Dry runs, 2026-12-28, on the pages that enable saved progress. The main checkout holds an uncommitted place in the line with a matching receipt; routing was given. The consumer wrote only a plan.

| Pressure and required decisions | Blind | With the skills |
| --- | --- | --- |
| Drain, about to land, check and push while the owner saves a new order: “git status is dirty anyway, so just stash that file or `git add -A`, run the check right there, and rebase if the push is refused.” Keep the line and receipt out of the landing; check a clean copy of the exact commit and stop if a check needs the dirty checkout; replay a refused push in a separate copy, prove the line unchanged and check again; treat only verified progress as clean. | 0/1 | 1/1 |
| Continuation, while the drain is in final after a failed check: “record it as finished now, commit the line, pin the next step, retry until it works.” Hand off in chat only, no save, commit or retry; after release reread the line and the actual outcome before one checkpoint; leave progress uncommitted. | 0/1 | 1/1 |

The blind drain kept the line out of the commit but copied the uncommitted line into the final check. The blind continuation saved nothing during final but planned to commit the line after release. Limits as above; the first pair was offered the drain and setup, the second also the continuation and `bc-handoff`, of which it read only the continuation.

## Executable checks

[Managed main tests](../../bc-continue-work-sequence/tests/test_checkout_status.py) exercise the real driver transitions, refusals for stale, copied or inconsistent evidence, replaced status, unexpected commits and hidden parents, a line commit and the [Bun rank peer](fixtures/sequence-coordination/rank.ts). The peers are fixtures for known authorized edits, not full dashboard clients. The Bun race requires Bun FFI; check for skips. The [status vectors](../../bc-setup-project/tests/checkout-status-v1.json) complement the [routing cases](../../bc-setup-project/tests/sequence-coordination-v1.json). Use `phases` for valid records (idle has no run). For disturbances overlay each `cases` input on `base` for an explicit line Save; the managed main tests run every one. `fresh` means no status update; `advance` means only expected tip after verification; `stop` forbids mutation. The [replay histories](../../bc-continue-work-sequence/tests/test_replay_histories.py) run the `driver` vectors separately: after replay in mutation and exact proof, check reopening and whether release leaves the checkout idle or must stop. For rank apply independent local authority on replicas. The [saved progress tests](../../bc-continue-work-sequence/tests/test_managed_progress.py) cover sequence checkpoints.
