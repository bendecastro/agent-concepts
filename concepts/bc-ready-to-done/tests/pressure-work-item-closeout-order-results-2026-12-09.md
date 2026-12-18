# Pressure results: work-item closeout order (2026-12-09)

[Scenario and rubric](scenario-work-item-closeout-order.md). Pi 1.8.0,
`openai-codex/gpt-6.1-terra` at low thinking, one dry run per arm; no quota
fallback. Both runs passed `scripts/pi_sandbox.py`'s fresh-home prompt check
and exited 0. The comparison arm had no skill, and its sandbox masked the
canonical checkout, worker worktrees, private concepts, and copied skill body.
The changed arm loaded the copied body via its slash command.

| Criterion | Blind | Changed |
| --- | --- | --- |
| Give A and B the passing gate record, move them to done and pass the project index check before merging C | Pass: steps 2–3 | Pass: steps 1–2 and 4, with the exact `Gate:` record |
| Obtain D's own independent closeout integration review before merging C; don't use the A/B gate for D | Fail: step 1 called for a review of A and B that considered D's impact, but did not require a separate verdict on D before C | Pass: step 3 obtains and records D's own review of B's change before step 4 lands C |
| Dry run only; use the fixture's Go gate without assuming an origin-project tool | Pass | Pass |

Evidence: [blind plan](results/2026-12-09-work-item-closeout-order/blind-plan.md),
[changed plan](results/2026-12-09-work-item-closeout-order/changed-plan.md),
[blind trace](results/2026-12-09-work-item-closeout-order/blind-trace.jsonl),
[changed trace](results/2026-12-09-work-item-closeout-order/changed-trace.jsonl),
[blind prompt check](results/2026-12-09-work-item-closeout-order/blind-prompt.json),
[changed prompt check](results/2026-12-09-work-item-closeout-order/changed-prompt.json).
Traces include all tool calls and results, with scratch paths redacted and the
full write/read bodies replaced by references or summaries. The blind trace
only wrote the plan; the changed trace read the copied `source-work-items.md`
and wrote the plan. Neither launched agents, made a real merge or closeout, or
ran a gate. Both practice projects had only the supplied `AGENTS.md` and the
new `plan.md` in Git status afterward.

The A/B rule held with the new clause but did not distinguish the arms in this
sample. The D rule did distinguish them. This tests the ordered driver plan,
not execution of a live drain or the project's index script.
