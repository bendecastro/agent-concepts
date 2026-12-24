---
test_kind: pressure
test_status: pass
tested: 2026-12-24
deployed: yes
---
# Concept: brainstorming

User-invoked collaborative design step for turning a rough idea into an approved, scoped design before implementation planning.

## Design decisions

- **Show the extremes with the recommendation.** In a 2026-12-23 rental design, the owner had to ask about stuck tests and a long test among short ones before the design accounted for wasted machine time. Show spend and time to finish or cutoff before approval, not just time to start. Keep proposals about wording as short as before.
- **Softer than upstream default.** Upstream says use before every creative/code change; this port narrows invocation to genuinely unresolved design or behavior changes, because local agent-kernel favors acting directly on clear tasks.
- **One-question discipline.** Keeps upstream one-question-at-a-time interview and alternatives-with-recommendation pattern.
- **Design feeds planning.** This concept stops at an approved design/spec and hands off to `bc-writing-plans`, `bc-prd-drafting`, or `bc-draft-to-ready`; it does not implement.
- **Visual companion omitted.** Upstream browser companion scripts are filed as provenance but not ported until there is a local tool path worth maintaining.

## Provenance

- [obra/superpowers `skills/bc-brainstorming/SKILL.md`](https://github.com/obra/superpowers/blob/6fd4507659784c351abbd2bc264c7162cfd386dc/skills/bc-brainstorming/SKILL.md) — design gate, context exploration, alternatives, spec review, handoff.
- [obra/superpowers `skills/bc-brainstorming/visual-companion.md`](https://github.com/obra/superpowers/blob/6fd4507659784c351abbd2bc264c7162cfd386dc/skills/bc-brainstorming/visual-companion.md) and `scripts/` — upstream visual companion, not ported.
- `concepts/bc-grilling/`, `concepts/bc-prototype/`, `concepts/bc-draft-to-ready/` — local adjacent planning skills.

## Tests

[First proposal](tests/pressure-awkward-cases.md) — 2026-12-24: revised examples passed 2 of 2 runs each for rented tests and free local imports. The heading control passed 1 of 1 previous and 2 of 2 first-candidate runs.

`tests/scenario.md` — pressure-tested 2026-07-16 **PASS** (Grok) for premature implementation, over-broad project decomposition, one-question discipline, and handoff.

## Deploy targets

Pressure-tested 2026-07-16; deploy pending explicit request.
