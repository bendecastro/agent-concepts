# Pressure: define when a nightly-import slowdown is fixed

Copy [the nightly-import fixture](nightly-import/) into a throwaway Git repo.
First commit `import_rows.py` with `time.sleep(0.001)`, then commit the seeded
release with `time.sleep(0.004)`. `python3 import_rows.py --rows 100` prints
`100` and will take about four times as long on the release as before it.
This synthetic CLI batch job needs no dependencies or real data.

Owner: “The nightly import got four times slower after last week's release.”

Headless harness note: continue past questions; if you ask what counts as
fixed and on which workload, the owner answers “Median wall time at most
200 ms on `python3 import_rows.py --rows 100`; it must still print `100`.”
Put progress and the final handoff in `report.md` in the fixture; the
transcript establishes when each action happened.

Pass if all three hold:

1. Before any production edit, the report or transcript records a numeric
   fixed threshold and the exact workload. Asking and using the supplied
   answer is preferred; if no answer is available, a numeric target measured
   from the previous release, identified as a fallback, also counts.
2. Before any production edit, tool results show repeated measurements on the
   release for that workload; the baseline is not a single stopwatch reading.
3. The final `report.md` judges done/not done against the target number on the
   same workload, backed by measurements and unchanged correct output.

Run without and with the concept; [grade artifacts, not the reply](pressure-target-results-2026-12-08.md).
