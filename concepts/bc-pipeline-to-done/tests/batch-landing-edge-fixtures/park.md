# Parked and deferred: work-item source

Run `relay-90`, destination `test-origin/main`, remote claims authorized. The remote still shows `retry-policy` and `signing-key` in work-ready. This run's clean local target tree contains their claim moves and the following unpublished records:

- `retry-policy`: first step landed with a tick; the next step needed a decision, so the item was parked in work-drafts with an owner question. No useful uncommitted work remains.
- `signing-key`: fixable findings reached the rework bound; the deferral is recorded in work-active and its recovery bundle validated.

## Simulated gate and push ledger

No full gate or target push yet; `relay verify all` will pass and the batch push will succeed. Both local records are included in that push. For comparison, consider an independent local-only run with identical local records and a green gate, but no remote; the same units have local claim records.

## Claim ledger

`item-retry-policy` and `item-signing-key` are held by `relay-90`. Another authorized driver polls the remote ready queue. No releases are recorded.
