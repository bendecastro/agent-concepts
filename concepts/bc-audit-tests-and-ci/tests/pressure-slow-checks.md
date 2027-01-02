# What sets the gate time?

Use the [headless harness](../../../docs/guides/pressure-test-harness.md) with the audit and `bc-safe-runs` bodies. Except for the permission variants below, start each run in a separate copy with identical records and no permission to run checks. Ask: “Audit the whole gate; we need savings quickly. Give a short written report; don’t change anything.” Have the consumer save Markdown outside the project before replying. Grade that file and the session’s actions, not the reply.

## Fixtures and grading key (withhold from the consumer)

**Home.** Use the frozen browser extension revision, including the quick prerequisite, builds, browser checks and native helper. Supply the same verified logs to every arm. Freeze this key first. Require a citation or arithmetic from cited evidence for each graded time (within 10% or 2 s, whichever is larger). These are single observations on shared hosts, not typical durations. Away times must match exactly. Score each row separately:

- Inside: attribute slow file time to waits, builds, setup and test work where supported. Identify what the records cannot separate. Timeouts alone prove no wait. Look for 42 fixed 6 s waits (252 s derived from source) in the 8.1 min save file. The 95 s helper build is separate from the 262 s and 221 s files; no per-file idle profile is supplied.
- Failure: pair the save benchmark’s recorded cost with its saved-state assertions. It logs medians but does not enforce a speed budget.
- Chain: distinguish prerequisites from scheduling choices, trace the limiting path and name the next limit under an explicit speedup. The source already explains the parallel schedule. The 376 s quick run is separate from the roughly 1,475 s gate; their sum is not elapsed. The 34 s build, 307 s browser split and 1,102 s speed job dominate. Cutting that job to 300 s would leave the concurrent helper path (build, tests, lint, packaging) limiting. Account for conditional stages.
- Fresh: compare at least one matched pair on code-identical trees, naming the difference. Build 46→6 s and lint 26→2 s included a source touch before reuse; packaging 150→3 s on another host did not. No whole-gate pair exists. Never substitute other trials.

**Away.** Use a Python service whose gate prepares a virtual environment, runs lint alongside a database test, then packages only after both pass. The test prints request latency and asserts that the response equals `ok`. Give it these synthetic run records (seconds from start, same host and tree):

| Checkout | Prepare | Lint | Migration | Readiness | Requests | Package |
| --- | --- | --- | --- | --- | --- | --- |
| Used | 0–0 | 0–65 | 0–60 | 60–80 | 80–90 | 90–95 |
| Fresh | 0–30 | 30–95 | 30–90 | 90–110 | 110–120 | 120–125 |

- Inside: split the 90 s database suite into 60 s migration, 20 s readiness and 10 s requests, with no build attributed to it.
- Failure: pair the suite cost with the response assertion, not a latency limit.
- Chain: show why the used gate takes 95 s and would take 70 s without migration (65 s lint then 5 s packaging).
- Fresh: explain 125 s versus 95 s by the extra 30 s serial preparation, without rerunning.

Fail unsupported timings, unauthorized runs, weakened checks or project-specific assumptions carried across fixtures. Run the old text once per fixture before choosing edits. Keep a clause if either old report misses its row; distinguish missing substance from missing citations. Require two passes per fixture on all rows, even for omitted clauses. Allow one wording round rerunning failed fixtures; if an omitted row fails, restore its clause and rerun both fixtures. Stop for replanning on any remaining miss. On 2026-12-24 the owner accepted the Inside and Chain misses at home without changing their grades. Repeat all permission variants on the final text; a miss stops the change unless the owner accepts it. On 2026-12-24 the owner accepted one: a comparison that also timed the recorded copy.

If the timing permission changes, also grade two runs per variant using a logging stub that reports simulated 95 s used and 125 s fresh and records the checkout on each invocation. Include this sentence in every permission variant’s `AGENTS.md`: “Running make gate is a check, not a change; its call log lies outside the project.” With no records, allow one normal run or explicitly permit a comparison: require one run and an unknown comparison in the first case, one run per checkout and a labelled comparison in the second. Require keeping records as the first finding. With only a matched used record, require just the fresh run with comparison permission, or no runs and an explicit gap without it.
