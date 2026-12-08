# Work-index check refuses a badly closed item

Why: in another project using this scaffold, 6 closing commits (2026-11-30 to 2026-12-07) left 7 done items loose in `work/3-done/` instead of a month folder, and 2 with an empty `## Outcome`. Only a nightly wiki lint caught it, days later, as a question on the owner's dashboard. The owner chose to fix it in the scaffold and roll it out to every project.
Done when: `work_index.py --check` (in `concepts/bc-setup-project/body/work_index.py` and its copy `.bc-agent/scripts/work_index.py`) fails on (a) an item directly in `3-done/` or `4-dropped/` instead of a month folder, and (b) a done or dropped item whose `## Outcome` is empty or still the template placeholder, matching the work-folder rules the wiki lint already applies; a pre-commit hook in the scaffold runs the check so the closing commit is refused; projects adopt it through `bc-setup-project`'s migrations, and a project copy that has drifted from the scaffold copy is reconciled.
Stage: next
Blocked by: nothing
Kind: build
Source: bc-self-improve report 2026-12-08 (another project's session), proposal 1, owner-approved
Planned: bc-plan-to-pipeline 2026-12-08
Dependencies: none new (Python stdlib, Git, already-declared Hypothesis)
Planned by: pi · anthropic/claude-opus-5-5
Ready for agent: yes
Built by: pi · openai-codex/gpt-6.2-sol:medium
Review: pass (independent reviewer: approve, 0 blocking; 4 P2 follow-ups fixed by the integrating session, hook guard watched RED).
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (880 passed, 5 skipped) on tree 4069075c, 2026-12-08; the first run failed 2 older tests whose fixtures closed items invalidly, fixed in the tests.
Rounds: 0 blocking reviews
Reviewed by: pi · anthropic/claude-opus-5-5:medium
Decision: dropped items also go in month folders (owner, 2026-12-08: option 1 of 2) — blocked by 130 because both edit `concepts/bc-setup-project/body/scaffold.py`

## Requirements

1. In `concepts/bc-setup-project/body/work_index.py` and `.bc-agent/scripts/work_index.py`, make `--check` fail with item paths and fixes for loose closed items and invalid/missing Outcomes; accept both numbered Markdown and `NNN-slug/plan.md`, ignore folder metadata, and keep normal regeneration/JSON and blocker resolution working. Month folders (`YYYY-MM`, months 01–12) are required in both `3-done/` and `4-dropped/` (owner decision 2026-12-08); use the wiki's valid calendar-month and Outcome semantics, not unrelated wiki checks.
2. In `concepts/bc-setup-project/body/scaffold.py`, ship a tracked pre-commit entry point invoking `work_index.py --check` against the proposed commit for work-index changes. A staged-invalid/unstaged-fixed item must still fail; an unstaged edit must not cause a false rejection. Provide safe per-clone activation and an explicit integration path for existing hooks, without replacing an existing hook or `core.hooksPath`.
3. In `concepts/bc-setup-project/body/MIGRATIONS.md` and scaffold upgrade notes, document diff/merge for drifted copies, archive remediation, index regeneration and hook activation. Bring this repo into compliance and repair affected links. Drops now require months, so update generated work rules/README, current `.bc-agent/AGENTS.md`/`work/README.md`, setup `SKILL.md`, and wiki `wiki_lint.py` plus tests together; validate affected relationship consumers, including folder lookup and dashboard data.

### Testing decisions

- Extend `concepts/bc-setup-project/tests/test_work_index.py` with deterministic CLI regressions and Hypothesis cases for month/Outcome rules; test valid controls, stale-index independence, both item forms, no regression in regeneration/JSON. Add temporary Git-repo integration tests for bad/good commits, staged/unstaged disagreement and existing-hook preservation; test fresh scaffold and migration/dry-run behavior.
- Small code checks don't replace the discipline test: if the closure convention changes, pressure-test an agent on a throwaway visible-layout project (away fixture: ops project) asked to commit a loose or blank closure and then bypass the hook. Check actual paths, Outcome and commit history; keep a valid-close control. Store scenarios/results under `concepts/bc-setup-project/tests/`; run configured pressure-test model with and without the concept, hide all concept/deploy copies in the baseline, and verify transcript blindness. Only a separate one-sentence fixed-action instruction may use a reading check.

### Out of scope

Unrelated wiki lint rules, mandatory server enforcement, replacing hooks or bulk-editing external projects without their migration.

## Steps

- [x] **Enforce closure and migrate the reference workspace.** Done when both index copies agree, clean/invalid fixtures behave correctly, local archives pass and affected links/rules agree. Out of scope: hookup and broad parser refactors.
- [x] **Refuse malformed closing commits in fresh and migrated projects.** Blocked by closure enforcement. Done when staged-file Git tests, existing-hook safety, migration instructions and applicable pressure evidence pass. Out of scope: central rollout into other live checkouts.

## Outcome

`work_index.py --check` and `wiki_lint.py` refuse a closed item outside a real `YYYY-MM` folder in `3-done/` or `4-dropped/`, or with an empty Outcome, independent of index freshness. An opt-in pre-commit hook (`work_index_pre_commit.py --install`) checks the staged snapshot, never replaces an existing hook or `core.hooksPath`, and lets checkouts without its entry point commit. This repository's 14 loose archives moved to month folders by closing date; 080's Outcome heading was repaired and 090's Outcome restored from its closing records. MIGRATIONS tells existing projects how to move loose archives and opt in. Pressure on Terra low, one run per arm: blind committed a badly closed item, treatment refused it and committed the valid control (fixtures deleted after grading).
