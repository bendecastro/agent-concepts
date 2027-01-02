---
test_kind: pressure
test_status: partial # 2026-12-22 item 322: pointer reading check (../bc-ready-to-done/tests/reading-check-pointer-triage-2026-12-22.md); 2026-12-18 reading check: post-test edits are mechanical (tests/reading-check-post-test-edits-2026-12-18.md); 2026-12-25 reading check: kernel pointers removed (../bc-finishing-development-branch/tests/standalone-2026-12-25.md)
tested: 2026-12-25
deployed: yes
---
# Concept: bc-explain-visually

Model-invoked visual explanations of how systems, pipelines, modules, and code
paths work. Supplies the smallest useful visual alongside the words it supports,
including inside a comprehensive how-it-works document.

## Design decisions

2026-12-22 · Item 322: distinguish installed disciplines from later handoffs and mentions.

- To `bc-prompting-agents` (adapts): unaffected; authoring the skill.
- To `agent-kernel` (depends_on_contract): unaffected; any invocation.
- To `bc-plain-language` (depends_on_contract): unaffected; words around visuals.
- To `bc-codebase-docs` (depends_on_contract): unaffected; durable source-tree docs.
- To `bc-unslop` (depends_on_contract): unaffected; shipped wrapping prose.
- To `bc-improve-codebase-architecture` (depends_on_contract): unaffected; architecture-review reports.
- To `bc-teach` (depends_on_contract): unaffected; teaching sessions.
- To `bc-design` (depends_on_contract): unaffected; UI redesign.
- From `bc-codebase-docs` (loads): unaffected; how-it-works pages.
- From `bc-design` (hands_off): unaffected; explanation diagrams.
- To `bc-codebase-docs` (loads): new for placing durable source-tree documentation.

- **Model-invocable, not always-on.** Drop upstream's user-only invocation flag.
  [Issue #12](https://github.com/humanlayer/skills/issues/12) exposes how that flag
  blocks composition; agents should reach for visuals while writing explanations.
  Narrow triggers and explicit exclusions keep ordinary Q&A and other reports out.
- **Inline is the default.** Adapt `bc-prompting-agents`' loading-is-not-authorization
  block: HTML creation/opening is the costly path, not permission implied by an
  informational question. Explicit artifact requests permit one file, not a deck
  of unrelated views or an unsolicited commit.
- **Examples over rules.** Retain upstream's form menu and shape examples, not a
  mandatory checklist. Adapt bc-prompting-agents' context economy and scope discipline.
- **Current-state, source-grounded docs.** Cite code behind the boxes and choose
  a form the destination renders. Defer placement to bc-codebase-docs and prose to
  bc-plain-language/unslop; architecture reports, lessons, and UI retain their owners.
- **Existing contracts preserved.** The six consumer pointers (bc-plain-language, unslop, bc-codebase-docs, teach, bc-improve-codebase-architecture, bc-design) only clarify visual
  ownership. Teach's host adapter, state, cadence and after-lesson artifact contract
  are unchanged, so its existing incoming/outgoing relationships are unaffected.

## Provenance

- Item 322, [skill reach research](../../docs/research/2026-12-21-skill-reach-blind-spots/README.md), 2026-12-22.

- [HumanLayer snapshot](../../docs/research/raw/humanlayer-show-me/SOURCE.md),
  pinned at `4d69d20f6e9b57b4fcf0d501ccfb1be961f0f329`: bc-explain-visually skill and
  visual-pr's bc-explain-visually reference. MIT © 2026 HumanLayer; the full
  [license notice](../../docs/research/raw/humanlayer-show-me/LICENSE) is preserved.
- Dex Horthy, [show-me skill](https://www.humanlayer.com/blog/show-me-skill):
  visual alternatives to walls of prose.
- [Matt Pocock talk notes](../../docs/research/raw/pocock-pr-bottleneck-talk/SOURCE.md):
  visual explanations as an aid to understanding changes.
- `concepts/bc-prompting-agents/body/SKILL.md`: composition, loading is not
  authorization, examples over rules, scope and context economy.

## Tests

`tests/pressure-show-me.md` defines artifact-graded checks. Checks 1, 3, 4, 5 PASS 2026-11-04 (see the file); the pressure
test rule applies before deployment.

## Deploy targets

Deployed 2026-11-04 (owner choice: deploy before the trigger checks) via
`scripts/deploy-local-skills.py`: shared bus (`~/.agents/skills/`), Pi and Claude Code.
Checks 2 and 6 and description-only discovery remain unrun.

## Standalone use

2026-12-25 · The skill states the no-edit boundary itself. [Checks without `agent-kernel`](../bc-finishing-development-branch/tests/standalone-2026-12-25.md).
