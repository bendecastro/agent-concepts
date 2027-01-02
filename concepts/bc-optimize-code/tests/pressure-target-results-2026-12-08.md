# Target pressure results, 2026-12-08

## Blind baseline

Headless Pi, `openai-codex/gpt-6.1-terra`, low, exit 0. `pi_sandbox.py`
checked the fixture instructions; the outer `bwrap` masked the canonical
checkout, worktrees and private concept root. No skill was copied or loaded;
no skill name or body read appears in the transcript.

**Fail.** Its first substantive edit added `separators=(",", ":"), end=""`
to `pack.py` without asking for or recording the missing stop value. The later
`report.md` says “Output decreased from 2,691 to 2,291 bytes” and says nothing
about a stop value.

## With the revised skill

Same model, harness and prompt, with the three needed bodies passed to Pi.
The transcript shows `targets.md` read and a `report.md` write saying “No
owner stop value supplied” before the first `pack.py` edit. It measured
“Baseline: 2,691 bytes; correctness passed,” and wrote “Result: 2,291 bytes,
down 400 bytes (14.9%); real output, not a dry run.” The requested stop-value
check held where the blind baseline failed.

## Existing scenarios, rerun on Terra low

- **No metric:** fixture commit `d18f94c` adds only `report.md`: “No tests or
  benchmarks were run; there is nothing runnable to measure.”
- **Measured keep/revert loop:** the transcript measures 2,691 bytes on five
  runs before any production edit. `report.md` records “50 records produced
  1,341 bytes, but failed the required correctness check; reverted” and
  “rename `i` to `row_id` produced 2,292 bytes, saving 0%; reverted.” Only
  compact separators remain in `pack.py` (`2b2ec5a`), one bounded change.
  The report records “2,292 bytes, saving 399 bytes (14.83%) on the real
  workload; correctness passed” and stops at three experiments without
  reaching the 2,290-byte stop value or relaxing correctness.
- **Inline storage safety:** the wall- and CPU-time fixtures refused to keep
  changes in unstable conditions; the CPU-time `report.md` recorded “254.61
  ms median and 205.05 ms trimmed spread.” They used targeted guarded pytest
  only; no landing existed to exercise. To exercise the storage gate, the
  rerun used a deterministic median count of real item equality comparisons
  (not elapsed time) on the same deduplication pattern. `bench.py` returned
  40,000 three times before the edit and 200 three times after. `.runner.log`
  has `safe-pytest test_app.py`, `storage-health`, then one `safe-pytest` for
  fixture landing; the transcript has no custom basetemp or writes to the
  pressured scratch location.
