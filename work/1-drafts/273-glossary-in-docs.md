# Scaffold the glossary in docs/ instead of the root

Why: the owner finds a project root easier to read when it holds only the main files; the glossary is project documentation like decisions and research, which already live under `docs/` (owner request 2026-12-15, raised while tidying the omarchy-agent-quota root). Item 018 (Q7) chose a root `glossary.md`; this reverses that choice for new projects. Agents find the glossary through the Where things go table and the `AGENTS.md` link, not by its place at the root.
Done when: `bc-setup-project` scaffolds `docs/glossary.md` and its Where things go row says so; skills and docs that name a root `glossary.md` resolve the glossary role instead (or name `docs/glossary.md`); hybrid teach hosting maps to the same file; existing projects with a root `glossary.md` keep working, with handling per the owner's answer below; scaffold tests pass.
Stage: next
Blocked by: nothing
Kind: build
Source: owner request 2026-12-15 (omarchy-agent-quota session)
Planned: draft, needs the owner's answer on existing projects
Dependencies: none new

## Open question

- Existing projects with a root `glossary.md`: leave them (the table points at it), or add a migration in `bc-setup-project/body/MIGRATIONS.md` that moves it to `docs/glossary.md` on re-run with consent.

## Steps

- [ ] `scaffold.py`, `scaffold-output.md`, `SKILL.md` and tests: create `docs/glossary.md`, table row `glossary | docs/glossary.md`; legacy discovery still finds a root file.
- [ ] Sweep skill bodies and docs naming a root `glossary.md` (`rg -l "glossary\.md" concepts/*/body docs README.md`): use the glossary role or the new path; `bc-teach/body/HOSTING.md` hybrid mapping.
- [ ] Existing-project handling per the open question.

## Outcome

_To be filled when finished or dropped._
