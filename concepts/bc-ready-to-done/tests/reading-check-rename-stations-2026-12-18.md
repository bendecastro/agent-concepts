# Reading check: rename to bc-ready-to-done (2026-12-18)

Source: work item `286-rename-stations` (owner grill 2026-12-18, decision 3; [decision 0006](../../../docs/decisions/0006-station-names-follow-the-folders.md)).

Rule: the build station is `bc-ready-to-done`; it hands replans to `bc-draft-to-ready`, and its plan checks rely on `bc-code-review`'s marker check, which accepts both `Planned: bc-draft-to-ready` and `Planned: bc-plan-to-pipeline`.

Why mechanical: a rename with no behaviour change; each changed sentence is a fixed name at a fixed place, with nothing to weigh. This meets the one-sentence mechanical rule bar in [AGENTS.md](../../../AGENTS.md), Test operation.

Result: pass.

- [SKILL.md](../body/SKILL.md): `name: bc-ready-to-done` matches the folder; the description ends "Run after /bc-draft-to-ready."; the planner job and the separate planning child run `bc-draft-to-ready` replanning. [source-work-items.md](../body/source-work-items.md), [source-issues.md](../body/source-issues.md), [execute-issue.md](../body/execute-issue.md) and the [bc-drain-planner role](../body/agents/bc-drain-planner.md) use the new names; the `bc-drain-*` role names are unchanged.
- No body file in this concept names `bc-plan-to-pipeline` or `bc-pipeline-to-done`.
- [bc-code-review SKILL.md](../../bc-code-review/body/SKILL.md) § State-model marker first names both `Planned: bc-draft-to-ready` and `Planned: bc-plan-to-pipeline`, so a drain's plan check of an item planned before the rename still applies the marker check.
- The bundled publish checker path is `concepts/bc-ready-to-done/body/scripts/publish-check.py` in `scripts/publish-check.py`, `scripts/fresh_install_test.py` (`PUBLISH_SKILL`) and `package.json`; the compatibility stub [skills/bc-pipeline-to-done/SKILL.md](../../../skills/bc-pipeline-to-done/SKILL.md) loads `bc-ready-to-done`; `scripts/deploy-local-skills.py` maps `bc-pipeline-to-done` and `bc-drain-issues` to `bc-ready-to-done`.

This checks the names and pointers, not consumer behaviour, which the rename does not change.
