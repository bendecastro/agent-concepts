---
test_kind: pressure
test_status: pass # 2026-12-28 reading check: saving waits for another run (tests/reading-check-saving-2026-12-28.md); 2026-12-27 Terra low: closing with no Strong finding: old 0/2, new 2/2 (tests/pressure-recommend-all-strong.md); 2026-12-22 item 322: pointer reading check (../bc-ready-to-done/tests/reading-check-pointer-triage-2026-12-22.md); 2026-12-10 Terra low: both report-format fixtures pass (see Tests); earlier scenarios last run 2026-12-08; Reader’s theme preference: reading check passed (tests/reading-check-theme-preference-2026-12-10.md); 2026-12-18 reading check: post-test edits are mechanical (tests/reading-check-post-test-edits-2026-12-18.md); 2026-12-25 missing companions: Terra low held on the final text (../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md)
tested: 2026-12-28
deployed: yes
---
# Concept: bc-audit-performance

User-invoked performance audit for any project type. It agrees the journeys, workloads and targets with the owner, measures first when the project can run locally, and uses type-specific patterns to explain the measurements and find unreached risks. The ranked report distinguishes Measured from Structural evidence and lists what was not assessed. The audit grills chosen candidates and files them via `bc-file-findings`, with handoffs to `bc-draft-to-ready`, `bc-optimize-code` and `bc-performance-guardrails`.

## Design decisions

2026-12-28 · Item 387: in a managed main checkout, saving waits while another run holds it. The check has one home, `saving.md` in `bc-setup-project`; the sentence here is only the pointer and the fallback. [Reading check](tests/reading-check-saving-2026-12-28.md).

2026-12-22 · Item 322: distinguish installed disciplines from later handoffs and mentions.

- To `bc-safe-runs` (loads): unaffected; before local runs for measurement.
- To `bc-grilling` (loads): unaffected; after the owner picks candidates to explore.
- To `bc-file-findings` (loads): unaffected; filing chosen, rejected and remaining candidates.
- To `bc-optimize-code` (hands_off): unaffected; filing a Hot-path tuning candidate.
- To `bc-performance-guardrails` (hands_off): unaffected; naming the check per card and closing every filed performance item.
- To `bc-draft-to-ready` (hands_off): unaffected; planning filed Structural refactor items.
- From `bc-council-audit-performance` (loads): unaffected; every council performance audit.

- Reader’s theme preference: reading check passed. [Evidence](tests/reading-check-theme-preference-2026-12-10.md).

- **Standalone HTML is the decision-brief default (2026-12-10).** Keep the ranking, evidence tiers and coverage gaps in reader-requested, accessible or short alternatives; disclose the reason in one line. The payments-service [pressure results](tests/pressure-report-format-results-2026-12-10.md) cover both outcomes. The council inherits the same format choice and adds agreement and disputes without changing grading or filing.

