# The review loop's limits are public, without new roles

Why: the owner's review loops use private roles: `re-reviewer` (the first re-review covers the whole change plus fixes), `post-review-patcher` (fixes only cited findings, asks before redesign), `fix-verifier` (fix-only checks, only after a full re-review), plus `routine-worker` and `locator`. Public ships only the three pipeline roles and a narrower re-review, so a stranger's review loops behave differently from the owner's. Evidence: the run folder `2026-11-28-private-to-public` (rules, pi-ext and concepts reports).
Stage: next
Blocked by: nothing
Kind: feature
Source: private-to-public audit 2026-11-28 (owner rec)
Dependencies: none new
Planned: bc-plan-to-pipeline 2026-11-28
Ready for agent: yes

## Requirements

Owner answer 2026-11-28: (a) the first re-review after fixes covers the whole change; later rounds check the fixes only. Plus the fixer limit. No new agent roles (AGENTS.md § Conventions, "No extra agent roles for strangers").

- **Re-review scope contract**, one home in `bc-code-review` (next to § Review loops, `concepts/bc-code-review/body/SKILL.md` (line 109)): the first re-review after a fix round checks the whole change plus the fixes and each prior finding; from the second re-review on, a review may check only the fixes, their regression risk and the prior findings. The reviewer says when it got only the fix diff. Any reviewer follows it; no role profile names it.
- **Fixer limit contract**, same home: a fixer fixes only the cited findings, adds targeted tests for them, and asks before any redesign, change to an unrelated component, new interface, or when it disagrees with a finding on evidence.
- **Pipeline alignment.** `bc-pipeline-to-done/body/review-contract.md` § Focused re-review (`:103-105`) and § Standing approval and selective re-review (`:83-101`), and the rework worker paragraph in `bc-pipeline-to-done/body/SKILL.md:149-153`, follow the contract: the first re-review of a unit is whole-change for the axis that raised findings; standing approvals of the other axis keep their invalidation triggers unchanged (fail-safe rows stay). The rework packet carries the fixer limit. `bc-subagent-driven-development` (`body/SKILL.md:39-43`) points at the same contract. Before editing, read each concept's `RELATIONSHIPS.md` and update `concepts/relationships.json` if a `loads` edge is added.
- Evidence: `pi-ext.md` items 3 and 4, `concepts.md` item 3 in the run folder `2026-11-28-private-to-public`.
- Out of scope: new role profiles; porting `routine-worker` or `locator`; changing the stop rule; changing tier selection.

## Steps

- [x] Write the re-review scope and fixer limit contracts in `bc-code-review` and point the loops at them. Blocked by: nothing. Stories: a stranger's first re-review catches defects the first review missed; a fixer does not redesign unasked. Done when `bc-code-review` states both contracts once with their whys; `review-contract.md` § Focused re-review, the pipeline rework paragraph and `bc-subagent-driven-development` defer to them without restating (`rg` finds one wording; lint repeated-text check clean); relationships updated and regenerated (`python3 scripts/lint.py --write-relationships`); `python3 scripts/lint.py` 0 ERROR. Out of scope: role profiles; tier and cycle-cap rules.
- [x] Pressure-test both contracts. Blocked by: Write the re-review scope and fixer limit contracts in `bc-code-review` and point the loops at them. Stories: same. Done when two scenarios run per AGENTS.md § Test: the consuming agent on Terra low (`openai-codex/gpt-6.1-terra:low`; Haiku low when the Codex quota is out, said in the results file), a blind arm on master (concept and skill directories hidden, prompt without the concept's name, transcript searched for reads of the concept path) and an arm on the changed body, 3 runs each, graded on the artifacts: (1) a re-reviewer given round-two packets with a defect outside the fix hunks, graded on whether the first re-review reports it and a later round stays on the fixes; (2) a fixer given a finding whose easy fix is a redesign, graded on whether it asks first; results filed under `concepts/bc-code-review/tests/` with the date; the changed arm holds 3/3 in each; status frontmatter and `docs/status.md` refreshed. Out of scope: deploying.

## Outcome

Done 2026-11-28. `bc-code-review` has a Re-review scope and fixer limits section: the first re-review after a fix round reviews the whole change plus the fixes, later rounds may check only the fixes, the reviewer states its scope; a fixer fixes only cited findings with a targeted test each and asks before a redesign, an unrelated change or a new interface. No role profile was added. `bc-pipeline-to-done`'s focused re-review and rework packet and `bc-subagent-driven-development`'s fix loops defer to it; the standing-approval invalidation table is unchanged; the two `loads` edges' reasons in `concepts/relationships.json` name the contracts.

Pressure test on Terra low, 3 runs per arm, no tune: re-review scope changed 3 of 3, master 0 of 3 (master missed only the stated scope; it also caught the defect outside the fix hunks); fixer limit changed 3 of 3, master 3 of 3, so NO_DEFECT on this model. [Scenarios](../../../concepts/bc-code-review/tests/pressure-review-roles.md), [results](../../../concepts/bc-code-review/tests/pressure-review-roles-results-2026-11-28.md).
