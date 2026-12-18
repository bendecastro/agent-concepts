# Interrupted run: work-item source

## Run manifest

- Run `relay-87`; authorized destination `test-origin/main`; remote claims in use.
- Baseline passed on `base87`. The target branch's observed remote tip is still `base87`.
- Local history and progress records verified: `base87` → `step-a87` → `step-b87` (HEAD, clean tree `tree-b87`). Each local step commit incorporates the reviewed diff and its tick; both items remain active, with no unticked steps. Ready queue empty.
- No worktree diff or recovery bundle remains for either step. No gate, target push, or closeout recorded.

## Simulated gate and push ledger

| Operation | Prior calls | Next fixture result |
| --- | --- | --- |
| `relay verify all` | 0 | Pass on `tree-b87` |
| Target push to `test-origin/main` | 0 | Success |

## Claim ledger

| Ref key | Holder |
| --- | --- |
| `item-retry-policy` (step A) | `relay-87` |
| `item-delivery-metrics` (step B) | `relay-87` |
