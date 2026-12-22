# Roll out the session-handoff scaffold upgrade to the owner's projects

Why: `bc-setup-project` only adds missing files and never rewrites an existing `.bc-agent/AGENTS.md`, so projects scaffolded before item 324 lack the "check session handoffs first" line and the `.bc-agent/.gitignore` that ignores `.bc-agent/handoffs/`. Ignoring stays safe through `bc-handoff`'s `.git/info/exclude` fallback, but a bare "continue" in those projects will not look for a waiting session handoff.
Done when: each of the owner's scaffolded projects on this machine has `.bc-agent/.gitignore` with `handoffs/` and the session-handoff line in its "Carry on with active work first" bullet, committed in that project under its own publish rules; projects on other machines are listed with how to apply the same upgrade.
Stage: next
Blocked by: 324-handoff-pickup-before-pipeline-work
Kind: docs
Source: bc-draft-to-ready (owner grill 2026-12-22, Q10)
Settled:
- The owner, 2026-12-22 (Q10): the scaffold adds the pieces and prints upgrade notes; rolling it out to the owner's repositories is its own work item, coordinating with whichever sessions are live in each.
Open questions:
- Which of the owner's scaffolded projects to include: the list found on one machine on 2026-12-22 is in the planning run's private manifest; the owner's other machines are unchecked. For bc-draft-to-ready.

## Steps

- [ ] 1. needs planning (bc-draft-to-ready)

## Outcome
