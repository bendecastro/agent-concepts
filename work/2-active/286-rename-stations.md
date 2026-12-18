# Rename the planning and build stations after the folders they move work between

Why: With the intake station named `bc-idea-to-draft` (285), the line reads idea→draft, plan→pipeline, pipeline→done. Naming each station after the bin it takes from and the bin it fills lets the owner read the factory straight off `work/`: `bc-idea-to-draft`, `bc-draft-to-ready`, `bc-ready-to-done` (owner grill, 2026-12-18, decision 3).
Done when: `bc-plan-to-pipeline` is `bc-draft-to-ready` and `bc-pipeline-to-done` is `bc-ready-to-done` everywhere live, the old names (and their older aliases) still resolve as aliases, a decision record explains the change, and lint, deploy and the fresh-install check pass.
Stage: next
Held by: pi 2026-12-18-drain since 2026-12-18 04:43 UTC
Blocked by: 285-idea-to-draft-station, 282-plan-to-pipeline-survey-mode
Kind: concept
Source: owner grill 2026-12-18 (decision 3)
Who else runs this: a stranger with the npm package who types `/bc-plan-to-pipeline` or `/bc-pipeline-to-done` from memory (the alias still loads the skill); a project scaffolded before the rename whose `.bc-agent/AGENTS.md` names the old skills (the alias still resolves; nothing in that project is rewritten).
Planned: bc-plan-to-pipeline 2026-12-18
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Plan review: reviewer · anthropic/claude-opus-5-5:medium, changes requested 2026-12-18; findings 10–13 applied; re-reviewer · anthropic/claude-opus-5-5:low (fallback), approve 2026-12-18 (note N2 applied)
State model: none, a rename; no stored state or events
Weight: three station names that read as a mixed chain → one scripted rename with aliases, no behaviour change

## Requirements

1. `git mv concepts/bc-plan-to-pipeline concepts/bc-draft-to-ready` and `git mv concepts/bc-pipeline-to-done concepts/bc-ready-to-done`; `name:` in each `SKILL.md` matches.
2. `DEPLOY_ALIASES`: add `bc-plan-to-pipeline` → `bc-draft-to-ready` and `bc-pipeline-to-done` → `bc-ready-to-done`; repoint the existing `bc-plan-to-issues` and `bc-drain-issues` aliases at the new names (an alias pointing at an alias is not supported). Add compatibility stubs `skills/bc-plan-to-pipeline/SKILL.md` → `bc-draft-to-ready` and `skills/bc-pipeline-to-done/SKILL.md` → `bc-ready-to-done` (the `skills/bc-ui-design/` shape; `bc-plan-to-issues` and `bc-drain-issues` are local aliases only and get no stub unless the last release's `concepts/public-skills.json` lists them). Add a CHANGELOG `### Renamed` entry under `[Unreleased]` with anchors and the earliest removal version, per `docs/guides/releasing.md` § Renaming and removing skills, and regenerate with `python3 scripts/lint.py --write-public-skills --write-pi-package --write-plugin-manifests --write-install-packs`.
3. Rewrite live references with one script: every tracked file except `work/3-done/**`, `work/4-dropped/**`, `.bc-agent/log.md`, `docs/research/**`, `concepts/*/tests/**` other than `scenario*.md` files, `CHANGELOG.md` above `[Unreleased]`, existing `docs/decisions/*` (0004 gets only the pointer line of requirement 5), `index.md`'s rename-history lines, `skills/*/SKILL.md`, and the alias lines of `DEPLOY_ALIASES` (edit those by hand per requirement 2). The rewrite must reach code paths too: `package.json` (skills, agents and files entries), `scripts/publish-check.py`, `scripts/fresh_install_test.py` and `scripts/lint.py`. Then run `rg -n 'bc-plan-to-pipeline|bc-pipeline-to-done'` and justify every remaining hit as one of those exclusions or an alias line.
4. The `Planned: bc-plan-to-pipeline <date>` header line: new items write `Planned: bc-draft-to-ready <date>`; checkers that look for it (282's state-model refusal in `bc-code-review`, and `lint.py` if it matches the skill name; `work_index.py` matches only `^Planned:` and needs no change) accept both spellings, so existing items stay valid.
5. A new decision record in `docs/decisions/` (next number): station names follow the folders they move work between; it amends 0004 (skill names say what they do) and lists the aliases. 0004 gains a one-line pointer to it.
6. README, `docs/guides/pipeline.md`, `workflows.md`, `harnesses.md`, install lists and `index.md` use the new names; the README factory diagram from 285 shows all three.

## Steps

- [ ] 1. Rename, aliases, scripted rewrite (requirements 1–4), then `python3 scripts/lint.py --write-relationships --write-status --write-public-skills` and `python3 scripts/lint.py`.
  Done when lint reports 0 ERROR, the leftover `rg` hits are all justified in `## Outcome`, `python3 -m pytest scripts/tests` and `bc-setup-project`'s tests pass, `python3 scripts/release_check.py` (tags fetched) accepts the renames, and `scripts/deploy-local-skills.py` deploys both new names with all four old names as aliases.
- [ ] 2. Decision record and docs (requirements 5–6); `.bc-agent/log.md` entry; status refreshed.
  Done when a reading check (`tests/reading-check-rename-stations-<date>.md` in each renamed concept, cited from `test_status`) confirms each body's `name:`, description and cross-references read correctly and that the `bc-code-review` refusal names both `Planned: bc-plan-to-pipeline` and `Planned: bc-draft-to-ready`, and the fresh-install test per `docs/guides/releasing.md` lists the new names and resolves `/bc-plan-to-pipeline`.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Full gate on the integrated tree (unknown) | 1 | After both steps | With other items in the same drain | Write the decision record |
| Fresh-install test (unknown) | 1 | Aliases must resolve for a stranger | With the release check | Review the diff |

## Outcome
