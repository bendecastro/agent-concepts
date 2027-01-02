---
test_kind: pressure
test_status: pass # Terra low: 2/2 dry-run regressions pass after one map-brief tune; live end-to-end council run pending; 2026-12-25 reading check: missing-companion text, rule trialled elsewhere (../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md)
tested: 2026-12-25
deployed: yes
---
# Concept: bc-council-audit-performance

Runs `bc-audit-performance` through the advisor council (`bc-council-mode` via `bc-council-chain`). One scout maps how the project runs and can be measured and what matters for its type. Advisors use the shared map and agreed journeys, workloads and targets to audit independently and cross-examine for real impact versus premature optimization. Evidence-backed agreement ranks candidates before the report, grilling and filing.

## Design decisions

- **Inherit the parent report format (2026-12-10).** Standalone HTML stays the default; the council adds agreement, disputes and roster to whatever format the parent rule selects. The parent format was tested separately; no council rerun was done for this delegation-only change.

- **Mirrors `bc-council-improve-architecture` on `bc-council-chain` (2026-12-07).** Keeps roster discovery, map sharing, citation checking, pass 2 cross-examination, fallbacks, and cleanup in `bc-council-chain`, defining only the performance map contents, candidate card fields, agreement rule, and `Source: bc-council-audit-performance`.
- **One scoped measurement brief (2026-12-08).** The parent audit owns agreement and local measurement. Scouts derive map contents from the matching type sections (or the general categories for other types), and all advisors receive the same targets, ordinary/largest workloads, and measurements or limitations. The `Lens` field uses the parent audit's category names; agreement thresholds are unchanged.
- **Cross-examination filters premature optimization (2026-12-07).** Performance audits are prone to noisy micro-optimizations; pass 2 explicitly drops candidates when code evidence shows the path is already bounded, indexed, or negligible at target scale.
- **Parent owns report, grilling, and filing contract.** Inherits the coverage table and three-stage contract, including dropping work when the largest-size baseline already meets its target, without duplicating any rules.

## Provenance

- Composes [bc-council-chain](../bc-council-chain/CONCEPT.md), [bc-audit-performance](../bc-audit-performance/CONCEPT.md), and [bc-council-mode](../bc-council-mode/CONCEPT.md).
- Modeled on [bc-council-improve-architecture](../bc-council-improve-architecture/CONCEPT.md).

## Tests

[Structured and JSON-only replay](../bc-council-mode/tests/pressure-seat-contributions-results-2026-12-12.md#structured-delivery-and-attribution-2026-12-13) checked the shared merge and chain evidence rules.

[Off-map evidence in both passes](../bc-council-chain/tests/pressure-off-map-results-2026-12-12.md): two coordinator dry runs passed on 2026-12-12. This covers the map rule, not a full live council.

[`tests/scenario.md`](tests/scenario.md) defines two dry-run pressure scenarios (C1 plan fidelity resisting skipping the shared scout map, opposing stances, and majority vote; C2 Pass 2 synthesis capping disputed candidates at Worth exploring and dropping code-refuted premature optimizations despite majority votes). On 2026-12-08 both dry runs passed on Terra low after one map-brief tune ([results](tests/results-2026-12-08.md)); the previous blind comparison is in the [2026-12-07 results](tests/results-2026-12-07.md). A live end-to-end Pi council run remains untested.

## Deploy targets

Deployed 2026-12-07 to the shared skill bus via `scripts/deploy-local-skills.py` (`~/.agents/skills/bc-council-audit-performance`, `~/.pi/agent/skills/bc-council-audit-performance`, and `~/.claude/skills/bc-council-audit-performance`).

## Standalone use

2026-12-25 · Without its companions the skill stops and names its pack. [Checks without companions](../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md).
