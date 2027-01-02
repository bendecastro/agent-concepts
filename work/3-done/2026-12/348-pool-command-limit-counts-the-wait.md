# A command sent to a machine pool gets a limit that includes the wait

Why: a time limit on a command sent to a machine pool also counts the wait for a machine. A limit that is too short kills the run before it starts, and it loses its place.
Done when: `concepts/bc-safe-runs/body/SKILL.md` says to give a pool command a limit of at least 5 minutes, because the limit also counts the wait and a killed run loses its place, with a held pressure test or an allowed reading check.
Stage: now
Rounds: 0 blocking reviews, 0 replans
Build driver: pi · anthropic/claude-opus-5-6
Built by: pi · anthropic/claude-opus-5-6:medium
Reviewed by: pi · anthropic/claude-opus-5-6:high
Blocked by: nothing
Kind: docs
Source: self-improve
Who else runs this: a web app whose tests go through a shared offload runner: a test that takes seconds still gets 5 minutes. A small library tested on the developer's own computer: no pool, so the rule does not apply.
Planned: bc-draft-to-ready 2026-12-25
Dependencies: none new
Plan driver: pi · anthropic/claude-opus-5-6
Planned by: pi · anthropic/claude-opus-5-6:high
Weight: 14 of 271 runs killed, about 20 minutes lost in one drain → one bullet and a clause in the packet line. Rejected: working out a limit from queue length (nothing to read in most pools), a change to a pool tool (not in this repository)
State model: none, one number an agent passes with a command
Plan review: approved 2026-12-25 by reviewer (pi · anthropic/claude-opus-5-6:medium)

## Requirements

Checked at `db0612d8`: `concepts/bc-safe-runs/body/SKILL.md` names a runner that sends work elsewhere in § Test runs and § Worker memory budget, and says nothing about time limits on its commands. The runs that were killed belonged to child agents, and the skill says "Children do not load this skill on their own", so the rule must also be in § Packet line.

1. Add this bullet to § Test runs, after the ones about where tests run:

   > - Give every command you send to a shared machine pool or queue a time limit of at least 5 minutes, also when it normally takes seconds. Why: the limit also counts the wait for a machine, and a killed run loses its place.

2. In § Packet line, after "Run targeted tests only, never the full suite or gate", add:

   > ; give every command sent to a shared machine pool a time limit of at least 5 minutes, because the wait for a machine counts too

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

- [x] **A pool command gets at least 5 minutes**
  - Review: approved by bc-drain-reviewer (Spec and Standards) 2026-12-25, one combined review of the seven items
  - Blocked by: nothing.
  - Files: `concepts/bc-safe-runs/body/SKILL.md`, its `CONCEPT.md`, new `tests/reading-check-pool-time-limit-<date>.md`, `docs/status.md` (generated), `CHANGELOG.md`, `.bc-agent/log.md`.
  - **Reading check, no pressure test.** The rule is one fixed action at a named moment with a fixed number and nothing to weigh, as `AGENTS.md` § Test requires. Work through: a 12-second test sent to a pool (5 minutes); a 20-minute build sent to a pool (more than 5 minutes, started in the background as § Long waits says); the same test run on this computer (no rule); a child that got only the packet line (5 minutes).
  - Account for every edge in `RELATIONSHIPS.md`. Decided now: the one-line fallback `Load `bc-safe-runs`. Else: …` in 15 bodies stays as it is. It covers only test storage and suite safety when this skill is missing, and a missed time limit costs a rerun, not safety. Record that reason in `CONCEPT.md`.
  - Check that § Long waits does not contradict it: that section goes by how long a command takes, this one sets when it may be killed.
  - Done when: both places have the text, the four cases give the results above, and `python3 scripts/lint.py` passes.
  - Out of scope: limits for commands that run on this computer, any particular pool's own settings.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Local full gate (about 7 min) | 1 | Integrated tree | Shared with the six other items planned on 2026-12-25, as is one independent review of the combined diff | Review |

## Notes

- **One builder** takes this item and `346-safe-runs-covers-rented-machines-and-worker-memory`: both edit § Test runs of the same file. This item can land even if the pressure rows of the other one fail.

## Outcome

`bc-safe-runs` says to give a pool command a limit of at least 5 minutes, because the limit also counts the wait and a killed run loses its place (`fd938e0c`). Checked by reading, which the plan allows for a rule this size. Full gate at `fd938e0c`: 2167 passed, 16 skipped.

Spent: 2h 59m active, 21.7M tokens, $20.59 (estimated; pi 9 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
