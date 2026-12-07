---
test_kind: pressure
test_status: not-run
tested: never
deployed: no
---
# Concept: bc-council-audit-performance

Runs `bc-audit-performance` through the advisor council (`bc-council-mode` via `bc-council-chain`): one scout maps entry points, stores, queues, lists, and guardrails; every council advisor independently audits the six performance lenses and cross-examines each other's candidates for real impact versus premature optimization; candidates are ranked by evidence-backed agreement before the report, grilling, and filing.

## Design decisions

- **Mirrors `bc-council-improve-architecture` on `bc-council-chain` (2026-12-07).** Keeps roster discovery, map sharing, citation checking, pass 2 cross-examination, fallbacks, and cleanup in `bc-council-chain`, defining only the performance map contents, candidate card fields, agreement rule, and `Source: bc-council-audit-performance`.
- **Cross-examination filters premature optimization (2026-12-07).** Performance audits are prone to noisy micro-optimizations; pass 2 explicitly drops candidates when code evidence shows the path is already bounded, indexed, or negligible at target scale.
- **Parent owns report, grilling, and filing contract.** Inherits the three-stage benchmark / `bc-optimize-code` / `bc-performance-guardrails` filing contract from `bc-audit-performance` without duplicating it.

## Provenance

- Composes [bc-council-chain](../bc-council-chain/CONCEPT.md), [bc-audit-performance](../bc-audit-performance/CONCEPT.md), and [bc-council-mode](../bc-council-mode/CONCEPT.md).
- Modeled on [bc-council-improve-architecture](../bc-council-improve-architecture/CONCEPT.md).

## Tests

[`tests/scenario.md`](tests/scenario.md) defines the dry-run pressure scenario (`plan.md` without launching live subagents, per `AGENTS.md`). Not yet run; `deployed: no` until tested.

## Deploy targets

Not deployed yet (`deployed: no` until pressure-tested). Once tested, `scripts/deploy-local-skills.py` will symlink `body/` into `~/.agents/skills/`, `~/.pi/agent/skills/`, and `~/.claude/skills/`.
