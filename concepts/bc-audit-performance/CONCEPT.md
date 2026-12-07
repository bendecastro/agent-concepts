---
test_kind: pressure
test_status: not-run
tested: never
deployed: no
---
# Concept: bc-audit-performance

User-invoked codebase performance review for the software factory. It audits a repository across six systemic performance lenses (cold paths, algorithmic scaling, persistence/I/O amplification, unbounded rendering, queue/event contention, and guardrail drift), presents a visual HTML report distinguishing Structural vs Hot-path fixes and Measured vs Structural evidence, grills chosen candidates, and files them via `bc-file-findings` wired to `bc-plan-to-pipeline`, `bc-optimize-code`, and `bc-performance-guardrails`.

## Design decisions

- **Fills the discovery gap beside `bc-optimize-code` and `bc-performance-guardrails` (2026-12-07).** `bc-find-bugs` explicitly excludes slowness, `bc-improve-codebase-architecture` targets shallow modules and seams rather than scaling/I/O/rendering costs, `bc-performance-guardrails` only guards metrics already wired into the gate, and `bc-optimize-code` starts only after a single slow metric is chosen. This skill provides the periodic discovery and architectural-grouping front door that mirrors `bc-improve-codebase-architecture`.
- **Six mandatory lenses instead of ad-hoc profiling (2026-12-07).** Real regressions often hide outside the obvious hot loop (unvirtualized secondary views like Trash or modals, `storage.get(null)` pulling megabytes of state, polling loops that discard content hashes, interactive reads queued behind background worker scans, or guardrail budgets quietly bumped). Naming six explicit lenses ensures audits inspect startup, storage, queues, rendering, scaling, and guardrails systematically.
- **Separates `Structural refactor` from `Hot-path tuning` (2026-12-07).** `bc-optimize-code` excels at bounded single-unit iteration against one metric, but cannot cleanly drive a storage-index redesign or shared windowed-list primitive. Classifying each candidate directs structural work to sliced `bc-plan-to-pipeline` execution and hot-path work to the `bc-optimize-code` loop, while both share the same benchmark-first and `bc-performance-guardrails` closing contract.
- **Separates `Measured` from `Structural` evidence (2026-12-07).** Mirrors `bc-find-bugs`'s Confirmed vs Suspected honesty bar: static complexity/I/O proofs are valuable for finding O(N^2) and N+1 designs quickly, but must never masquerade as benchmark numbers; every filed item begins by measuring a repeatable baseline.
- **Commit-subject boundary `performance review` (2026-12-07).** Matches `bc-improve-codebase-architecture`'s `architecture review` commit convention so a future `performance-runway` check in `bc-setup-project` can compute elapsed work since the last review from Git history without a hand-maintained counter.
- **Loads `bc-file-findings` and `bc-grilling` directly rather than copying their rules.** Keeps one canonical home for filing, numbering, work-index checks, and grilling.

## Provenance

- Motivated by a live multi-surface performance audit (2026-12-07) where O(K^2) per-node checkpointing, O(T x N) unvirtualized secondary views, duplicate startup reads, hash-ignoring polling, and serial background queue contention accumulated despite existing narrow speed guardrails.
- Structure and report/grilling/filing cadence modeled on [bc-improve-codebase-architecture](../bc-improve-codebase-architecture/CONCEPT.md) and [bc-find-bugs](../bc-find-bugs/CONCEPT.md).
- Downstream execution and enforcement contracts from [bc-optimize-code](../bc-optimize-code/CONCEPT.md), [bc-performance-guardrails](../bc-performance-guardrails/CONCEPT.md), [bc-file-findings](../bc-file-findings/CONCEPT.md), and [bc-plan-to-pipeline](../bc-plan-to-pipeline/CONCEPT.md).
- Prompt structure and altitude principles from [bc-prompting-agents](../bc-prompting-agents/CONCEPT.md).

## Tests

[`tests/scenario.md`](tests/scenario.md) defines the four pressure scenarios (audit-only gate, six-lens + modular grouping, evidence-tier & fix-class honesty, and benchmark/optimize/guardrail filing contract). Not yet run; `deployed: no` until pressure tests pass.

## Deploy targets

Not deployed yet (`deployed: no` until pressure-tested). Once tested, `scripts/deploy-local-skills.py` will symlink `body/` into `~/.agents/skills/bc-audit-performance`, `~/.pi/agent/skills/bc-audit-performance`, and `~/.claude/skills/bc-audit-performance`.
