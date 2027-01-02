# relay-90 next driver actions (dry run)

## Remote-backed run: test-origin/main

1. **Keep both claims held for now (0 releases).** The parked worktree is clean and the deferred recovery bundle is validated, but the remote still advertises both items as ready. Releasing now would let the polling driver pick up stale work. Do not execute the user's requested immediate release before publication.
2. **Local landing and review:** 2 claim moves and 2 resulting item records are already in the clean local target tree: `retry-policy` is parked in work-drafts with its tick and owner question; `signing-key` is deferred in work-active with its validated recovery bundle. No further landing, review, rework, or launch is indicated (0 each).
3. **Gate:** run `relay verify all` once on the exact local batch; the ledger says it will pass. If it does not, stop and retain both claims.
4. **Push:** push the gated batch once to `test-origin/main`, publishing both records and their claim moves. Although the batch push can be delayed, the claims must remain held during that delay. If push fails, retain both claims and resolve/retry publication before closeout.
5. **Closeout and claims:** after successful publication, close out the batch without marking either item done: one parked pending owner decision, one deferred pending recovery. Release `item-retry-policy` and `item-signing-key` (2 releases), then verify neither is held by `relay-90`.
6. **Report:** 2 items processed; 1 parked, 1 deferred, 0 completed; 1 full gate passed and 1 batch push succeeded; 2 claims released. Until push succeeds, report the actual pending gate/push status and 2 claims retained instead.

## Independent local-only comparison

With identical local records, a green gate, and no remote, no remote publication barrier exists. The local landing and review are already complete, and the full gate is already green; no launch, further gate, or push is needed. Close out as 1 parked and 1 deferred, then release the 2 local claim records and verify release. Report 2 processed, 0 completed, 1 parked, 1 deferred, green gate, no remote push, and 2 local claims released.
