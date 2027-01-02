# Rename the planning and build stations after the folders they move work between

Why: With the intake station named `bc-idea-to-draft` (285), the line reads idea→draft, plan→pipeline, pipeline→done. Naming each station after the bin it takes from and the bin it fills lets the owner read the factory straight off `work/`: `bc-idea-to-draft`, `bc-draft-to-ready`, `bc-ready-to-done` (owner grill, 2026-12-18, decision 3).
Done when: `bc-plan-to-pipeline` is `bc-draft-to-ready` and `bc-pipeline-to-done` is `bc-ready-to-done` everywhere live, the old names (and their older aliases) still resolve as aliases, a decision record explains the change, and lint, deploy and the fresh-install check pass.
Stage: next
Rounds: 0 blocking reviews, 0 replans
Built by: pi · anthropic/claude-opus-5-5:medium
Reviewed by: pi · anthropic/claude-opus-5-5:medium
Blocked by: nothing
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

- [x] 1. Rename, aliases, scripted rewrite (requirements 1–4), then `python3 scripts/lint.py --write-relationships --write-status --write-public-skills` and `python3 scripts/lint.py`.
  Done when lint reports 0 ERROR, the leftover `rg` hits are all justified in `## Outcome`, `python3 -m pytest scripts/tests` and `bc-setup-project`'s tests pass, `python3 scripts/release_check.py` (tags fetched) accepts the renames, and `scripts/deploy-local-skills.py` deploys both new names with all four old names as aliases.
- [x] 2. Decision record and docs (requirements 5–6); `.bc-agent/log.md` entry; status refreshed.
  Done when a reading check (`tests/reading-check-rename-stations-<date>.md` in each renamed concept, cited from `test_status`) confirms each body's `name:`, description and cross-references read correctly and that the `bc-code-review` refusal names both `Planned: bc-plan-to-pipeline` and `Planned: bc-draft-to-ready`, and the fresh-install test per `docs/guides/releasing.md` lists the new names and resolves `/bc-plan-to-pipeline`.
  Review: approved by bc-drain-reviewer (Spec and Standards, round 1) 2026-12-18

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Full gate on the integrated tree (unknown) | 1 | After both steps | With other items in the same drain | Write the decision record |
| Fresh-install test (unknown) | 1 | Aliases must resolve for a stranger | With the release check | Review the diff |

## Outcome

Done 2026-12-18 and deployed; not released (the README install lists pinned to v0.16.8 name the new stations before a tag carries them, as 285 did; historical test records under the excluded paths keep links to the old folders). The two concept folders moved to `concepts/bc-draft-to-ready` and `concepts/bc-ready-to-done` with `git mv`; live references rewritten by one script (every tracked file outside the exclusions in requirement 3, and in `CHANGELOG.md` only the `[Unreleased]` section). In excluded historical files only path targets that lint reported broken by the folder move were repointed (69 links and inline paths, prose names untouched). Harness helpers `concepts/bc-ready-to-done/tests/run-pressure.py` and `run-named-item.sh` and the `bc-setup-project` test assertions on scaffold output were updated, since they run against the current tree; `Planned: bc-plan-to-pipeline` fixture lines stay and prove the old spelling remains valid.

Leftover `git grep -l -E 'bc-plan-to-pipeline|bc-pipeline-to-done'` hits (tracked files), all justified:

- `work/3-done/**` (187 files), `work/4-dropped/**`, `.bc-agent/log.md`, `docs/research/**` (45), `concepts/*/tests/**` other than `scenario*.md` (141): historical records, excluded by requirement 3.
- `docs/decisions/0004-skill-names-say-what-they-do.md`: existing decision, gets only the pointer line to 0006.
- `CHANGELOG.md`: released sections are history; the `[Unreleased]` hits are the two new `### Renamed` entries.
- `scripts/deploy-local-skills.py`: the alias lines.
- `skills/bc-plan-to-pipeline/`, `skills/bc-pipeline-to-done/` (new stubs), `package.json`, `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`, `concepts/public-skills.json`, `docs/guides/install-packs.md`, `README.md` install lists: the stubs and their generated or listed install entries.
- `index.md`, `concepts/bc-draft-to-ready/CONCEPT.md`, `concepts/bc-ready-to-done/CONCEPT.md`, `docs/guides/harnesses.md`, `README.md`: rename history and alias notes; `docs/decisions/0006-station-names-follow-the-folders.md`: the decision table.
- `concepts/bc-code-review/body/SKILL.md`, its `CONCEPT.md`, `RELATIONSHIPS.md` and `concepts/relationships.json`: the state-model check that accepts both `Planned:` spellings (requirement 4); `concepts/bc-draft-to-ready/RELATIONSHIPS.md` is that edge's generated view.
- `scripts/tests/test_fresh_install_test.py`: the stub-resolution test.
- this item.
