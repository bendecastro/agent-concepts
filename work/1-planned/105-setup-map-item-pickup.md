# Teach setup work-item rules that Kind: map is never built

Why: `bc-plan-to-pipeline` handles `Kind: map` items via `map-mode.md`, but `bc-setup-project`'s generated work-item rules do not yet state that `Kind: map` is worked by `bc-plan-to-pipeline` and never built, and `MIGRATIONS.md` lacks an entry for existing projects.
Done when: `concepts/bc-setup-project` (`body/SKILL.md`, scaffolded `.bc-agent/AGENTS.md` rules, and `MIGRATIONS.md`) specifies that `Kind: map` items are worked by `bc-plan-to-pipeline` and never picked up as build items, with tests verifying the scaffold output.
Stage: next
Blocked by: nothing
Kind: feature
Source: work/0-ideas.md

## Steps

- [ ] Update `concepts/bc-setup-project` work-item rules and `scaffold.py` templates so agents treat `Kind: map` as handled by `bc-plan-to-pipeline` (never built), and add a corresponding entry to `MIGRATIONS.md`.
- [ ] Add unit checks for scaffolded projects and run `scripts/lint.py`.

## Outcome

Pending.