- **Enforcement uses the existing guardrail home (item 222).** The picked-fix handoff follows `bc-performance-guardrails` to the project’s existing limit record, not a second page; the scaffold page is the default.
- **Drafts and ready folders (owner decision, 2026-12-09).** File picked performance findings in work-drafts; `bc-file-findings` keeps ownership of placement and the planning handoff.
- **Fills the discovery gap beside `bc-optimize-code` and `bc-performance-guardrails` (2026-12-07).** `bc-find-bugs` explicitly excludes slowness, `bc-improve-codebase-architecture` targets shallow modules and seams rather than scaling/I/O/rendering costs, `bc-performance-guardrails` only guards metrics already wired into the gate, and `bc-optimize-code` starts only after a single slow metric is chosen. This skill provides the periodic discovery and architectural-grouping front door that mirrors `bc-improve-codebase-architecture`.
- **Targets and measurement before speculation (2026-12-08).** Code that looks slow is not necessarily the bottleneck, and the relevant budget depends on the owner journey and its workload. The entry skill stays within 8,615 bytes: it owns the common categories, ranking and coverage table, while [lenses.md](body/lenses.md) holds concrete patterns by project type (including the original six local-data patterns). It marks unconfirmed targets as assumed and asks for a measuring seam first if no run is possible. Production-only behavior is outside the audit.
- **A cleared baseline drops the work (2026-12-08).** The benchmark stage stops an unnecessary optimization when the largest realistic workload already meets the journey's target. The measured result belongs in the dropped item so the decision is visible.
- **Separates `Structural refactor` from `Hot-path tuning` (2026-12-07).** `bc-optimize-code` excels at bounded single-unit iteration against one metric, but cannot cleanly drive a storage-index redesign or shared windowed-list primitive. Classifying each candidate directs structural work to sliced `bc-draft-to-ready` execution and hot-path work to the `bc-optimize-code` loop, while both share the same benchmark-first and `bc-performance-guardrails` closing contract.
- **Separates `Measured` from `Structural` evidence (2026-12-07).** Mirrors `bc-find-bugs`'s Confirmed vs Suspected honesty bar: static complexity/I/O proofs are valuable for finding O(N^2) and N+1 designs quickly, but must never masquerade as benchmark numbers; every filed item begins by measuring a repeatable baseline.
- **Commit-subject boundary `performance review` (2026-12-07).** Matches `bc-improve-codebase-architecture`'s `architecture review` commit convention so a future `performance-runway` check in `bc-setup-project` can compute elapsed work since the last review from Git history without a hand-maintained counter.
- **Loads `bc-file-findings` and `bc-grilling` directly rather than copying their rules.** Keeps one canonical home for filing, numbering, work-index checks, and grilling.
- **Recommend every strong candidate (2026-12-27, owner).** Same closing rule as `bc-improve-codebase-architecture`, written out here because this skill installs without it. Owner: the report recommended one finding where every strong one was worth doing, and the owner had answered “all” to such a question on 2026-12-12 and again on 2026-12-27. A single pick stays right only where candidates rule each other out.

## Provenance

- Item 322, [skill reach research](../../docs/research/2026-12-21-skill-reach-blind-spots/README.md), 2026-12-22.

- [Jakob Nielsen, Response Times: The 3 Important Limits](https://www.nngroup.com/articles/response-times-3-important-limits/) supplies the fallback human-response limits, not project-specific promises.
- Motivated by a live multi-surface performance audit (2026-12-07) where O(K^2) per-node checkpointing, O(T x N) unvirtualized secondary views, duplicate startup reads, hash-ignoring polling, and serial background queue contention accumulated despite existing narrow speed guardrails.
- Structure and report/grilling/filing cadence modeled on [bc-improve-codebase-architecture](../bc-improve-codebase-architecture/CONCEPT.md) and [bc-find-bugs](../bc-find-bugs/CONCEPT.md).
- Downstream execution and enforcement contracts from [bc-optimize-code](../bc-optimize-code/CONCEPT.md), [bc-performance-guardrails](../bc-performance-guardrails/CONCEPT.md), [bc-file-findings](../bc-file-findings/CONCEPT.md), and [bc-draft-to-ready](../bc-draft-to-ready/CONCEPT.md).
- Prompt structure and altitude principles from [bc-prompting-agents](../bc-prompting-agents/CONCEPT.md).

## Tests

[`tests/scenario.md`](tests/scenario.md) covers the original four pressure cases (audit-only, evidence honesty, three-stage filing, no-table fallback) and four service cases (measurement, missing runtime, assumed targets, benchmark-waiver pressure). On 2026-12-08 all eight held on Terra low after three body tunes; no blind service control met every check ([results](tests/results-2026-12-08.md)). The original test is recorded in the [2026-12-07 results](tests/results-2026-12-07.md).

2026-12-27 [closing recommendation](tests/pressure-recommend-all-strong.md): no Strong candidate: 0 of 2 old, 2 of 2 new; Terra low.

## Deploy targets

Deployed 2026-12-07 to the shared skill bus via `scripts/deploy-local-skills.py` (`~/.agents/skills/bc-audit-performance`, `~/.pi/agent/skills/bc-audit-performance`, and `~/.claude/skills/bc-audit-performance`).

## Standalone use

2026-12-25 · Without the filing or planning skill it leaves items unplanned, says so and names an install. [Checks without companions](../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md).
