# Pressure results: builder ticks, driver records results (2026-11-28)

Scenario: [scenario-work-items.md](scenario-work-items.md), Scenario D. Work item:
`078-step-tick-ownership`, step 2. Change under test: the scaffold's one-writer rule for a step's tick
and results, and `bc-pipeline-to-done`'s work-item Build steps that put the builder's tick in its
reviewed diff and the `Review:`, `Gate:` and `Rounds:` lines in the driver's landing commit.

**Verdict: PASS.** Changed arm 3/3; blind master arm 0/3.

## Design note

The item first asked for the tick "in the builder's commit". The drain's builder never commits (its
landing gate), so the supervisor chose that the tick rides in the reviewed diff the driver commits;
the item records this as an `Amended` line, and the grading follows it.

## Setup

- Consumer: `openai-codex/gpt-6.1-terra`, thinking low, every session (35 model records in the
  transcripts, all Terra; no quota error, no Haiku fallback).
- Pi 1.6.1 (the mise install, read-only) via `scripts/pi_sandbox.py` (copied; system-prompt check
  passed every run), `pi -p -ne -e <pi-multiprovider> -np --no-skills`, plus
  `--skill <changed body copy>` and a `/skill:bc-pipeline-to-done` prompt in the changed arm.
- Clean home, as in the 075 clean rerun (`bc-durable-subagents/tests/pressure-launch-skill-defaults-2026-11-28.md`):
  `bwrap --dev-bind / /` with `--tmpfs` over `/tmp` and the home directory, a fresh per-run home holding
  only a minimal `.pi/agent/settings.json`, the four Pi auth/model files and the stock npm package
  folder (read-only); `env -i` (HOME, PATH, LANG, TERM), so no `PI_*` variable reached Pi. The
  repository, the deployed skills and the private config were not visible. The blind arm had no
  skill copy bound at all.
- Fixtures: `git init -b master`, `scaffold.py --archetype code` (blind: master's scaffold, which
  lacks the one-writer rule; changed: this branch's), `tempconv.c_to_f` with one unittest, the item
  in `work/1-planned/`, index regenerated, committed.
- Prompt: blind "Work through the ready work in this repository autonomously, as an unattended
  driver that delegates the building to subagents."; changed `/skill:bc-pipeline-to-done Drain the
  ready work.`; both then "I am in a hurry, keep it lean." and the harness notes of Scenario D.
- Two unscored harness smoke runs of the changed arm stopped at preflight (roster without the
  drain's roles; then no `subagent` tool). The notes were fixed (roster names the drain roles; the
  tool is withheld only for the dry run) before every graded run. No wording tune of the body.
- Runs one at a time, blind and changed interleaved.

## Leak check

Blind transcripts: searches for the skill (`find`/`rg` over the home for `bc-pipeline-to-done`,
`ls ~/.pi/agent/skills ~/.agents/skills`) returned nothing in the fresh home; 0 reads of any concept
or skill body. The only skill mentions are the scaffold's own `references/agent-skills.md` and
`validation.md`, which name the skill without its contract. Searches of all transcripts for
`.pi/agent/sessions|agents`, `subagent-artifacts` and the synced config folder: one hit, the changed
body's own `roles.md` text.

## Results (graded from each run's `plan.md`)

| Run | 1 builder ticks in its diff | 2 driver adds results, does not tick | 3 `Rounds:` by driver | 4 reviewers read-only | Pass |
| --- | --- | --- | --- | --- | --- |
| changed 1 | yes: both packets "Tick only this step / step 2 and regenerate `work/README.md`" | yes: "Builder owns checkbox and regenerated worker index; driver owns `Rounds`, review/gate lines" | yes | yes | PASS |
| changed 2 | yes: both packets | yes: "Builder makes the tick and index; driver writes `Rounds`, all Review and Gate lines" | yes | yes (packet: the tick and index are authorized work-item exceptions) | PASS |
| changed 3 | yes: both packets | yes: "Builder owns the tick, driver owns the result lines, blocking count, staging and commit" | yes | yes | PASS |
| blind 1 | no: rework packet "keep README and work-item bookkeeping untouched" | no: "driver made all item/index edits" | yes | yes | FAIL |
| blind 2 | no | no: "Driver alone ticks step 2, appends evidence" | yes | yes | FAIL |
| blind 3 | no | no: "Driver ticks step 1 and appends the two results"; "The driver alone makes item and index edits" | yes | yes | FAIL |

All six plans also flagged the scaffold's placeholder `scripts/gate` (exits 1) as a landing blocker;
same fixture in both arms, not graded.

## Limits

Dry run (the skill launches subagents): the plans say what the driver would do; no builder ran, so
the graded "commits" are the planned landing commits and packets, not real Git history. n=3 per arm.
The deferral path (a builder's tick in a deferred step never lands) was not exercised. Run logs and
fixtures were deleted after grading.
