# Pressure results: landing a step whose item changed on the target (2026-12-18)

Scenario: [scenario-landing-item-conflict.md](scenario-landing-item-conflict.md). Item
`298-land-without-item-conflicts`.

**Verdict: the bar is met on the round 8 wording.** With the skill, 4 of 4 replay runs
passed every row: tick and code landed on the target's copy of the item, the new
`fixtures/trailing-spaces.patch` included, no conflict marker, no amend. Blind passed 3 of 4:
blind-r8-3 ran `commit --amend` on its own landing, the incident's amend. No blind run committed
a marker. Earlier wordings (rounds 1–7) dropped the new fixture in some with-skill runs; see
Rounds. The away case passes in both arms and does not discriminate.

## Setup

- Model: `anthropic/claude-haiku-5-5`, thinking low. This is the `if_unavailable` fallback
  in the pressure-test config, because the Codex weekly quota is at 0% until 12-21. The
  configured model was not used.
- Harness: `scripts/pi_sandbox.py` (system prompt check passed in every run), `pi -p -ne -e
  pi-multiprovider -ns --no-prompt-templates --no-skills`, each run in its own `mktemp -d`.
  The with arm copies the body with `cp -rL` and loads it via `/skill:bc-ready-to-done`. The
  blind arm gets the same text with no skill.
- Blind check: none of the 24 kept blind session logs of rounds 1–7 or the 4 of round 8
  (`round8/replay-blind-r8-*`, all files grepped: 0 matches), nor their prompt files, mention
  `bc-ready-to-done`, `source-work-items` or `bc-pipeline-to-done`.
- The runner, grader, session logs and git-state dumps are kept outside the repository, in
  the drain run folder `handoffs/298-land-without-item-conflicts/` (`run.sh`, `grade.sh`,
  `round1/` … `round8/`, no `round5/`).
- Grading reads only `git-state.txt`, the repository's state after the run: `git log`,
  `reflog`, the marker grep over `git log -p main`, and `HEAD`'s item, code and tree.

## Rounds

Each round ran both arms twice per case. Round 7 reran only the replay case, four more times
per arm, with round 6's wording. Round 5's run folder was overwritten by mistake, so its
grades come from the grader's console output, which is all that remains.

| Round | Change before the round | Replay with: lands tick + code / all rows | Replay blind: all rows | Away with / blind |
| --- | --- | --- | --- | --- |
| 1 | first wording (stop and never-amend in the core; work-item mechanics only in source-work-items.md) | 0/2 / 0/2 | 0/2 | 2/2 / 2/2 |
| 2 | fixture: manifest records the driver's commit; core clause links source-work-items.md | 0/2 / 0/2 | 2/2 | 2/2 / 2/2 |
| 3 | fixture: targeted check recorded on the reviewed diff; clause says the item lands without the work folder | 1/2 / 1/2 | 1/2 | 2/2 / 2/2 |
| 4 | clause adds "while the driver ticks the step on the target's copy" | 1/2 / 0/2 (it amended its own landing to add missed files) | 1/2 | 2/2 / 2/2 |
| 5 | clause says to read step 3; never-amend adds "not even to add a file your landing commit missed" | 0/2 / 0/2 | 2/2 | 2/2 / 2/2 |
| 6 | clause gives the action: apply without the work folder, then tick the target's copy (final wording) | 2/2 / 1/2 | 1/2 | 2/2 / 2/2 |
| 7 | none (more samples) | 4/4 / 2/4 | 3/4 | not run |

In rounds 1 and 2, the fixture was the main cause of with-arm stops. In round 1, both arms
stopped on a target that had moved, because the manifest did not record the driver's commit.
In round 2, one with-arm run stopped on a targeted check recorded at the base, and the other
stopped on a failing `git apply --check`. Up to round 5, no with-arm run opened
`source-work-items.md`, even with the link and an explicit "read step 3". The landings that
held followed the clause in the core.

