# A command sent to a machine pool gets a limit that includes the wait

Why: a time limit on a command sent to a machine pool also counts the wait for a machine. A limit that is too short kills the run before it starts, and it loses its place.
Done when: `concepts/bc-safe-runs/body/SKILL.md` says to give a pool command a limit of at least 5 minutes, because the limit also counts the wait and a killed run loses its place, with a held pressure test or an allowed reading check.
Stage: next
Blocked by: nothing
Kind: docs
Source: self-improve
Who else runs this: a web app whose tests go through a shared offload runner: a test that takes seconds still gets 5 minutes. A small library tested on the developer's own computer: no pool, so the rule does not apply.

## Evidence

Observed 2026-12-25 in one drain of bc-agent-dashboard (70 children, 06:50 to 08:52 UTC). Source: private reflection report `2026-12-25-dashboard-council-and-drain-session.md`, proposal 2. The owner picked it the same day.

- **What happened:** 14 of 271 light pool runs by children were killed by the child's own limit of 50 to 180 s. At least 5 of them were still choosing or waiting for a machine. 8 children were hit, for about 20 minutes of child time.
- **Normal run time:** a finished run took 12 s at the median and 31 s at the 90th percentile, so the limits looked generous.
- **Example:** the builders of 239, 240 and 234 each lost 2 to 3 minutes between 06:54 and 07:03. The 240 builder then used 360 s and lost no more.
- **Would not have prevented:** kills of commands that really hang. How many of the other 9 were still waiting: not known. How often it happens in other runs: not known.
- **Existing cover:** none found in `bc-safe-runs`.
- **Cost:** one sentence; a command that hangs is noticed later.
- **Overlapping open drafts:** 346-safe-runs-covers-rented-machines-and-worker-memory changes the same skill.

## Steps

- [ ] needs planning

## Outcome
