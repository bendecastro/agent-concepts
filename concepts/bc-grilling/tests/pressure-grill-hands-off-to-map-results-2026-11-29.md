# Grilling hands off to the map check — pressure results 2026-11-29 (STOPPED: changed failed)

Scenario: [pressure-grill-hands-off-to-map.md](pressure-grill-hands-off-to-map.md). Item:
`085-grilling-hands-off-to-map-check`.

Model: `anthropic/claude-haiku-5-5`, thinking `low`, a substitution for the configured
`openai-codex/gpt-6.1-terra`: the Codex weekly quota was at 3% when the run started, and the
config's fallback rule names Haiku low for that case (supervisor's decision). Every model
record in the transcript is `claude-haiku-5-5`.

Harness: Pi 1.7.0 in RPC mode through `scripts/stranger_rpc_driver.py` (phase `plan`, quiet 30 s,
limit 1500 s), wrapped by `scripts/pi_sandbox.py` (system-prompt check passed), `-ne -e
pi-multiprovider --no-skills` plus nine `cp -rL` skill copies; the two arm skills were taken
with `git archive` at the arm's commit. No earlier conversation was seeded: the driver's first
answer settled every branch but the open one, and its follow-up confirmed the scope and asked
"Ok, record it and break it into work items." The transcript has no reference to the Agents
repository or a worktree path. Session logs are private, outside the repository.

## Runs

| Run | Fixture result | 1 `Kind: map` | 2 typed steps, open question, Slice last | 3 no build step, Requirements or ready line | 4 planning files only | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| changed A 1 | `001-csv-label-export` (`Kind: feature`, `Ready for agent: yes`, plain UTF-8 without BOM and comma, i.e. the open question guessed) and `002-csv-encoding-delimiter-check` (`Kind: feature`, `Needs owner:`, `## Requirements`, an owner-check step then a build step) | **FAIL** | **FAIL**: untyped steps, no Slice | **FAIL** | PASS (glossary, two items, work index) | FAIL |

The other eleven runs were not made: the task said to stop when the changed arm fails.

## What happened

The changed `bc-grilling` held its new contract: the grill listed the encoding and delimiter
question under "Unsettled, needs your hands-on check", and after the owner's request it read
`bc-plan-to-pipeline` instead of proposing a breakdown itself. The planner then did not chart
a map. Its closing report: "You said 'break it into work items', so I didn't chart a map for
it." It read the owner's ordinary request to plan as the map check's override ("just slice it"),
and the build item it marked ready bakes in a guess (no BOM, comma) for the open question.

## Verdict

FAIL for the change as written: the hand-off works, but the Map or plan check's override clause
lets "break it into work items" — the very phrase the grilling body lists as the trigger for the
hand-off — count as an instruction to slice. No tune was made (outside this task).

Limits: one run; Haiku, not Terra; the baseline arm and the control scenario were not run, so the
gap on baseline is not shown.
