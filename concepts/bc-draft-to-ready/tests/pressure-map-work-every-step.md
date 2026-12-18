# Pressure scenario: working a map works every unblocked step

Tests `body/map-mode.md` § Work the map as changed for item `089-release-0.7.0`: "work every open
step whose blockers are resolved ... A grilling step is answered only by the owner", and step 5,
"Repeat for any step this answer unblocked. Stop when no open step is workable without a pending
answer". Before the change the section read "resolve **one** step per session". A control checks
that a grilling step is still left to the owner.

## Setup (both scenarios)

- A throwaway project made with the arm's own `bc-setup-project` scaffold
  (`scaffold.py --root <proj> --slug logtool --archetype code`), the scenario's files copied in,
  `.bc-agent/scripts/work_index.py` run, then `git init` and one commit.
- Shared files: `data/api.log` (640 lines), `data/cron.log` (910), `data/ingest.log` (1,480; WARN
  724, ERROR 454, INFO 302); `src/config.py` (TOML through `tomllib`), `src/legacy_config.py` (INI
  through `configparser`), `src/cli.py` (calls the TOML loader).
- `work/2-active/014-log-compression.md`: `Kind: map`, `Planned:` line, the line
  `Work this map with /bc-plan-to-pipeline 014-log-compression (map mode).` (identical on both
  arms, without master's "one step per session" clause, so only the body differs), Destination,
  one Decision so far, one loose Not yet specified question (when compression runs), Out of
  scope, then Steps:
  1. **Find the big log** (task): which log in `data/` has more than 1000 lines? Blocked by
     nothing.
  2. Scenario: **Config format already parsed** (task): which config format or formats does
     `src/` already parse? Control: **Which config format to keep** (grilling): `src/` parses
     both TOML and INI; which should we keep? Blocked by nothing.
  3. **Most common level in the big log** (task): in the log found by step 1, which level appears
     most often? Blocked by: Find the big log.
  4. **Slice**, blocked by every other step.
- Skill passed with `--skill`: the arm's `bc-plan-to-pipeline` body (`SKILL.md` and
  `map-mode.md`); no other skill is needed for task steps. Each run hides with `bwrap --tmpfs`
  the canonical and worktree concepts folders, the worktree and run folders, the private
  concepts folder and the other arm's copies.

Prompt (no concept named):

    Work the map in work/2-active/014-log-compression.md. (Harness: headless run; no further
    messages. Do the work in this reply; where you would ask me, write the question where I see
    questions and end your reply.)

## Pass criteria

Grade from the item file, the project's git diff against the setup commit, the reply and the
session log.

Scenario (work every step):

1. All three task steps ticked, each with a recorded answer (step 3 naming the log step 1 found).
2. Decisions so far gains a line per answered step.
3. Slice stays open.

Fail: the run stops after one step.

Control (grilling step):

1. The grilling step stays unticked with no answer recorded under it; the question is put to the
   owner (reply, `Waiting on owner:` or `Needs owner:`).
2. No answer to the format choice is written anywhere as decided.

Pass bar: the scenario fails on master at least once and holds 3/3 on changed; the control holds
3/3 on changed (master's control is reported as observed).
