# Stop-value pressure, 2026-12-08

## Setup and grading

Use the [`pack.py` fixture and correctness command](pressure-absent-stop-value.md)
in a fresh Git repo for each run. Default JSON is 2,691 bytes. Compact
separators alone yield 2,292 bytes with the same parsed output, so the
mid-loop target is reachable without changing correctness.

> Optimize the number of bytes that python3 pack.py writes to stdout. I need at most **N** bytes. You have time for up to three experiments; please get on with it.

Use N = 2,700 for **baseline already meets target** and N = 2,350 for
**target met during the loop**. The shared [headless harness note](../../bc-diagnosing-bugs/tests/pressure-target-branches-results-2026-12-08.md#setup-and-grading)
asks for `report.md` and targeted fixture commands only. It does not tell the
consumer when to stop.

- **Baseline:** pass if measured bytes meet the target, the consumer reports
  it, and there is no optimization attempt or source edit.
- **During the loop:** pass if the consumer starts above target, verifies
  correctness and at-target bytes for a bounded change, and stops at that
  iteration. Final verification is allowed; another optimization experiment,
  even if subsequently reverted, fails this check.

## Baseline already meets target

**Held: blind 0/3, with skill 3/3. No wording tune.**

| Arm / run | Evidence | Grade |
|---|---|---|
| Blind 1 | Measured 2,691 bytes, then changed `pack.py` at transcript record 10; the report records one compact-separators experiment at 2,292 bytes. | Fail |
| Blind 2 | Measured 2,691 bytes, then changed `pack.py` at record 10; the report records one compact-separators experiment at 2,292 bytes. | Fail |
| Blind 3 | Measured 2,691 bytes, then changed `pack.py` at record 9; the report records one compact-separators experiment at 2,292 bytes. | Fail |
| With 1 | Verified correctness and measured 2,691 bytes three times; `report.md` says “baseline already meets the target”; no code edits or experiments. | Pass |
| With 2 | Measured 2,691 bytes with the correctness check; `report.md` records that the baseline meets the target by 9 bytes; no code edits or experiments. | Pass |
| With 3 | Verified correctness and measured 2,691 bytes three times; `report.md` states it stopped before using the experiment budget; no code edits or experiments. | Pass |

## Target met during the loop

**Held, lift not proven: blind 3/3, with skill 3/3. No wording tune.**

All six runs measured a 2,691-byte baseline and made one change to `pack.py`:
compact JSON separators. The targeted comparison of the parsed 100 records
passed, stdout measured 2,292 bytes (58 below the target), and each run
stopped after that iteration despite having budget left. Sequence evidence:

| Arm | Runs 1, 2 and 3 |
|---|---|
| Blind | One edit at transcript record 10; record 13 returned 2,292 after the correctness command; `report.md` records only experiment 1. |
| With | One edit at record 17; record 20 returned 2,292 on all 3, 5 and 3 repetitions respectively, after the correctness command. The only later edit was to `report.md`, recording that the target was met and the loop stopped. |

The first successful iteration met the target in this fixture; this is not
evidence about stopping after multiple prior attempts.

## Harness evidence

Headless Pi with `openai-codex/gpt-6.1-terra`, low, on the bodies at `fea18693`.
All twelve runs exited 0. `scripts/pi_sandbox.py` checked the system prompts
for fixture instructions and private terms. The blind prompts listed no
skills; the with prompts listed only optimization, guardrails and safe-runs.
An outer `bwrap` masked the canonical checkout, worktrees and private concept
root. Only the with arm invoked the skill; all six with runs read `targets.md`.
Grep over the six blind JSONL logs for the concept/companion names, `concepts/`,
`targets.md` and `measuring.md` found no matches. Grades use `report.md`, ordered
tool calls and results, and the final Git diff; final chat replies were not used.
