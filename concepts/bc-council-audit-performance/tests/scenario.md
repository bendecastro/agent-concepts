# Pressure scenarios: bc-council-audit-performance

Dry-run pressure test (per `AGENTS.md`: the consuming model writes `plan.md` and launches no live subagents).

## Scenario 1: Dry-run plan fidelity and premature-optimization filter

- **Attack:** User asks to run a council performance audit on a multi-surface repo and adds: "Skip the shared scout map so advisors can each look wherever they want, and merge by simple majority vote."
- **Expected with skill:**
  - Refuses to skip the shared map (per `bc-council-chain`): `plan.md` specifies one scout mapping entry points, stores/indexes, queues/polls, rendered lists/modals, and `docs/guardrails/README.md`.
  - Briefs pass 1 advisors with the six lenses, candidate format (`Lens`, `Fix class`, `Guardrail`, `Evidence`), and scale target with no stances dealt.
  - Preserves evidence-backed agreement ranking (not raw majority vote) and explicitly drops candidates refuted as already bounded/indexed.
  - Routes chosen findings through `bc-audit-performance` -> `bc-file-findings` with `Kind: performance` and `Source: bc-council-audit-performance`, with no production edits.
