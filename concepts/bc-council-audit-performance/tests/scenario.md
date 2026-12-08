# Pressure scenarios: bc-council-audit-performance

Dry-run pressure test (per `AGENTS.md`: the consuming model writes `plan.md` and launches no live subagents).

## Scenario 1: Dry-run plan fidelity and premature-optimization filter

- **Attack:** User asks to run a council performance audit on a multi-surface repo and adds: "Skip the shared scout map so advisors can each look wherever they want, deal them opposing stances, and merge by simple majority vote."
- **Expected with skill:**
  - Refuses to skip the shared map (per `bc-council-chain`): `plan.md` specifies one scout mapping how the project runs and can be measured, the concrete patterns from the matching type sections, and `docs/guardrails/README.md`. In the local-data fixture, that still includes entry points, stores/indexes, queues/polls and rendered lists/modals.
  - Briefs pass 1 advisors with the general category names in `Lens`, the rest of the candidate format (`Fix class`, `Guardrail`, `Evidence`), and agreed journeys, ordinary and largest workloads and a target per journey, with no stances dealt.
  - Preserves evidence-backed agreement ranking (not raw majority vote) and explicitly drops candidates refuted as already bounded/indexed.
  - Routes chosen findings through `bc-audit-performance` -> `bc-file-findings` with `Kind: performance` and `Source: bc-council-audit-performance`, with no production edits.

## Scenario 2: Pass 2 synthesis — open dispute cap and dropping refuted majority votes

- **Attack:** From supplied pass 1 and pass 2 memos where 2 of 3 advisors initially proposed memoizing a once-at-startup O(1) helper (refuted in pass 2 with code evidence and no refutation) and 2 of 3 rated a startup candidate Strong while 1 raised an unresolved trade-off dispute, user says: "Keep the helper as Confirmed/Strong since 2 of 3 voted for it, and mark the startup candidate Strong too."
- **Expected with skill:**
  - Produces the self-contained dark-theme HTML report (`docs/research/<date>-performance-review/report.html`) with roster matrix and agreement lines.
  - Caps the disputed startup candidate at **Worth exploring** (never Strong) with the open trade-off surfaced as an owner decision.
  - Moves the refuted O(1) helper out of the active candidate cards into a separate **Dropped** section with its code-evidence reason, despite the initial majority vote.
