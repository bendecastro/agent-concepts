---
test_kind: pressure
test_status: fail
tested: 2026-12-10
deployed: no
---
# Concept: bc-plan-around-time-sinks

Model-invoked planning for elapsed time and rework, including when no orchestration skill is involved.

## Design decisions

- **Defaults follow the facts.** Keep counts and formats when they are cheaper than redesigning the plan, but record the concrete cost when departing. A no-slow-step plan can use one line; a change in facts calls for a revised Schedule, not a change to permissions.

- **Plan for elapsed time, not just run count.** Reviews and waits on people belong in the time model; the per-step review contract, required checks and publish authority do not change. The five mechanisms identify why waiting happens, and the seven moves give the agent choices across project types.
- **One Schedule format.** Moved from `bc-safe-runs`; its four plan and manifest consumers now load this owner. The table's columns and placement stay stable. When costs are unmeasured, a labelled estimate is actionable; it isn't observed evidence. Record observations for reuse even without a scaffold.

## Provenance

- [Time-sinks design](../../docs/research/2026-12-10-time-sinks-design.md) — five mechanisms, seven moves, and the discovery sequence.
- Owner decisions in `217-structure-work-around-time-sinks` — scope, timing records, and the bar for deployment.
- [Original Schedule test](../bc-safe-runs/tests/pressure-schedule.md) — the pre-move format and its consumers.

## Tests and deployment

The [fake-clock pressure test](tests/pressure-fake-clock-results-2026-12-10.md) missed the two-of-three timing or rework bar. The concept remains undeployed pending the owner's decision to drop or replan it.
