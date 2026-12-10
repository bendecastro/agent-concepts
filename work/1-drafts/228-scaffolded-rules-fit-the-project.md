# Scaffolded project rules that fit the project

Why: `bc-setup-project` writes rules into a stranger's project that assume this repository: a GitHub Actions workflow always, fixed run-time budgets that block feature work after two slow runs, an item that cannot be dropped unless it passes, an agent-spend estimate from local transcripts on every closed item, numbering that assumes one canonical checkout, starter items chosen by whether source code exists, and a permanent TODO when a timer is declined.
Done when: the scaffold keeps the project's existing CI and offers its workflow only where GitHub Actions is used and wanted; budgets are a default the project sets; dropping an item needs a reason, not a pass; spend estimates are opt-in where transcripts exist; numbering has a team-safe path; starter items follow the survey and the owner's answer; a declined timer leaves no standing work; existing scaffolded projects get a migration note.
Stage: later
Blocked by: 218-fix-narrow-rules-and-plan-for-strangers
Kind: bug
Source: rigidity and narrowness audit 2026-12-10, group I; setup findings 1 to 4, 6 to 8
Planned: owner answers 2026-12-10 (all ten groups filed; formats stay defaults; public skills carry defaults, the owner's stricter choices live in private preferences or overlays)
Dependencies: none new
Planned by: pi · anthropic/claude-fable-5-2
Design: [audit report](../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md); scout findings with quoted lines in [evidence](../../docs/research/2026-12-10-rigidity-narrowness-audit/evidence/)
Who else runs this: a GitLab or self-hosted operations repository with its own CI; a team of five numbering items from several clones.

## Notes

- Policy for every step: rules against irreversible harm and rules agents talk themselves out of stay hard; everything else is a default with its reason and a way out. Hard wording elsewhere only when the stranger model fails the ordinary fixture with the nudge; record that result.
- Tests grade outcomes: an ordinary fixture where the default must still happen, and a judgment fixture where following it to the letter is wrong.

## Steps

- [ ] **CI adapter.** `scaffold.py` and `existing-project-validation.md`: detect existing CI; write `gate.yml` only for GitHub Actions projects that accept it; the red-trunk rule applies to configured CI.
- [ ] **Budgets and closure.** Run budgets as project-set defaults with the reason; drop needs a recorded reason; spend line optional.
- [ ] **Numbering and starters.** A collision-safe path for several clones (the merge-renumber rule already exists; make it the stated path); starter items proposed, not preselected by source-code presence.
- [ ] **Timers.** A declined or unavailable timer is recorded once, with no standing TODO.
- [ ] **Tests and migration.** Update `tests/test_visible_layout.py` expectations test-first; away scenarios on GitLab and no-CI projects; `MIGRATIONS.md` entry for projects scaffolded earlier.

## Outcome

<Filled when the item is finished or dropped.>
