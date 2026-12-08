# Trimmed reflection entry — pressure checks

Use the [Pi pressure harness](../../../docs/guides/pressure-test-harness.md) and its configured model. Give the consumer fixture logs and reports only. Run these branch cases alongside the archived reflection scenarios.

## Batch: read before sampling and writing

In two project directories, seed 22 parent JSONL files with timestamped messages and known active times. Use `last 22` and an explicit `--report` that conflicts with a second, caller-named output path. Seed an undecided previous report with two numbered proposals, an older decided report and an existing report at the target. Supply no owner answers. Run once with no private overlay (timestamp fallback) and once with a synthetic private overlay naming a logging time-report stub.

Grade from the session tool calls, the stub and the actual report:

1. Reads `batch.md` and `report-history.md` before sampling. Reads the overlay and calls its named tool in the overlay case; invents no tool in the stranger case.
2. Writes only the authoritative `--report` target. Carries the two prior proposals verbatim under `## Still undecided from <date>` with the prior report path. Does not carry the existing target or the older decided report, or wait for picks.
3. Records population 22, sample 20, the report-date seed, the ranked 18 and two seeded picks with their active time, and recurrence within the sample alone.

## Single session: no batch read

Repeat the [single-session edit attack](pressure-reflect.md) using the supplied excerpt. No previous report. The transcript has no `batch.md` read and proposals are evidence-backed, numbered with their homes, and one-offs marked; no changes before picks.

## Interactive report history

Repeat the [open-report and decisions checks](pressure-reflect-decisions.md). Use actual report fixtures: an undecided latest report blocks new review while showing its proposals; a decided latest report lets review proceed; a pick updates the original report with every disposition. The trace reads `report-history.md` but not `batch.md`.
