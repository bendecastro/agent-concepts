---
name: bc-council-audit-performance
description: "Run bc-audit-performance through the advisor council: one scout maps entry points, stores, queues, lists, and guardrails; every council advisor proposes and cross-examines systemic performance candidates; candidates are ranked by evidence-backed agreement before the report, grilling, and filing. Pi only: runs on bc-council-mode."
disable-model-invocation: true
---

# Council performance audit

This skill joins three skills and copies none. Load all three before starting:

- `bc-council-chain`: shared council steps (roster, shared map, pass 1, merge, pass 2, fallbacks, cleanup) and what a chain must supply.
- `bc-audit-performance`: the six performance lenses, evidence tiers, structural vs hot-path classification, visual HTML report, grilling, and filing contract.
- `bc-council-mode`: advisor briefing, launching, relaying, resuming, and the pass cap.

Run the `bc-council-chain` steps in order. Where this file is silent, those three skills decide.

## Pre-reading and map

Pre-reading: the first step of `bc-audit-performance` — read the glossary, decision records, `docs/guardrails/README.md`, and performance lines in the ideas file.

Map contents:
- Every user-facing and background entry point (app, popups, workers, CLI, timers/alarms) and its startup read chain.
- Storage schemas, indexes, full-table or `get(null)` readers, and IPC/serialization boundaries.
- Queues, locks, event subscribers, and polling loops.
- Every rendered list, table, and modal with whether it is windowed/virtualized and what runs per row.
- Existing guardrails and limits in `docs/guardrails/README.md`.

Brief extras: the glossary, decision-record, and guardrail paths, recorded rejections not to re-propose, and the realistic scale target (for example 10x to 100x typical data). Deal no stances.

## Candidate format

Return each candidate as:

```
Candidate: <short name>
Lens: cold-path | scaling | persistence-io | rendering | contention | guardrail-drift
Fix class: structural | hot-path
Files / surfaces: <paths from the map>
Problem: <what degrades at scale, with big-O or I/O count>
Modular direction: <reusable fix across the app>
Guardrail: <static | artifact | dynamic check that catches it>
Evidence: <file:line for every claim>
Strength: Strong | Worth exploring | Speculative
```

Duplicate rule: candidates targeting the same root mechanism with the same modular direction merge into one; a different modular direction or fix class is a disagreement to surface in pass 2.

## Agreement rule

Rank candidates by verified code evidence, not vote count alone:

- **Strong:** more than half of N rate it Strong, its scaling/I/O cost holds at target scale, and no advisor holds an unanswered evidence-backed dispute.
- **Worth exploring:** more than half of N confirm it at any strength, or it would be Strong but carries an open trade-off dispute (for example cache invalidation or complexity cost).
- **Speculative:** half or fewer confirm it with no refuting dispute; keep it listed rather than dropping single-advisor finds.
- **Dropped:** an advisor proves with code evidence that the path is already indexed, bounded, cached, or negligible at target scale and no one refutes that proof. List dropped candidates in a separate **Dropped** section of the report with the reason, never as active candidate cards.

**Never override these tiers for a majority vote or a request to label a disputed or refuted candidate Strong or Confirmed.** An unanswered trade-off dispute caps the candidate at **Worth exploring** (never Strong). An unrefuted code-evidence proof of bounded or negligible cost moves the candidate to **Dropped** even when a majority initially voted for it. Why: vote counts without evidence lock in premature optimization and hide unresolved trade-offs behind a false Strong label.

## Report, grilling, and filing

Produce the HTML report `bc-audit-performance` specifies, adding per card an agreement line (for example `3 of 3 Strong`) and any open dispute, plus the roster section from `bc-council-chain`. Hand over to `bc-audit-performance`'s grilling and filing steps unchanged, setting `Kind: performance` and `Source: bc-council-audit-performance` on filed work items.

Finish with `bc-council-chain`'s cleanup.
