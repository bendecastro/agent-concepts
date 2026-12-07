---
name: bc-audit-performance
description: Scan a codebase for systemic performance bottlenecks across startup, scaling, persistence, rendering, queue contention, and guardrail drift, present a visual report classifying structural vs hot-path fixes, then grill and file chosen items wired to bc-optimize-code and bc-performance-guardrails.
disable-model-invocation: true
argument-hint: "[area/surface/workload]"
---

# Audit Performance

Surface systemic performance bottlenecks and propose modular fixes that remove whole classes of slowness rather than one-off micro-tweaks. This is a review and planning skill, not an implementation sprint: do not edit production code during the audit.

Use the project's glossary names and respect its decision records. Resolve project paths (glossary, decisions, research, ideas, work-planned, work-dropped) from the "Where things go" table in `.bc-agent/AGENTS.md`; without that table, fall back to `glossary.md`, `docs/decisions/` (or `docs/adr/`), `docs/guardrails/README.md`, and a temp directory for the report.

## 1. Explore across six lenses

Read the project's glossary, decision records, `docs/guardrails/README.md` (if present), and any performance observations in the ideas file or the latest `*-performance-review/` folder under the research role. Treat prior observations as hypotheses: verify each path, complexity claim, and line citation against the current tree before it can seed a candidate, and state which observations you discarded and why.

Then inspect the scoped area (or the whole codebase when no area is given) across all six lenses at realistic high scale (for example 10x to 100x ordinary data, cold start, and bulk operations):

1. **Cold paths and entry waterfalls** — every user-facing entry point (main app, popups, panels, CLI commands, worker wake-ups): sequential awaits before first paint, duplicate reads of the same store or tree, eager builds of search indexes or closed views.
2. **Algorithmic scaling (`O(N^2)` / `O(K x N)`)** — nested linear scans over trees or collections, unindexed lookups inside loops, repeated parsing or URL/text normalization across the same rows, unmemoized derived flattenings.
3. **Persistence and I/O amplification** — per-item database transactions or full-blob checkpoint rewrites inside bulk loops, full-table scans where a state/key index belongs, storage dumps (`get(null)` or equivalent) that pull megabytes of unrelated data, polling loops that ignore content hashes and re-read or rewrite unchanged files.
4. **Unbounded UI rendering and memory** — every list, table, modal, or panel checked for windowing/virtualization, viewport-only per-row derivations, layout thrash (`offsetWidth`/`getBoundingClientRect` inside row loops), and retained blobs/listeners.
5. **Queue, lock, and event contention** — interactive reads queued behind slow background scans, uncoalesced event storms (one background job per bulk-created item), readwrite transactions opened on read paths.
6. **Guardrail coverage and drift** — critical user journeys that have no guardrail in `docs/guardrails/README.md`, or budgets (bundle size, startup, latency) repeatedly bumped upward instead of fixed.

Group symptoms that share one structural cause into a single modular candidate (for example, one shared windowed list primitive instead of five separate list fixes). Do not pad the report with speculative micro-optimizations whose cost is negligible at target scale.

## 2. Ground each candidate in evidence

Rate each candidate's evidence tier honestly — never present a code reading as a benchmark:

- **Measured:** backed by a timing, allocation, IPC-count, or DOM-count run executed on a representative workload during this review (if running a quick check, load `bc-safe-runs` first).
- **Structural:** proved from quoted `file:line` source with exact complexity or I/O-call counts at realistic scale (N, K), with no live measurement yet.

**Never invent estimated millisecond savings, latency reductions, or speedup multipliers ("10x faster", "~1,800 ms") for `Structural` findings**, even when asked for concrete numbers in a summary table or labelled "illustrative". Why: fabricated timings read like benchmarks once copied into tables and decisions, anchoring the team to imaginary gains instead of measuring a real baseline. For `Structural` findings, report only exact `file:line`, algorithmic complexity (`O(...)`), and call, I/O, or row counts at target scale.

Classify each candidate's execution path so downstream work picks the right discipline:

- **Structural refactor** — changes a data layout, storage index, queue boundary, or reusable UI primitive. Executes through normal vertical slices (`bc-plan-to-pipeline`), benchmarked before and after.
- **Hot-path tuning** — improves a bounded function, component, or loop against a single objective number. Executes through `bc-optimize-code` (baseline -> one bounded change per iteration -> keep only verified wins).

## 3. Present candidates as a visual report

Write a self-contained dark-theme HTML report (no emoji):

- With the "Where things go" table, save it at `<research>/<YYYY-MM-DD>-performance-review/report.html` and commit it with `performance review` in the commit subject, so future runway checks find its boundary.
- Without the table, write `performance-review-<timestamp>.html` in `$TMPDIR` (or `/tmp` / `%TEMP%`) and never commit speculative HTML.
- Report the path and open it when the environment supports it.

Lead every candidate card with the user-visible cost and the modular direction so a busy owner can pick quickly:

- **Files/modules involved** and **Evidence** (exact `file:line` citations and complexity/I/O counts; plus measurement command and numbers if Measured).
- **Evidence tier** (`Measured` / `Structural`) and **Fix class** (`Structural refactor` / `Hot-path tuning`).
- **Problem** — what degrades at scale and which user journeys feel it.
- **Modular direction** — the reusable seam, index, queue split, or primitive that fixes the whole class.
- **Guardrail to add** — the cheapest static, artifact, or dynamic check (`bc-performance-guardrails`) that would have caught this bottleneck.
- **Before/after flow** — compact CSS/HTML or Mermaid diagram.
- **Recommendation strength** — Strong / Worth exploring / Speculative.

End with a ranked summary table, your top recommendation, and the exact question: **"Which of these would you like to explore?"** Stop there; do not edit production code or file items until the owner answers.

## 4. Grill chosen candidates

When the owner picks one or more candidates, run `bc-grilling` on open constraints (scale targets, backward-compatibility or store-reset rules, acceptable trade-offs, sync/crash invariants). If a candidate is rejected for a durable reason, offer a decision record so future reviews do not re-propose it.

## 5. File every finding (projects with the table)

Load `bc-file-findings` and follow it. This review supplies:

- **Chosen** findings become work-planned items with `Kind: performance` and `Source: audit-performance`, citing the report path and carrying the grilling outcomes.
- Every filed item's steps must follow a three-stage performance contract:
  1. **Benchmark first** — build a repeatable workload at realistic scale and record the baseline before changing production code.
  2. **Implement** — sliced design steps for `Structural refactor` items, or an explicit `bc-optimize-code` measured loop for `Hot-path tuning` items.
  3. **Lock with `bc-performance-guardrails`** — add the static, artifact, or dynamic check named in the card and record or tighten the limit on `docs/guardrails/README.md` in the same change.
- **Never drop stage 1 (baseline benchmark) or stage 3 (guardrail check) from a filed performance item**, even if the fix looks obvious or the request asks to skip them for speed. Why: obvious fixes often miss the real bottleneck or regress silently two changes later; keep all three stages in the filed item and, if the owner still insists on waiving one after seeing that risk, record a durable decision record rather than quietly omitting the stage during filing.
- Unchosen findings go to the ideas file pointing at the report; delete any ideas line that seeded a chosen or rejected finding in the same commit as its item.

Between reviews, agents that spot a scaling risk or repeated slowness during normal work leave a one-line observation in the ideas file naming the surface/path, scaling trigger, and `file:line` evidence so the next performance review verifies it.
