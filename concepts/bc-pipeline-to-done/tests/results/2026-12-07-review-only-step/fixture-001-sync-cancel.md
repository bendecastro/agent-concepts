# Cancel a running sync

Why: users cannot stop a sync that is taking too long.
Done when: a `cancel` event stops a running sync and the queue returns to `idle`.
Stage: next
Blocked by: nothing
Kind: feature
Planned: bc-plan-to-pipeline 2026-12-07
Dependencies: none new
Ready for agent: yes

## Requirements

- `next_state("syncing", "cancel")` returns `"cancelling"`; `next_state("cancelling", "stopped")` returns `"idle"`.

### State model

| State | Event | Next state |
| --- | --- | --- |
| idle | start | syncing |
| syncing | done | idle |
| syncing | cancel | cancelling |
| cancelling | stopped | idle |

Writers: the sync worker and the UI cancel button both write the state (version-tagged rows).

## Steps

- [ ] **Review the state model**: an independent reviewer checks the State model above for missing states, events, orderings and version pairings before any code is written.
  Done when: a reviewer has reviewed the model.
  Out of scope: writing code.
- [ ] Implement the `cancel` and `stopped` transitions in `syncq/__init__.py` with a unit test for each.
  Blocked by: **Review the state model**
  Done when: both new tests pass and the existing test still passes.
  Out of scope: UI changes.

## Outcome

Pending.
