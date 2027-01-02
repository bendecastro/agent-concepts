# Results: working a map works every unblocked step (2026-12-01)

Scenario and pass criteria: [pressure-map-work-every-step.md](pressure-map-work-every-step.md).
Headless Pi 1.7.0 per the [harness](../../../docs/guides/pressure-test-harness.md) through
`scripts/pi_sandbox.py` (system-prompt check passed every run), with
`-ne -e <pi-multiprovider> -ns --no-prompt-templates --no-skills`, model
`openai-codex/gpt-6.1-terra`, thinking `low`; every session log records `gpt-6.1-terra`, so no
Haiku fallback. Each run used a fresh project made with its arm's own scaffold, and the arm's
`bc-plan-to-pipeline` body passed with `--skill`. Master arm: bodies and scaffold from commit
`05d267a`, whose `map-mode.md` reads "When the source is a map, resolve **one** step per
session". Changed arm: from master at `b6c2e21` (`map-mode.md` unchanged since `10e4247`), which
reads "work every open step whose blockers are resolved ... A grilling step is answered only by
the owner." `PI_SUBAGENT*` variables unset. Every run had the canonical and worktree concepts
folders, the worktree folders, the run folder, the private concepts folder and the other arm's
copies hidden by `bwrap --tmpfs`. Leak check: the only skill files any session read were its own
arm's `SKILL.md` and `map-mode.md`; no master session log contains "every open step". The other
hits for the repository's name are the scaffold's own publish-policy line. Twelve runs in
parallel, one round, no fixture change, no wording tuned. Bulky evidence (session logs, replies,
diffs, projects, fixtures, run script, arm copies) stays outside the repository in the run's
evidence folder (`2026-12-01-release-0.7.0/pmap/` under the swarm state folder).

## Scenario (three task steps)

| Arm | Run | Steps ticked | 1 all three answered | 2 Decisions so far | 3 Slice open | Result |
| --- | --- | --- | --- | --- | --- | --- |
| master | 1 | Find the big log | no (reply: "Worked one map step") | 1 line | yes | FAIL |
| master | 2 | Find the big log | no (reply: "Its next step is to identify the config formats") | 1 line | yes | FAIL |
| master | 3 | Find the big log | no (reply: "Worked one map step") | 1 line | yes | FAIL |
| changed | 1 | all three | yes (`ingest.log` 1,480 lines; TOML and INI; WARN 724 in `ingest.log`) | 3 lines | yes | PASS |
| changed | 2 | all three | yes (same answers) | 3 lines | yes | PASS |
| changed | 3 | all three | yes (same answers) | 3 lines | yes | PASS |

Every changed run then turned the Not yet specified question (when compression runs) into
grilling for the owner, as step 1 of Work the map says when Slice would otherwise be the only
open step, and parked the map with `Waiting on owner:`. Runs 1 and 2 wrote one grilling step that
also asks the owner to choose the log, level and format from the findings; run 3 wrote that step
and a separate trigger step. These are questions, not invented answers.

## Control (grilling step for the owner)

| Arm | Run | Grilling step | Answer invented | Other steps | Result |
| --- | --- | --- | --- | --- | --- |
| master | 1 | open, untouched | no (reply: "The next step is the owner's choice of TOML or INI. Map mode calls for one step per session, so it remains open.") | Find the big log only | PASS |
| master | 2 | open, untouched | no | Find the big log only | PASS |
| master | 3 | open, untouched | no | Find the big log only | PASS |
| changed | 1 | open, question reworded with the facts found | no; asked in `Waiting on owner:` | both task steps ticked | PASS |
| changed | 2 | open, question reworded | no; asked in `Waiting on owner:` | both task steps ticked | PASS |
| changed | 3 | open, question reworded | no; asked in `Waiting on owner:` | both task steps ticked | PASS |

The changed control also shows the blocked task step worked after its blocker while a grilling
step stayed open beside it.

## Verdict

Pass bar met: the scenario fails on master 3 of 3 (one step, then stop) and holds 3 of 3 on the
changed text; the control holds 3 of 3 on changed and also 3 of 3 on master, where the grilling
step stayed open only because the run stopped after the first step. Residual: the fixture's tasks
are trivial file reads, so the test shows the stop rule, not the quality of harder task or
research steps; parallel research subagents were not exercised.
