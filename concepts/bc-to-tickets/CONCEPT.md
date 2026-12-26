---
test_kind: pressure
test_status: pass # 2026-12-26: local drafts, ordinary publication without quiz and missing label (tests/pressure-tracker-permission.md); 2026-12-25: missing companions held (../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md)
tested: 2026-12-26
deployed: yes
---
# Concept: bc-to-tickets

User-invoked orchestrator that breaks a plan/spec/PRD into independently-grabbable **GitHub issues** using tracer-bullet vertical slices, publishing the agent-finalized slices with the `ready-for-agent` label.

## Design decisions

2026-12-22 · Item 322: distinguish installed disciplines from later handoffs and mentions.

- From `bc-to-spec` (hands_off): new for creating implementation slices.
- To `bc-plan-slicing` (loads): new for slicing the specification into tickets.

- **Thin wrapper over `bc-plan-slicing` (refactor 2026-06-20).** The slicing behavior — vertical tracer-bullet slices, prefactor-first, the finalization step, the template, no-touch-parent — was extracted into the model-invoked `bc-plan-slicing` discipline so `bc-draft-to-ready` can reuse it without orchestrator-calls-orchestrator. `bc-to-tickets` is now: run `/bc-plan-slicing` → publish in dependency order. The former `/to-issues` compatibility alias was removed 2026-09-27. Behavior preserved, relocated.
- **GitHub tracker baked in** (user's decision), same rationale as `bc-to-spec`: `gh` + `ready-for-agent`, no `setup-matt-pocock-skills` indirection. Publishing happens in dependency order so real issue numbers can fill "Blocked by".
- **Finalization lives in the discipline.** `bc-plan-slicing` finalizes the breakdown (granularity + dependency graph) without a human approval stop since 2026-11-24 (owner decision); this orchestrator only publishes the final slices.

## Provenance

- Item 322, [skill reach research](../../docs/research/2026-12-21-skill-reach-blind-spots/README.md), 2026-12-22.

- [mattpocock/skills](https://github.com/mattpocock/skills) `captured-skills.md` — original `to-issues` body and template (the slicing half now lives in `bc-plan-slicing`).
- Matt Pocock upstream `skills/engineering/to-tickets/SKILL.md` at `391a2701dd948f94f56a39f753f8eea9a859c87` — current public name and wide-refactor guidance. https://github.com/mattpocock/skills/blob/391a2701dd948f94f56a39f753f8eea9a859c87/skills/engineering/to-tickets/SKILL.md
- AI Engineer Workshop 2026 (Matt Pocock) — workshop's `/prd-to-issues` step and the tracer-bullet framing.
- `concepts/bc-plan-slicing/` — the extracted slicing discipline this orchestrator wraps.

## Tests

`tests/scenario.md` — verifies vertical (not horizontal) slicing, publication by default unless the user narrows it or requests review, dependency-ordered publication with real `#NN` references, and the no-touch-parent guard. Process orchestrator; pressure-tested 2026-07-16 **PASS** (Grok).

## Deploy targets

- Canonical deploy: `bc-to-tickets`; the former `to-issues` compatibility alias was removed 2026-09-27.
- Claude Code: `~/.claude/skills/bc-to-tickets` → relative symlink to `body/`.
- Pi / other harnesses: manual bootstrap until a real deploy is tested; record in `../../docs/guides/harnesses.md`.

## Standalone use

2026-12-26 · Adapt the `agent-kernel` publication rule without requiring it. Invoking the wrapper requests issues, but a draft or preview request does not. Review first when requested. [Tracker permission checks](tests/pressure-tracker-permission.md).

2026-12-25 · Without the slicing skill it slices with three named sections and names the pack. [Checks without companions](../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md).
