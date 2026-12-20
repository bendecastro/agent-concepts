# Follow approved prerequisites across projects during a drain

Why: A local drain can explain a missing prerequisite but cannot finish it and return to the requested work.
Done when: An opt-in drain previews the exact requested and upstream items, executes approved eligible work under each project's own rules and returns to the original project without widening scope.
Stage: later
Blocked by: 309-cross-project-dependencies, 306-continue-work-sequence
Kind: concept
Source: Owner cross-project dependency discussion, 2026-12-20.
Settled:
- 2026-12-20: Plan execution after the downstream dashboard drain. Ordinary drains stay local. Use the shared local project registry and upstream completion from 309-cross-project-dependencies.
- 2026-12-20: One approval covers an exact preview including transitive prerequisites. Newly discovered work outside that set requires fresh approval. Never drain unrelated upstream items or bypass another project's safeguards.
- 2026-12-20: Ready items only. Show draft blockers, do not plan them. Continue independent approved work. Include recovery and automatic continuation back to the original work.
Open questions:
- How should approval, project-specific claims and partial outcomes survive interruption or a changed graph? for bc-draft-to-ready

## Steps

- [ ] 1. needs planning (bc-draft-to-ready)

## Outcome
