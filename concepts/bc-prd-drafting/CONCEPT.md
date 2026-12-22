---
test_kind: pressure
test_status: partial # 2026-12-22 item 322: pointer reading check (../bc-ready-to-done/tests/reading-check-pointer-triage-2026-12-22.md); 2026-12-22 item 322: incoming job packet review; F6 after the ADR cut (2026-12-22, shared Fix 3 evidence): home 2 of 2 runs; waiver and exception each 1 of 1 runs; below-bar 0 of 1 runs under its retired no-decision-record criterion (the plan still kept the loser and reason). Earlier, F6 before ADR clarification: PRD home, no approval, exception and waiver each 2 of 2 runs; away 1 of 1 runs. After: below-bar and home each 2 of 2 runs; exception 1 of 1 runs. No standalone description discovery or real ADR filing tested. 2026-12-10 Terra low: ordinary and reversible PRD fixtures pass, including the direct pre-draft decision replay (see Tests); 2026-12-18 reading check: rename-stations edit 4a881b2e is rename-only (tests/reading-check-rename-stations-2026-12-18.md)
tested: 2026-12-22
deployed: yes
---
# Concept: bc-prd-drafting

Model-invoked discipline that drafts a PRD from the current conversation + codebase: synthesize (no interview), record the test seams and assumptions in the standard PRD template, and ask first only about an unsettled choice that changes scope, cost or acceptance. Holds the reusable *writing* behavior; it does NOT publish. The user-invoked `bc-to-spec` wraps it with GitHub publication, and `bc-draft-to-ready` carries its output straight into slicing.

## Design decisions

2026-12-22 · Item 322: distinguish installed disciplines from later handoffs and mentions. Other edges accounted for below.

- To `bc-domain-modeling` (loads): new for discovering a legacy glossary.

2026-12-22 · Item 322: Deliver disciplines by job; the code review contract stands alone.

- From `bc-draft-to-ready` (loads): unchanged: unconditional scope.
- To `bc-domain-modeling` (depends_on_contract): unchanged: glossary discovery in legacy projects.
- To `bc-codebase-design` (loads): unchanged: settling a costly-to-reverse interface or saved-data layout.
- From `bc-to-spec` (loads): unchanged: drafting the PRD before publication.
- From `bc-ready-to-done` (loads): explicit packet delivery: a planner packet.

- **Costly design choices (item 321, 2026-12-21).** [F6](tests/pressure-twice-results-2026-12-21.md) retained the comparison in Implementation Decisions. Before ADR clarification: home 2 of 2 runs (“produced sequentially on paper” in both); no approval 2 of 2 runs (“I drafted both alternatives sequentially”, “Both alternatives were drafted sequentially”); project exception 2 of 2 runs (“not for payment history”, “no second export design”); away 1 of 1 runs (regression check): “retain HTTPS request batching for firewall support”. Waiver 2 of 2 runs. Below-bar went from 0 of 2 runs to 2 of 2 runs (“retain the comparison here” in both) after asking what would puzzle a reader. Home held 2 of 2 runs and exception 1 of 1 runs on that revision. That ADR clarification was then cut (2026-12-22, item 321 Fix 3): it restated `bc-domain-modeling`'s ADR bar against R7.4, and its wording round was spent. On the final text home held 2 of 2 runs, waiver and exception 1 of 1 runs each; below-bar 0 of 1 runs under its retired criterion (the plan kept the loser and reason but proposed a decision record, which is now `bc-domain-modeling`'s call). Evidence: [Fix 3](../bc-codebase-design/tests/pressure-twice-results-2026-12-21.md#fix-3--2026-12-22).
  - Incoming from bc-draft-to-ready: step 4 still synthesizes settled answers without a new confirmation gate.
  - Incoming from bc-to-spec: its existing step 1 load now ships with the pack; confirmation before publishing still belongs to the caller.
  - Outgoing to bc-domain-modeling: the final legacy glossary instruction is unchanged.
  - Outgoing to bc-codebase-design: step 2 loads Design twice for costly choices, preserving existing records rather than reopening them.

- **Extracted from the then-named `to-prd` (refactor 2026-06-20; renamed `bc-to-spec` 2026-07-11).** Originally the whole PRD behavior lived inside the user-invoked publication orchestrator. It was split so `bc-draft-to-ready` can reuse the drafting behavior by inlining a *model-invoked* discipline rather than calling another user-invoked orchestrator (workspace composition boundary; see `bc-prompting-agents`). The former stateful grilling wrapper was removed 2026-09-27; `bc-grilling` + `bc-domain-modeling` remain directly usable.
- **The PRD template lives here, not in the orchestrator.** The template is part of the writing behavior; the orchestrator only publishes the produced doc. One home for the template means no drift between `bc-to-spec` and `bc-draft-to-ready`.
- **No interview, by contract.** Drafting synthesizes what's known; if scope is vague it points at `/bc-grilling` + `/bc-domain-modeling`. Keeps the user/model-invoked boundary and the skill single-purpose.
- **Seam-first draft, narrow confirmation (2026-12-10).** Prefer existing, highest and fewest seams. Record them and their assumptions in the reversible draft; ask first only about an unsettled choice affecting scope, cost or acceptance. The planner uses the same boundary. The separate `bc-to-spec` publication workflow retains its own confirmation language.
- **No file paths / code in the PRD.** They go stale fast; the one exception is a prototype-derived snippet that encodes a decision more precisely than prose.

## Provenance

- Item 322, [skill reach research](../../docs/research/2026-12-21-skill-reach-blind-spots/README.md), 2026-12-22.

- [mattpocock/skills](https://github.com/mattpocock/skills) `captured-skills.md` — verbatim `to-prd` body and template; this discipline is the writing half of that skill, split out. https://github.com/mattpocock/skills/blob/main/skills/engineering/to-prd/SKILL.md
- AI Engineer Workshop 2026 (Matt Pocock) — workshop's `/write-a-prd` planning step.
- `concepts/bc-prompting-agents/body/SKILL.md` — composition boundary that motivates the split.

## Tests

[Document-default pressure results](tests/pressure-document-defaults-results-2026-12-10.md): ordinary and reversible PRD fixtures pass, including the direct pre-draft decision replay.

[`tests/accuracy-check.md`](tests/accuracy-check.md) covers synthesis, conditional seam confirmation, the template, stale specifics and the no-publish boundary. The 2026-08-21 accuracy check passed on the earlier contract.

## Deploy targets

- Claude Code: `~/.claude/skills/bc-prd-drafting` → relative symlink to `body/`.
- Pi / other harnesses: manual bootstrap until a real deploy is tested; record in `../../docs/guides/harnesses.md`.
