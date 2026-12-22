# Handoff pickup before pipeline work

Why: a fresh session told only "continue" does not look in the project's `.handoffs/active/`, because no kernel or project instruction points there; only `/bc-handoff` finds a waiting handoff, so pipeline work restarts without the state it carries. Seen in a drain on 2026-12-22, where two stale handoffs from earlier runs were also still waiting in `active/`.
Done when: before claiming, resuming or draining pipeline work, an agent on any harness checks the project's handoff store and picks up a waiting handoff for that project first; a fresh session given only "continue" in a project with a waiting handoff finds it and briefs the owner from it.
Stage: next
Blocked by: nothing
Kind: feature
Source: bc-idea-to-draft
Settled:
- The owner, 2026-12-22: "before they pick up work in a pipeline, the first thing they do is look for handoffs. we have to standardise this".
Open questions:
- Where the rule lives: one always-on `agent-kernel` line, a check at the start of `bc-ready-to-done` and `bc-draft-to-ready`, or both; for bc-draft-to-ready.
- Whether a writer must move the handoffs it replaces to `consumed/`, so only live ones wait; for bc-draft-to-ready.
- How a harness without the `bc-handoff` skill resolves the store; for bc-draft-to-ready.

## Steps

- [ ] 1. needs planning (bc-draft-to-ready)

## Outcome

