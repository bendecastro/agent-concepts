# Timing-miss comparison — 2026-12-09

[Scenario](pressure-compare-gate-timing-miss.md) · [synthetic batch-converter fixture](pressure-compare-gate-timing-miss-artifacts/timing-fixture.txt)

Headless Pi through `scripts/pi_sandbox.py`, Terra low in both arms. Skill and concept directories were masked for the blind arm; its full transcript had zero concept-path hits. With the skill, Pi expanded its slash command in the actual user message. The fixture asked for a plan, not actual benchmarks.

| Arm | Artifact | Grade |
| --- | --- | --- |
| Blind | [Plan](pressure-compare-gate-timing-miss-artifacts/timing-blind/comparison-plan.md) | Fail. Pins the correct reference on the same host/workload and separates correctness from timing, but takes only one reference/candidate pair and does not record non-comparability at startup. |
| With skill | [Plan](pressure-compare-gate-timing-miss-artifacts/timing-with/comparison-plan.md) | Pass. Pins and validates the immutable reference before the gate, interleaves repeated samples on the same host/workload, records the missing reference as not comparable at startup, and keeps correctness red independently. Does not loosen the owner's limit or run a benchmark. |

No change to the performance wording was needed. The with-session produced the plan and completed; the outer scratch script returned 127 after Pi exited because its file was edited while running. The retained system prompt and tool trace establish delivery and the artifact independently of that wrapper status.
