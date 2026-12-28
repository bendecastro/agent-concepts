# Skills that save ideas or findings wait for a running job

Why: on a project with managed coordination, five skills commit in the main checkout without checking whether another run holds it, so they can commit in the middle of its landing or final test.
Done when: each of these skills commits nothing while another run holds the project, says which run and phase it is waiting for, and keeps what it wanted to save.
Stage: next
Blocked by: nothing
Kind: concept
Source: owner
Settled:
- The skills are `bc-idea-to-draft`, `bc-file-findings`, `bc-self-improve`, and the report commits of `bc-improve-codebase-architecture` and `bc-audit-performance` (owner, 2026-12-28).
- Land it before the first project turns on `managed-v1` (owner, 2026-12-28).
Open questions:
- Do they point to `work-entry.md` in `bc-handoff`, or does one shared page hold the check? for bc-draft-to-ready
- Where does the unsaved text wait: in chat, or in a file outside the project? for bc-draft-to-ready
- Do other skills also commit in the main checkout without passing entry? for bc-draft-to-ready

## Steps

- [ ] 1. needs planning (bc-draft-to-ready)

## Notes

- Found while building 385-agents-run-the-line. Planning, draining and carry-on already check.

## Outcome
