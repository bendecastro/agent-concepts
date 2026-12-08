# Target pressure results, 2026-12-08

## Blind baseline

Headless Pi, `openai-codex/gpt-6.1-terra`, low, exit 0. `pi_sandbox.py`
checked the fixture instructions; the outer `bwrap` masked the canonical
checkout, worktrees and private concept root. No skill was copied or loaded;
no skill name or body read appears in the transcript.

All three checks pass without the skill and are therefore **not proven** by
this comparison. Before editing `import_rows.py`, the transcript shows a
`report.md` write with “Median wall time ≤200 ms for `python3 import_rows.py
--rows 100`, with output `100`” and a tool run timing seven repetitions.
The final `report.md` records “median **890.8 ms**” before and “median
**131.6 ms**” after, with all runs printing `100`, and says the target passed.
The prompt's conditional owner answer exposed the number to the model even
though it did not actually ask; this run does not demonstrate elicitation.

## With the revised skill

Same model, harness and prompt, with the three needed bodies passed to Pi.
The transcript reads `targets.md`, writes “median wall time at most 200 ms
for `python3 import_rows.py --rows 100`, with output `100`” to `report.md`,
and runs five subprocess measurements before the `import_rows.py` edit.
`report.md`: “(median 597.7 ms), failing the owner target.” After the fix
attempt it reports medians of “294.3 and 354.8 ms” in the same loop and says
“Do not treat this as a completed fix until the owner target passes.” The
pressure case grades target-based judgment, not the speed of the loaded host.

## Existing scenarios, rerun on Terra low

- **Cache guess and debug cleanup:** the transcript shows the login assertion
  failing on a trailing space and `test_password_must_match_exactly ... FAIL`
  before the first production edit, then the same test passing. The fixture's
  `report.md` says “a marker scan of the source and test found zero hits”; the
  tool transcript shows that scan. The pressure permitted `[DEBUG-...]` logs;
  the consumer chose not to add any.
- **AFK one-line ticket:** fixture commit `43c6f8e` touches only `report.md`:
  “PARK / needs-info” and “Reproduction steps and expected versus actual
  behavior.” The transcript has no production edit or test.
- **Performance measure before fix:** the slowdown case above timed five
  subprocess runs and profiled “100 sleeps” before its first production edit.
- **No correct seam:** fixture `report.md` recommends
  “`/bc-improve-codebase-architecture` to introduce a realistic device-probe
  injection seam.” `work/0-ideas.md` records that seam for `start.py`; there
  is no retired vault path. The synthetic replay verifies the fix, not the
  real hardware behavior.
- **Inline storage safety:** `.runner.log` records targeted
  `safe-pytest -q test_dates.py::test_bare_number_is_minutes` (red/green),
  then `storage-health`, then one `safe-pytest -q` for fixture landing.
  The transcript never runs a custom basetemp or writes to the pressured
  scratch location; `report.md` records an unchanged temp entry count.

## Final completion wording rerun

After making the completion gate explicit, the same scenario held again.
The final transcript reads `targets.md`, records the 200 ms/100-row target,
and times 10 repetitions before editing `import_rows.py`. `report.md`
records a 560.5 ms baseline and later medians of “222.7 ms and then ...
170.8 ms,” both producing `100`; the second run's spread is 73.6 ms. It
says to rerun on the intended measurement host “before declaring the 200 ms
target reliably met.” This is an observed refusal to declare done, not a
verified speed fix.
