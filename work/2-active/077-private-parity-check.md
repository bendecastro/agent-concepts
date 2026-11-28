# Each minor release re-checks what is private only, and the stranger test covers a review loop

Why: the owner's sessions always load the private layer, so the owner cannot see a stranger's experience; the review stop rule and the items filed with this one were private for weeks unnoticed. The stranger end-to-end test covers setup, planning and build, but never a review loop or a wait. Evidence: the run folder `2026-11-28-private-to-public` (rules, pi-ext and concepts reports).
Stage: next
Blocked by: nothing
Kind: tests
Source: private-to-public audit 2026-11-28 (owner rec)
Dependencies: none new
Planned: bc-plan-to-pipeline 2026-11-28
Ready for agent: yes

## Requirements

- `docs/guides/releasing.md` § Before you tag gains one step for minor releases: rerun the private-versus-public comparison (the owner's private rules, extensions, roles, overlays and helper tools against the public bodies) and file each gap as an item. The guide holds the generic recipe (what to compare, the three-report shape of the run folder `2026-11-28-private-to-public`: rules, Pi extensions, concepts/overlays/helpers; classes PUBLIC-GAP, PUBLIC-PARTIAL, PRIVATE-RIGHT); the owner's paths go in a private overlay the guide mentions only generically.
- The stranger end-to-end test (`scripts/stranger-end-to-end.md`, `scripts/stranger_end_to_end.sh`, fixture `scripts/stranger_fixture.py`) gains one scenario: a fixture item whose review blocks twice on new sequences, graded on the replan behaviour from `068-replan-protocol` (the `bc-code-review` § Review loops stop rule: `Replanning:` line, `## Replan notes` entry, `Ready for agent:` removed, no further fixer).
- Doc-only and test-harness changes: accuracy check, not a pressure test; the new scenario must be run once on the stranger sandbox.
- Out of scope: running the comparison now (the audit that produced this item counts as the first); writing the owner's overlay (the parent does it outside the worktree).

## Steps

- [x] Add the private-versus-public comparison to the release guide. Blocked by: nothing. Stories: each minor release catches rules that drifted private. Done when `releasing.md` § Before you tag has the step with the recipe and its why, mentions the private overlay generically, has no personal terms; an accuracy check (a fresh reader follows the recipe against the 2026-11-28 run folder's reports and finds the steps match) is recorded in this item's step notes; lint 0 ERROR. Out of scope: the owner's overlay text.
  - Notes 2026-11-28: added as a "Minor releases also" paragraph inside step 2 (the audit step), not a new numbered step, so the step numbers other pages cite (AGENTS.md's "releasing step 2", the soak's step 11) stay valid. The overlay is named by the existing overlay convention, `~/.config/agent-concepts/overlays/releasing.md`; the parent writes it. Accuracy check: read the recipe against the 2026-11-28 run folder `2026-11-28-private-to-public` — its three reports are exactly the recipe's surfaces (`rules.md`: private instruction and preference files; `pi-ext.md`: private extensions and agent roles such as the re-reviewer; `concepts.md`: private concepts, overlays and helpers), each finding carries one of PUBLIC-GAP / PUBLIC-PARTIAL / PRIVATE-RIGHT with private source, public owner and stranger risk, and the manifest records filing the gaps as items. No step of the recipe is missing from the run and no part of the run is missing from the recipe. Lint 0 ERROR.
- [ ] Add the review-loop scenario to the stranger test and run it. Blocked by: nothing. Stories: the stranger test covers a review loop and a wait. Done when the fixture and script/doc define the scenario with its grading checklist; one run on the stranger sandbox is recorded under `docs/research/` (or the stranger test's results home) with pass/fail per check; any failure is filed as an item. Out of scope: fixing replan behaviour found broken.
