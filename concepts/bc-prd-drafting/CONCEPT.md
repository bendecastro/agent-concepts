---
test_kind: pressure
test_status: pass # 2026-12-10 Terra low: ordinary and reversible PRD fixtures pass, including the direct pre-draft decision replay (see Tests); 2026-12-18 reading check: rename-stations edit 4a881b2e is rename-only (tests/reading-check-rename-stations-2026-12-18.md)
tested: 2026-12-18
deployed: yes
---
# Concept: bc-prd-drafting

Model-invoked discipline that drafts a PRD from the current conversation + codebase: synthesize (no interview), record the test seams and assumptions in the standard PRD template, and ask first only about an unsettled choice that changes scope, cost or acceptance. Holds the reusable *writing* behavior; it does NOT publish. The user-invoked `bc-to-spec` wraps it with GitHub publication, and `bc-draft-to-ready` carries its output straight into slicing.

## Design decisions

- **Extracted from the then-named `to-prd` (refactor 2026-06-20; renamed `bc-to-spec` 2026-07-11).** Originally the whole PRD behavior lived inside the user-invoked publication orchestrator. It was split so `bc-draft-to-ready` can reuse the drafting behavior by inlining a *model-invoked* discipline rather than calling another user-invoked orchestrator (workspace composition boundary; see `bc-prompting-agents`). The former stateful grilling wrapper was removed 2026-09-27; `bc-grilling` + `bc-domain-modeling` remain directly usable.
- **The PRD template lives here, not in the orchestrator.** The template is part of the writing behavior; the orchestrator only publishes the produced doc. One home for the template means no drift between `bc-to-spec` and `bc-draft-to-ready`.
- **No interview, by contract.** Drafting synthesizes what's known; if scope is vague it points at `/bc-grilling` + `/bc-domain-modeling`. Keeps the user/model-invoked boundary and the skill single-purpose.
- **Seam-first draft, narrow confirmation (2026-12-10).** Prefer existing, highest and fewest seams. Record them and their assumptions in the reversible draft; ask first only about an unsettled choice affecting scope, cost or acceptance. The planner uses the same boundary. The separate `bc-to-spec` publication workflow retains its own confirmation language.
- **No file paths / code in the PRD.** They go stale fast; the one exception is a prototype-derived snippet that encodes a decision more precisely than prose.

## Provenance

- [mattpocock/skills](https://github.com/mattpocock/skills) `captured-skills.md` — verbatim `to-prd` body and template; this discipline is the writing half of that skill, split out. https://github.com/mattpocock/skills/blob/main/skills/engineering/to-prd/SKILL.md
- AI Engineer Workshop 2026 (Matt Pocock) — workshop's `/write-a-prd` planning step.
- `concepts/bc-prompting-agents/body/SKILL.md` — composition boundary that motivates the split.

## Tests

[Document-default pressure results](tests/pressure-document-defaults-results-2026-12-10.md): ordinary and reversible PRD fixtures pass, including the direct pre-draft decision replay.

[`tests/accuracy-check.md`](tests/accuracy-check.md) covers synthesis, conditional seam confirmation, the template, stale specifics and the no-publish boundary. The 2026-08-21 accuracy check passed on the earlier contract.

## Deploy targets

- Claude Code: `~/.claude/skills/bc-prd-drafting` → relative symlink to `body/`.
- Pi / other harnesses: manual bootstrap until a real deploy is tested; record in `../../docs/guides/harnesses.md`.
