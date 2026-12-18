# Reading check: rename to bc-draft-to-ready (2026-12-18)

Source: work item `286-rename-stations` (owner grill 2026-12-18, decision 3; [decision 0006](../../../docs/decisions/0006-station-names-follow-the-folders.md)).

Rule: the planning station is `bc-draft-to-ready`; new plans write `Planned: bc-draft-to-ready <date>`, and the state-model check accepts both that and the older `Planned: bc-plan-to-pipeline`.

Why mechanical: a rename with no behaviour change; each changed sentence is a fixed name at a fixed place, with nothing to weigh. This meets the one-sentence mechanical rule bar in [AGENTS.md](../../../AGENTS.md), Test operation.

Result: pass.

- [SKILL.md](../body/SKILL.md): `name: bc-draft-to-ready` matches the folder; the description reads correctly and points ideas at `bc-idea-to-draft`; the `Planned:` line it writes, the plan check request (step 7, naming `bc-draft-to-ready`) and the replan handoff from `bc-ready-to-done` use the new names. [map-mode.md](../body/map-mode.md) writes `Planned: bc-draft-to-ready <date>` and `Work this map with /bc-draft-to-ready`; [tracker-publication.md](../body/tracker-publication.md) recommends `/bc-ready-to-done`.
- No body file in this concept names `bc-plan-to-pipeline` or `bc-pipeline-to-done` (`git grep` over `concepts/*/body/**` finds the old names only in `bc-code-review`'s marker check).
- [bc-code-review SKILL.md](../../bc-code-review/body/SKILL.md) § State-model marker first names the request from `bc-draft-to-ready` (formerly `bc-plan-to-pipeline`) and both `Planned: bc-draft-to-ready` and `Planned: bc-plan-to-pipeline`, so items planned before the rename still get the marker check.
- The compatibility stub [skills/bc-plan-to-pipeline/SKILL.md](../../../skills/bc-plan-to-pipeline/SKILL.md) loads `bc-draft-to-ready`; `scripts/deploy-local-skills.py` maps `bc-plan-to-pipeline` and `bc-plan-to-issues` to `bc-draft-to-ready`.

This checks the names and pointers, not consumer behaviour, which the rename does not change.
