# Teach setup work-item rules that Kind: map is never built

Why: `bc-plan-to-pipeline` handles `Kind: map` items via `map-mode.md`, but `bc-setup-project`'s generated work-item rules do not yet state that `Kind: map` is worked by `bc-plan-to-pipeline` and never built, and `MIGRATIONS.md` lacks an entry for existing projects.
Done when: `concepts/bc-setup-project/body/scaffold.py` (generated `.bc-agent/AGENTS.md` work-item rules), `concepts/bc-setup-project/body/MIGRATIONS.md`, and this repo's `.bc-agent/AGENTS.md` state that `Kind: map` items are worked through `bc-plan-to-pipeline` (map mode) and never built, with unit tests verifying scaffold output and `scripts/lint.py` passing.
Stage: next
Blocked by: nothing
Kind: feature
Source: work/0-ideas.md
Planned: bc-plan-to-pipeline 2026-12-07
Dependencies: none new
Ready for agent: yes
Review: blocking finding fixed (independent reviewer on the integrated wave diff, 1 blocking: `pi_sandbox.py --fresh-home` kept the host home prefix in the prompt check, fixed with SIGTERM cleanup and stranger review-evidence saving); deferred note filed in `work/0-ideas.md`.
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (841 passed, 5 skipped) on tree ff57dac5, 2026-12-08.
Rounds: 1 blocking review
Built by: pi · anthropic/claude-opus-5-5:low
Reviewed by: pi · anthropic/claude-opus-5-5:medium

## Requirements

- Read `concepts/bc-setup-project/RELATIONSHIPS.md` first and check whether `concepts/relationships.json` needs an update or note.
- In `concepts/bc-setup-project/body/scaffold.py` (Work items section of generated `.bc-agent/AGENTS.md`) and `.bc-agent/AGENTS.md` in this repo, add a rule stating: items with `Kind: map` hold unresolved decision maps (not build work), are worked through `bc-plan-to-pipeline` (map mode), and are never moved to `work/2-active/` or claimed/built by a builder or drain even if ordered ahead of build items.
- In `concepts/bc-setup-project/body/MIGRATIONS.md`, append a migration entry (`Arrived in: unreleased`) describing the check (`grep` for `Kind: map` in `.bc-agent/AGENTS.md`) and adoption step for existing projects.

Test seam: Level 1 unit tests against `scaffold.py` generating a temporary code/hybrid project and asserting `.bc-agent/AGENTS.md` contains the `Kind: map` rule, plus `MIGRATIONS.md` presence/format check and `python3 scripts/lint.py`.

## Steps

- [x] Read `concepts/bc-setup-project/RELATIONSHIPS.md` and add the `Kind: map` non-build pickup rule to `concepts/bc-setup-project/body/scaffold.py`, `concepts/bc-setup-project/body/MIGRATIONS.md` (`Arrived in: unreleased`), and `.bc-agent/AGENTS.md` in this repository.
  Done when: fresh scaffolded `.bc-agent/AGENTS.md` files, `.bc-agent/AGENTS.md`, and `MIGRATIONS.md` document the `Kind: map` rule and migration check cleanly.
  Out of scope: changing `bc-plan-to-pipeline/body/map-mode.md`, changing `work_index.py` tier/sorting rules, or migrating external repos.
- [x] Add unit assertions in `scripts/tests/` verifying generated `.bc-agent/AGENTS.md` includes the `Kind: map` rule, and run `scripts/lint.py` plus `.bc-agent/scripts/work_index.py --check`.
  Blocked by: Read `concepts/bc-setup-project/RELATIONSHIPS.md` and add the `Kind: map` non-build pickup rule to `concepts/bc-setup-project/body/scaffold.py`, `concepts/bc-setup-project/body/MIGRATIONS.md` (`Arrived in: unreleased`), and `.bc-agent/AGENTS.md` in this repository.
  Done when: targeted unit tests pass (failing before the scaffold edit and passing after) and `scripts/lint.py` exits 0.
  Out of scope: running full pressure tests for a project-template wording rule.

## Outcome

Generated `.bc-agent/AGENTS.md`, this repository's `.bc-agent/AGENTS.md` and `MIGRATIONS.md` now say a `Kind: map` item is never picked up for building; a scaffold unit test covers it.
