# Give the pressure-test harness one blocking wait

Why: Pressure-test workers polled for arm results with `sleep 240`-`290` loops: 29 calls, 4125 s of child time in the 2026-12-15 drain.
Done when: The harness offers one command that blocks until every arm's exit marker exists (with a timeout) and prints the grade inputs; `docs/guides/pressure-test-harness.md` tells workers to use it instead of sleep loops.
Stage: next
Blocked by: nothing
Kind: build
Source: self-improve, private reflection report ~/Sync/Automation-reports/agent-reflect/2026-12-15-agent-concepts-drain-release.md (proposal 2), the owner's pick 2026-12-15

## Steps

- [ ] Add the wait command and the guide line.

## Outcome
