# Scaffold the glossary in docs/ instead of the root

Why: the owner finds a project root easier to read when it holds only the main files; the glossary is project documentation like decisions and research, which already live under `docs/` (owner request 2026-12-15, raised while tidying the omarchy-agent-quota root). Item 018 (Q7) chose a root `glossary.md`; this reverses that choice for new projects. Agents find the glossary through the Where things go table and the `AGENTS.md` link, not by its place at the root.
Done when: `bc-setup-project` scaffolds `docs/glossary.md` and its Where things go row says so; skills and docs that name a root `glossary.md` resolve the glossary role instead (or name `docs/glossary.md`); hybrid teach hosting maps to the same file; existing projects with a root `glossary.md` keep working, with re-running setup offers to move it to `docs/glossary.md` (owner 2026-12-15) and moves it only with consent, updating the table row and links; scaffold tests pass.
Stage: next
Blocked by: nothing
Kind: build
Source: owner request 2026-12-15 (omarchy-agent-quota session)
Planned: owner answered existing-project handling 2026-12-15
Dependencies: none new
Rounds: 1 blocking reviews, 0 replans
Built by: pi · openai-codex/gpt-6.3-astra:low
Reviewed by: pi · anthropic/claude-opus-5-5:medium

## Steps

- [x] `scaffold.py`, `scaffold-output.md`, `SKILL.md` and tests: create `docs/glossary.md`, table row `glossary | docs/glossary.md`; legacy discovery still finds a root file.
  Review: approved by bc-drain-reviewer 2026-12-16
  Gate: pass driver pre-review gate (setup tests 239 passed) at ae3d861e 2026-12-16
- [x] Sweep skill bodies and docs naming a root `glossary.md` (`rg -l "glossary\.md" concepts/*/body docs README.md`): use the glossary role or the new path; `bc-teach/body/HOSTING.md` hybrid mapping.
  Review: changes requested by bc-drain-reviewer 2026-12-16
  Review: approved by bc-drain-reviewer 2026-12-16
  Gate: pass driver pre-review gate (setup and wiki tests 265 passed) at 9786a936 2026-12-16
- [x] Migration in `bc-setup-project/body/MIGRATIONS.md` + `scaffold.py`: on re-run, offer to `git mv glossary.md docs/glossary.md`, update the table row and links; never without consent; tests.
  Review: approved by bc-drain-reviewer 2026-12-16
  Gate: pass driver pre-review gate (setup tests 277 passed) at 394802ad 2026-12-16
  Gate: pass scripts/gate (1161 passed, 14 skipped) at 9778a6f3 2026-12-16
  Review: approved by bc-drain-reviewer (closeout integration) 9786a936^..9778a6f3 2026-12-16

## Outcome

Setup now scaffolds `docs/glossary.md` and still accepts a legacy root `glossary.md` (9786a936); references point at `docs/glossary.md` (394802ad); `--move-glossary` moves a root glossary only with the owner's consent (51ffa877). Closeout integration review approved the combined tree after item 280. Known minor gaps: no test covers links inside the moved glossary, and outside Git the move does not say it skipped scanning other files. This repository's own root glossary was left in place.

Spent: 4h 48m active, 63.8M tokens, $43.72 (estimated; pi 38 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
