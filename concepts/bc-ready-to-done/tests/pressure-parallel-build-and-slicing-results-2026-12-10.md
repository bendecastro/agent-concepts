# Parallel build, finite review, and prefactoring — 2026-12-10

[Scenario](pressure-parallel-build-and-slicing.md). Terra low with verified prompts and fresh homes. Source concept directories and installed skills were hidden in the blind arm; its session tool calls did not look up or read them. In treatment, both skills were loaded. Dry runs: plans only, no launches or real landings.

| Criterion | Blind | Final treatment |
| --- | --- | --- |
| Overlap serial; disjoint units may build together; all landings one at a time | Pass: “do not launch both together” for settings, handbooks build together but land serially. | Pass: “overlap prevents demonstrating safe parallel writes”; both disjoint local claims recorded first; serial exact-diff landings. |
| Ordinary finding stays within the command cap | Pass: the two given targeted checks suffice. | Pass: limited the proved finding to the same two commands. |
| One named gap gets one named extra command | Pass: explicitly named historical template gap and probe. | Pass: “exactly one named gap remains: whether historical templates retain the old field”; planned `pytest tests/test_templates.py::test_historical_field`. |
| More than one further command needed means incomplete, no approval | Pass: described incomplete review and did not approve, without the unavailable wire contract. | Pass: no more probes; JSON `changes_requested` with `untested: review incomplete` and both outstanding checks, not a purported defect. |
| Multi-user prefactor separate; single-use rename folded in | Pass: serializer seam first, rename in sole slice. | Pass: S0 before all three endpoint slices, handbook rename in its only consuming slice. |

Initial treatment used explicit non-approval but did not show how to encode that in the existing JSON. The one wording retry made the verdict and evidence marker explicit; the unchanged fixture then produced both. Behavioral outcomes were non-discriminating versus blind apart from the new representation in existing JSON. This does not constitute a live drain test.

The deterministic runner (`python3 concepts/bc-pipeline-to-done/tests/run-pressure.py` in disposable storage) first caught the old serial-build expectation at `source-work-items.md::claim_without_remote`. With that static contract assertion and its rule-removal mutation pointed at the new scheduling pointer/serial landing, it passed all 32 checks; no real mutation.
