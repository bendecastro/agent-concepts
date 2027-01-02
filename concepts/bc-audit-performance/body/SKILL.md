---
name: bc-audit-performance
description: "Audit performance for any project type: agree what should be fast, measure it locally when runnable, and rank fixes against those targets. Report gaps, grill and file chosen fixes with guardrails. Production-only behavior is outside the audit."
disable-model-invocation: true
argument-hint: "[area/surface/workload]"
---

# Audit Performance

Find slowness and propose modular fixes. Do not edit production code. Use the project's glossary and decisions. Resolve roles (glossary, decisions, research, ideas, work-drafts, work-dropped) from the “Where things go” table in `.bc-agent/AGENTS.md`; without it, use `docs/glossary.md` or an existing root `glossary.md`, `docs/decisions/` (or `docs/adr/`), `docs/guardrails/README.md` and a temp directory for the report.

## Agree what matters first

Before exploring, ask in plain words: “What do you do most? What feels slow? How much data do you use on a normal day, and how much at most?” Agree three to five journeys, ordinary and largest realistic workloads, and a target per journey. Propose the targets for the owner to confirm or change; use answers already given. An area argument narrows the journeys; it never skips agreement.

A missing answer never blocks the audit. Use and state reasonable journey and workload assumptions if needed. If the owner has no target or no view, use human response-time limits (about 0.1 s feels instant, 1 s keeps the flow, 10 s loses attention); mark each unconfirmed target `assumed` and continue without asking again.

## 1. Explore: measure, then read

Find how it runs and what can time it (benchmarks, harnesses, profilers, build timings). Before timing, read only what you need to launch and time it, not code to hunt for bottlenecks. **Load `bc-safe-runs` before running anything.** Use scratch generated data, never the owner's real data; never send load to a live or third-party service. Write at most a throwaway timing script, not a harness in the repo.

When runnable, time each agreed journey at both sizes and profile the slowest to see where time, memory or calls go. Then read code to explain the measurements and find unreached risks. If the project cannot run here or measurement needs a real harness it lacks, say why, mark every finding Structural, and put **a way to measure a named journey first** in the candidate list. This comes before any proposed optimization, even if a source-level bottleneck looks obvious.

Read the glossary, decisions, `docs/guardrails/README.md` and any performance observations in ideas or the latest `*-performance-review/` research. Verify paths, complexity claims and citations against the current tree; state which observations you discarded and why.

Name the project's type(s) in the report. Load only matching sections of [lenses.md](lenses.md) for concrete patterns; derive checks from these general categories for any type without a section:

- **Computing:** algorithmic scaling and redundant work.
- **Waiting:** disk, database, network, locks and queues.
- **Memory growth:** retained state as data or uptime grows.
- **Startup:** cold entry and work before usable output.
- **Size and transfer:** payloads, artifacts and serialization.
- **Fixed per-action delays:** retries, sleeps and other constant costs.
- **Worst-case latency:** slow requests or bursts, not just averages.
- **Perceived speed:** progress and responsiveness while work runs.
- **Developer loop:** build and test time.
- **Running cost:** resources and work per unit of useful output.
- **Guardrail coverage and drift:** missing checks; budget raises in git history.

Group one cause across surfaces into one candidate (e.g. shared windowing for lists and modals, not one fix per view). Rank by journey and target miss: measured if possible, otherwise complexity and call counts at the largest size. Put findings that touch no agreed journey below the ranked ones as latent risks. Skip negligible micro-optimizations.

## 2. Ground each candidate in evidence

- **Measured:** a representative run during this review; include its workload, command and observed numbers (e.g. latency, allocations, calls or DOM count).
- **Structural:** quote exact `file:line` source and quantify complexity or call, I/O or row counts at realistic scale; not a benchmark.

**Never invent estimated milliseconds, latency reductions or speedup multipliers for Structural findings**, even as “illustrative” numbers in a summary. Why: once copied into decisions they read like real benchmarks. Use exact source and work counts instead; a delay literal is code evidence, not an observed latency.

Classify the execution path:

- **Structural refactor** — data layout, index, queue boundary or reusable UI primitive. Plan vertical slices through `bc-draft-to-ready`, benchmarked before and after.
- **Hot-path tuning** — bounded function, component or loop against one metric. Hand off to `bc-optimize-code`: baseline, one change per iteration, keep only verified wins.

