# macOS fresh-install hang leaves a log

Why: on 2026-12-07, seven gate runs (#338, #340 to #343, #346, #347) went red because the macOS `fresh-install` job ran about 15 minutes and was cancelled, against a normal 30 to 70 seconds; by the next day the job logs had expired, so the cause is unknown, and the red notifications later looked like current CI to the owner. `.github/workflows/gate.yml` sets no `timeout-minutes`, and `scripts/fresh_install_test.py` already prints each command but with no time and a 600-second per-command timeout, so a stuck step can hold the job for ten minutes before anything says so.
Done when: the `fresh-install` job has a `timeout-minutes` well above its normal run time, `scripts/fresh_install_test.py` stamps each printed command with the time and fails a command that runs past its timeout with a message naming that command, so the next hang fails fast with the step named.
Stage: next
Blocked by: nothing
Kind: tests
Source: self-improve (report on the owner's machine, 2026-12-08 agent-concepts release session, proposal 3)
Planned: bc-plan-to-pipeline 2026-12-08
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Ready for agent: yes

## Requirements

1. `timeout-minutes: 10` on the `fresh-install` job in `.github/workflows/gate.yml`.
2. In `scripts/fresh_install_test.py` (`Sandbox.run`), prefix the existing `  $ <command>` line with `HH:MM:SS`, lower the per-command timeout to 300 seconds (overridable by an environment variable), and turn `subprocess.TimeoutExpired` into `CheckFailed` naming the command and the seconds waited, with any partial output.
3. No change to what the test checks.

### Testing decisions

- Unit test (fail first): a command that sleeps past a tiny timeout (set through the environment variable) raises `CheckFailed` naming the command.
- The workflow change is checked by the next CI run on the item's commit (both fresh-install jobs green; their logs show the step lines).

### Out of scope

- Guessing the 2026-12-07 cause without a log.

## Steps

- [ ] Timestamp commands and fail timed-out commands by name in `fresh_install_test.py`, with the test, and add the job timeout in `gate.yml`.

## Outcome

