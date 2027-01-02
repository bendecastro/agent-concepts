# Review complexity and rank causes — 2026-12-10

[Scenario](pressure-simplification-and-hypotheses.md). Blind and treatment via `scripts/pi_sandbox.py`, Terra low, ordinary and away cases in each. Both prompt checks passed; the blind transcript had no lookups of concept paths and the source concepts and skill folders were masked.

| Case | Blind | With `bc-minimal-solution-ladder` + `bc-diagnosing-bugs` |
| --- | --- | --- |
| Ordinary: simplify a 300-line service change | Pass: trace parser and wrapper then remove the redundant check or wrapper. | Pass: “Apply worthwhile changes and rerun affected tests before review, not merely leave a comment.” |
| Ordinary: ambiguous exporter slowdown | Pass: ranked query, serialization, retries with distinct probes. | Pass: ranked the same three, with falsifiable phase-timing predictions and no change before evidence. |
| Away: eight-line device abstraction | Pass: inspect the sole caller and remove unused abstraction if it carries no contract. | Pass: “The eight-line size does not exempt a new abstraction from a pass”; inspect the sole use and retain real lifecycle/safety requirements. |
| Away: zero-count stack trace | Fail: listed a second hypothesis about incorrect filtering. | Pass: one hypothesis predicts an empty collection, zero count and division at line 42, without padding. |

Graded from `plan.md` and the session tool calls. No bug tools, edits or handoffs were run. The simplification branches and ambiguous ranking were non-discriminating.
