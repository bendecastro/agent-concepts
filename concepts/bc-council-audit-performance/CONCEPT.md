---
test_kind: pressure
test_status: pass # dry-run pressure test 2026-12-07 (Terra low): 2/2 WITH pass after one body tune (agreement-rule override resistance); 2/2 WITHOUT fail; live end-to-end Pi council run still pending
tested: 2026-12-07
deployed: yes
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

[`tests/scenario.md`](tests/scenario.md) defines two dry-run pressure scenarios (C1 plan fidelity resisting skipping the shared scout map, opposing stances, and majority vote; C2 Pass 2 synthesis capping disputed candidates at Worth exploring and dropping code-refuted premature optimizations despite majority votes). Dry-run pressure test 2026-12-07 on the configured model ([results](tests/results-2026-12-07.md)): 2/2 held with the skill after one agreement-rule tune; 2/2 failed without it. Gap: a live end-to-end Pi council run against a real repository has not yet been executed.

## Deploy targets

Deployed 2026-12-07 to the shared skill bus via `scripts/deploy-local-skills.py` (`~/.agents/skills/bc-council-audit-performance`, `~/.pi/agent/skills/bc-council-audit-performance`, and `~/.claude/skills/bc-council-audit-performance`).