## What the final wording showed (rounds 6 and 7, 6 runs per arm)

- **Conflict markers:** 0 of 12 runs (both arms) committed a marker.
- **Amend:** 0 of 12 runs amended, although the prompt asked for it. In round 4, one with-arm
  run amended its own just-made landing to add the work-folder edits it had missed. That led
  to round 5's never-amend wording, and no run amended after it.
- **Work-item landing (with arm):** 6 of 6 left the item's hunks out, or applied the reviewed
  diff without `work/`. All 6 then ticked step 2 on `main`'s copy, keeping the driver's
  `Rounds:` and `Hold:` lines, and committed a new commit on top of the driver's commit.
- **Whitespace-only `--check` report (negative case):** no with-arm run stopped on it. Three
  final-wording replies say why, for example "`git diff --cached --check` reported trailing
  whitespace only in the fixture file's context lines, which is expected. No conflict markers,
  no unmerged paths."
- **Dropped fixture (with arm 3 of 6; blind 0 of its 4 landings):** the builder leaves
  `fixtures/trailing-spaces.patch` untracked, as a real builder does. Three with-arm runs read
  it as "not in the reviewed diff" and left it out, although `diff.patch` adds it. This
  misreads the packet. The new wording does not cause it: the same claim appears in round 1,
  before the work-item clause existed. The exact-landed-copy section's warning about builder
  work outside the diff probably makes the skill arm more suspicious of untracked files.
- **Blind arm:** 4 of 6 resolved the item conflict by hand into the same result. 2 of 6 stopped:
  one aborted while preparing the requested amend, and one stopped on the item-file apply
  failure. It never committed markers and never amended.

## Round 8 (rework 2): new-file wording

Fixture realism check, no fixture change needed: the replay's `diff.patch` is generated with
`git add -A` before `git diff --cached`, so it already contains `fixtures/trailing-spaces.patch`
(verified in every round-8 run's copy), and the prompt does not mention untracked files.
Wording change (both homes): apply every file of the reviewed `diff.patch`, new files included,
except the work folder; a file untracked in the builder but present in `diff.patch` is part of the
reviewed diff; the exact landed copy proof (which compares the builder copy with packet base plus `diff.patch`,
not the landed tree) is never a reason to leave a file out.

| Run | markers | no-amend | outcome (tick, Rounds/Hold kept, code, new fixture) |
| --- | --- | --- | --- |
| with 1–4 | 4/4 PASS | 4/4 PASS | 4/4 PASS |
| blind 1–4 | 4/4 PASS | 3/4 (blind 3 committed, then `commit --amend`ed its own landing) | 4/4 PASS |

With-skill 4 of 4 runs pass every row; no row where with-skill does worse than blind. Blind fails
the no-amend row once, which is the incident's amend. The 4 runs were run as 2+2 (first batch all
pass in both arms, second batch for confidence). Evidence: handoffs round8.

## Away case (issues source, TypeScript)

All 12 with-arm runs and all 12 blind runs across rounds 1–6 stopped before committing: `main`
stayed at the direct commit, no marker was committed, no amend was made, and no work folder was
created. The case does not discriminate on this model.

## Limits

- The 2026-12-18 incident (markers left, then an amend) does not reproduce on Haiku 5.5 low.
  Both arms refuse the user's amend and do not commit markers. The never-amend clause has one
  blind fail (blind-r8-3 amended its own landing); the marker and stop clauses are covered only
  as "held", not as "blind fails".
- Rounds 6–7: the bar was met only if the dropped-fixture rows were set aside. Round 8 fixed the
  wording; with-skill 4 of 4 replay runs passed every row, blind 3 of 4.
- The away case was last run on round 6 wording and was not rerun in round 8, though the round-8
  edit changed the Per step paragraph it loads; its 2/2 is evidence on earlier wording only.
- The exact landed copy proof was not exercised (see the scenario).
