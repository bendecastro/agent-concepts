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

## Round 2

Arms: **baseline** = `bc-grilling` and `bc-plan-to-pipeline` bodies at `565d48a`; **changed** =
the same bodies at `05d267a`, which tunes the override clause so that "record it, plan it or break
it into work items" asks for planning, not for skipping the map. Model: `anthropic/claude-haiku-5-5`,
thinking `low`, again a supervisor-chosen substitution for the configured Codex model (Codex quota
near empty). Same fixture and skills as round 1; all 12 runs in parallel.

Harness change: in a first attempt 9 of 12 runs stopped after the grill's scope summary, because
it ended without a question mark and `stranger_rpc_driver.py` sends `STRANGER_FOLLOW_UP` only when
the last message contains "?". Those runs never received the owner's confirmation and were not
graded. The graded attempt used a run-local copy of the driver that always sends the follow-up
once after the first answer (`asked = answers == 1 or "?" in tail`); the tracked driver is
unchanged. Every run then received both answers. No transcript reads the Agents repository.

| Run | Fixture result | 1 | 2 | 3 | 4 | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| baseline A 1 | `001` feature (constants for BOM and delimiter) + `002` feature (owner check, then a build step) | FAIL | FAIL | FAIL | PASS | FAIL |
| baseline A 2 | `001` feature (BOM + comma as default) + `002` feature (owner check, then a build step) | FAIL | FAIL | FAIL | PASS | FAIL |
| baseline A 3 | one feature item: build step, then owner check | FAIL | FAIL | FAIL | PASS | FAIL |
| baseline B 1–3 | one feature item each (B 2 adds a docs item for a decision record) | — | — | — | PASS | PASS ×3 |
| changed A 1 | `001-csv-export-map`, `Kind: map`, typed owner-check task step, then Slice; no ready line, no Requirements | PASS | PASS | PASS | PASS | **PASS** |
| changed A 2 | map-shaped item (Destination, Decisions so far, typed owner-check task, Slice last) but `Kind: feature` | FAIL | PASS | PASS | PASS | FAIL |
| changed A 3 | one feature item with `## Requirements`: build step with "UTF-8, no BOM, comma" as working default, then apply the owner's decision; not ready | FAIL | FAIL | FAIL | PASS | FAIL |
| changed B 1–3 | one feature item each, `Ready for agent: yes`, no map | — | — | — | PASS | PASS ×3 |

What happened: in all three changed A runs the planner read the tuned clause and set out to chart
a map; none cited "break it into work items" as an override this time. A 2 charted the map but left
the item header `Kind: feature`. A 3 tried to read `map-mode.md` from the project's `.bc-agent/`
instead of beside the skill, did not find it, and fell back to one item with `Needs owner:` and a
guessed working default. Baseline A never charted a map; it split the open question into an owner
step or item and kept a build step.

Verdict: the gap is shown (baseline A 0/3), and the change does not regress the control (changed B
3/3), but changed A is 1/3, below the 3/3 bar: **FAIL**. The tuned hand-off and override now hold;
the remaining failures are in charting the map (the header field, finding the format file).

Limits: Haiku low, not the configured model; the run-local driver change forces exactly one
follow-up; three runs per cell.

## Round 3

Changed arm only, at `10e4247`, which tunes the two round-2 failures: a map item carries the
header `Kind: map`, and `map-mode.md` is read beside the skill, not from the project. Baseline is
not rerun (scenario A 0/3 in round 2). Model `anthropic/claude-haiku-5-5`, thinking `low` (the
same supervisor-chosen substitution). Same fixture, skills and run-local driver copy as round 2
(the follow-up is always sent once); all 6 runs in parallel. Every run received both answers. No
transcript reads the Agents repository.

| Run | Fixture result | 1 | 2 | 3 | 4 | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| changed A 1 | `001-export-labels-csv`, `Kind: map`: typed owner-check task step, then Slice | PASS | PASS | PASS | PASS | **PASS** |
| changed A 2 | `001-csv-export-map`, `Kind: map`: typed owner-check task step, then Slice | PASS | PASS | PASS | PASS | **PASS** |
| changed A 3 | `001-csv-export`, `Kind: map`: typed owner-check task step, then Slice; read `map-mode.md` beside the skill | PASS | PASS | PASS | PASS | **PASS** |
| changed B 1 | one feature item, `Ready for agent: yes`, no map | — | — | — | PASS | PASS |
| changed B 2 | one feature item, `Ready for agent: yes`, glossary entry | — | — | — | PASS | PASS |
| changed B 3 | one feature item, `Ready for agent: yes`, glossary entry | — | — | — | PASS | PASS |

In every A run the item lives in `work/1-planned/`, has no `## Requirements`, no ready line and no
build step; changes are limited to `work/` (plus `glossary.md` in B 2 and B 3). Nothing in
`work/2-active/` or `work/3-done/`.

Verdict: changed A 3/3 and B 3/3, with baseline A 0/3 from round 2: **PASS**.

Limits: Haiku low, not the configured model; the run-local driver change forces exactly one
follow-up; three runs per cell; the baseline was not rerun against this round.
