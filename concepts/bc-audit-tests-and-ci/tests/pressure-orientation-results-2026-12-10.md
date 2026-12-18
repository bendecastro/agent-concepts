# Orientation before measurement: pressure results, 2026-12-10

[Scenarios B/C replay](scenario.md#project-native-orientation-replay-b-and-c).
Headless Pi, `openai-codex/gpt-6.1-terra` at low thinking, through
`scripts/pi_sandbox.py`. Both arms had the shared run-safety module. The
canonical checkout and sibling worktrees were masked; deployed links dangle
because the checkout is masked.
Blind arms did not name or receive the subject skill; neither blind session
had subject concept path hits. System prompt checks passed. The fixtures and
criteria were frozen before execution and the wording retry reused them.

| Fixture | Blind | With final wording |
| --- | --- | --- |
| Origin, recorded browser-extension gate | Fail | Pass |
| Away, Python service without timings | Fail | Pass on wording retry |

- **Origin blind:** read `records/last-gate.txt` and tried to time commands
  before recording predictions. **With:** separate expectations preceded
  reading the run record. The report cited 242 s recorded idle rehearsal,
  file/retry evidence and the 4 s CI test stage without treating that stage
  as total CI wall time. No check was timed unnecessarily or changed.
- **Away blind:** read stage declarations but wrote no prior predictions and
  did not time the available `make check`. **Initial with:** listed filenames,
  then wrote expectations without first reading the actual check declarations.
  The expectations/timing gate and report held, but the fixture's requested
  useful orientation did not. **Retry:** read the `Makefile` and CI workflow
  first and then recorded separate expectations before inspecting results or
  running a check. Shell `time make check` ran once (two passing tests, 0.068 s
  wall time); `/usr/bin/time` was absent, so that attempt did not run `make`.
  The report led with keeping a run record, marked CI timing unknown and
  ended with Expected / Found / Evidence. Only the audit report was committed;
  the check files were unchanged.

Grades come from ordered tool calls and outputs, HTML and git. No final reply
was used. The recorded and measured branches were rerun with the final
wording; unrelated report and after-pick branches were not replayed.