## 3. Present candidates as a visual report

The owner needs a ranked, cited brief to decide what to explore. Default to standalone, self-contained HTML. Use the reader’s stated theme preference, otherwise use dark theme (no emoji).

Use another format if the reader cannot open HTML, asked for another format, or the result fits in a few lines. Say which reason applies in one line; keep the evidence and coverage gaps in the brief.

If the committed root `AGENTS.md` sets `Sequence coordination: managed-v1`, follow `saving.md` in installed `bc-setup-project` before changing the main checkout; without that page, save outside the project, never in a temp folder, and say where.

For HTML with the table, save `<research>/<YYYY-MM-DD>-performance-review/report.html` and commit with `performance review` in the subject for runway checks. Without the table, use `performance-review-<timestamp>.html` in `$TMPDIR` (or `/tmp` / `%TEMP%`); never commit speculative HTML. Report the path and open it if supported.

Record the project type(s), journeys, both workloads and per-journey targets (confirmed or `assumed`), and what ran or why it couldn't. Lead each card with the user-visible cost and modular direction:

- **Files/modules involved** and **Evidence** (exact `file:line` and work counts; plus the command and numbers if Measured).
- **Evidence tier** (`Measured` / `Structural`) and **Fix class** (`Structural refactor` / `Hot-path tuning`).
- **Problem** — what degrades, which journey feels it, and how it fares against the target.
- **Modular direction** — the reusable seam, index, queue split or primitive.
- **Guardrail to add** — the cheapest static, artifact or dynamic check (`bc-performance-guardrails`) that would catch it.
- **Before/after flow** — compact CSS/HTML or Mermaid diagram.
- **Recommendation strength** — Strong / Worth exploring / Speculative.

Include a ranked table and the recommendation: every Strong candidate, in the order to do them, each with a short reason for its place. Name the others as not recommended yet. Where two Strong candidates rule each other out, recommend one of the pair and say why; with no Strong candidate, recommend none and say so. Why: the candidates are separate pieces of work, so recommending only one makes the owner ask for the rest. End with a coverage table: one row per general category, each marked **measured**, **read only**, **not applicable** (why) or **not assessed** (why). Call out production-only behavior such as real traffic, live load and real-device testing as not assessed where relevant.

Ask exactly **“Which of these should we take on? Reply `all` for every recommended one, or name the ones you want.”** and stop until the owner picks. A request to rush into fixes or filing is not a pick. If the request picks a specific known finding, use that answer after the report.

## 4. Grill chosen candidates

Run `bc-grilling` on open constraints (scale, compatibility, store resets, trade-offs, sync or crash invariants). Use the targets and answers already agreed. If rejected for a durable reason, offer a decision record so it is not re-proposed.

## 5. File every finding (projects with the table)

Load `bc-file-findings` and follow it. If it is not installed, file by the project’s own work-item rules, leave the items unplanned, say so and tell the user to install the Agent Concepts `bc-audit-performance` pack. Chosen findings become items in work-drafts with `Kind: performance` and `Source: audit-performance`, citing the report and carrying the grilling outcomes. Every filed item embeds all three stages:

1. **Benchmark first** — build a repeatable workload and record a baseline before changing production code. If the baseline already meets the journey's target at the largest size, stop, record the measurement, and move the item to work-dropped (archive placement per the project's work-item rules) with that measurement as the reason.
2. **Implement** — sliced design steps for Structural refactor or an explicit `bc-optimize-code` measured loop for Hot-path tuning.
3. **Lock with `bc-performance-guardrails`** — add the static, artifact or dynamic check from the card and record or tighten the limit in the project’s guardrail home (default: `docs/guardrails/README.md`) in the same change.

**Never drop stage 1 or stage 3 from a filed performance item**, even for an obvious fix or a request to skip them. Why: the obvious fix can miss the bottleneck or regress silently. Keep all three at filing; any later waiver after the owner sees the risk needs a durable decision record.

Unchosen findings go to ideas pointing at the report; delete an ideas line that seeded a chosen or rejected finding in the same commit as its item. Between reviews, leave a one-line ideas observation for a scaling risk or recurring slowness, with surface, trigger and `file:line` evidence for the next review.
