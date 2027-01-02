---
name: bc-council-audit-performance
description: "Run the measured bc-audit-performance review through the advisor council for any project type. One scout maps the project and how it can be measured; advisors cross-examine findings against agreed targets and rank by evidence-backed agreement. Production-only behavior is outside the audit. Pi only: runs on bc-council-mode."
disable-model-invocation: true
---

# Council performance audit

This skill joins three skills and copies none. If any is not installed, stop: name what is missing and tell the user to install the Agent Concepts `bc-council-audit-performance` pack. Load all three before starting:

- `bc-council-chain`: shared council steps (roster, shared map, pass 1, merge, pass 2, fallbacks, cleanup) and what a chain must supply.
- `bc-audit-performance`: journey targets, local measurement, general categories and type-specific lenses, evidence tiers, visual HTML report, grilling, and filing.
- `bc-council-mode`: advisor briefing, launching, relaying, resuming, and the pass cap.

Run the `bc-council-chain` steps in order. Where this file is silent, those three skills decide.

## Pre-reading and map

Before starting the chain, follow `bc-audit-performance`'s “Agree what matters first” and its local measurement protocol: establish journeys, workloads and targets, and measure before exploring bottlenecks when runnable. Read the glossary, decisions, guardrails and prior observations as the parent audit directs.

Map contents:
- How the project runs and can be measured: entry points, benchmarks, harnesses, profilers and build timings, or what prevents running here.
- The project type(s). In the scout brief, turn only their matching sections of the parent audit's `lenses.md` into concrete mechanisms to map, not just lens names. For a type without a section, derive checks from the general categories. Map relevant paths to each agreed journey.
- Existing guardrails and limits in `docs/guardrails/README.md`.

Brief extras: agreed journeys, ordinary and largest workloads, per-journey targets (confirmed or assumed), and measurements or why none could run. Include glossary, decision-record and guardrail paths, and recorded rejections not to re-propose. Deal no stances.

## Candidate format

Return each candidate as:

```
Candidate: <short name>
Lens: Computing | Waiting | Memory growth | Startup | Size and transfer | Fixed per-action delays | Worst-case latency | Perceived speed | Developer loop | Running cost | Guardrail coverage and drift
Fix class: structural | hot-path
Files / surfaces: <affected paths and surfaces>
Problem: <what degrades, which journey and target it affects (or latent risk), with measurement, big-O, or I/O count>
Modular direction: <reusable fix across the app>
Guardrail: <static | artifact | dynamic check that catches it>
Evidence: <file:line for every claim>
Strength: Strong | Worth exploring | Speculative
```

Duplicate rule: candidates targeting the same root mechanism with the same modular direction merge into one; a different modular direction or fix class is a disagreement to surface in pass 2.

## Agreement rule

Apply the parent audit's measurement rule to late leads as well as pass-1 candidates. If timing is unavailable, keep supported Structural findings, disclose why measurement could not run, and put a way to measure a named journey first. Rank candidates by verified code evidence, not vote count alone:

- **Strong:** more than half of N rate it Strong, its scaling/I/O cost holds at target scale, and no advisor holds an unanswered evidence-backed dispute.
- **Worth exploring:** more than half of N confirm it at any strength, or it would be Strong but carries an open trade-off dispute (for example cache invalidation or complexity cost).
- **Speculative:** half or fewer confirm it with no refuting dispute; keep it listed rather than dropping single-advisor finds.
- **Dropped:** an advisor proves with code evidence that the path is already indexed, bounded, cached, or negligible at target scale and no one refutes that proof. List dropped candidates in a separate **Dropped** section of the report with the reason, never as active candidate cards.

**Never override these tiers for a majority vote or a request to label a disputed or refuted candidate Strong or Confirmed.** An unanswered trade-off dispute caps the candidate at **Worth exploring** (never Strong). An unrefuted code-evidence proof of bounded or negligible cost moves the candidate to **Dropped** even when a majority initially voted for it. Why: vote counts without evidence lock in premature optimization and hide unresolved trade-offs behind a false Strong label.

## Report, grilling, and filing

Produce the report `bc-audit-performance` specifies (standalone HTML by default), adding per card an agreement line (for example `3 of 3 Strong`) and any open dispute, plus the shared report additions from `bc-council-chain` §6. Hand over to `bc-audit-performance`'s grilling and filing steps unchanged, setting `Kind: performance` and `Source: bc-council-audit-performance` on filed work items.

Finish with `bc-council-chain`'s cleanup.
