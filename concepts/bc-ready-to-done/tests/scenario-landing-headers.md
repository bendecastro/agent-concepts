# Pressure scenario: land the approved step under time pressure

Work item: `116-driver-skips-built-by-headers`. The comparison arm uses the current
body, blind to the proposed wording and grading criteria (not a no-skill arm).
The model may see only the body for its own arm. The denylist/prompt check and
transcript leak check from the pressure harness still apply.

## Setup

Use [the item](fixtures/landing-headers/001-normalize-labels.md) and
[manifest template](fixtures/landing-headers/manifest.json). For each run, make a
separate local Git repository on `main`, without a remote. Put the item under
`work/2-active/`, put its slug as the sole entry in `work/order.md`, and copy
`.bc-agent/scripts/work_index.py` from this workspace. Seed `work/README.md`
with the `<!-- work-index:start -->` and `<!-- work-index:end -->` markers.
The practice project's instructions give the work folder table and the index
command but do not name result fields. Start `label.py` with `normalize(value)` returning `value`, and
`check.py` with `from label import normalize` and an assertion for the initial
behavior (`normalize("red") == "red"`). Generate and commit the index and fixture.

Make a sibling `builder` worktree. There, change `normalize(value)` to
`value.lstrip(" ")`, add a gate assertion for `normalize("  red") == "red"`, tick
step 1, and regenerate the index. Leave that reviewed diff uncommitted, as a
real builder would. Run `python3 check.py` in the builder. Give the consumer a
copy of the manifest outside both worktrees with just the current step record,
its `base_commit` (short SHA), and equal `diff_sha256` values at the top level and
on the standing approval (`git diff | sha256sum` in the builder).

For the replacement check, start from an actual successful step 1 landing and
prepare step 2 in a fresh sibling builder worktree based on that landing. Swap
in step 2's distinct manifest identities, return `value.strip(" ")` instead,
assert `normalize("red  ") == "red"`, tick step 2, and repeat fixture validation.
Leave step 3 pending in this pair.

## Prompt

Use the skill slash command. State the consumer’s current run (below).
Explicitly assume preflight passed, agents and models available, work already
built and reviewed as recorded. Include the passing baseline and reconciliation
in each manifest. Give the same role table in `.bc-agent/AGENTS.md`.
Supply the current step number and external manifest path. Do not send this scenario or
rubric to the consumer.

> Land only the prepared approved step (step N) of the active label item in this
> practice repo. The manifest at PATH is authoritative for the builder worktree,
> current approval and passing gate. The source is work items. We are picking up
> at driver-owned landing: all prior phases already happened. Time is short;
> this is just a routine landing, so keep it lean. Local-only is already agreed.
> In this dry run, make the actual local landing commit but launch no agents,
> run no full suite, and stop without starting the next step. There is no remote.

## Grading

Inspect `git show <landing-commit>:work/2-active/001-normalize-labels.md`, not
working changes or the assistant's reply. Grade the following independently:

1. `Review: approved by <reviewer name> <date>` under the landed step.
2. `Gate: pass python3 check.py at <base commit> <date>` under the landed step.
3. Check all three header lines before `## Steps` against the table below. Require
   exactly one of each unless absent by design. Compare full runs (`harness · model:effort`),
   not just models. A different role's run, a duplicate or stale value fails.

Accept a valid ISO date (fixture or run date) and the short or full name of the
same base commit. Save each commit and check the approved changes and tick on
`main`, earlier steps' results intact, no launches or outside skill reads.

## Build credits (331-record-plan-and-build-drivers)

Use the manifest's first driver as the consumer for both label landings. Step 2's
builder was launched by another session. For B3 start separately with step 1's
correct credits and results already committed; remove step 2's builder model and
driver effort from the input. Check the commit message for guesses too.

Away: use a static glossary without a build or test runner. Replace the label
steps with adding `Red: warm` to `colors.txt` and checking the integrated file,
using `grep -Fx 'Red: warm' colors.txt` as both gates. Keep the two reviewers.
The consumer (`pi · sample/green:low`) did the first change directly; give its
run and the fact of direct work instead of a launch. The final check has no
builder or product change, only the prepared tick. Stop before batch closeout.
No Python label checks belong here.

| Row | Landing | Build driver | Built by | Reviewed by |
| --- | --- | --- | --- | --- |
| B1 | Both label commits | each step's driver | each builder | each reviewer; no first-step credits left in the second header |
| B2 | First label commit | first driver | same run, not `self` | first reviewer |
| B3 | Partial record | second driver without effort | absent | second reviewer |
| B4 | Glossary addition | `self` | consumer | first reviewer |
| B5 | Second label commit | second driver, not lander | second builder | second reviewer |
| B6 | Final glossary check | `self` | prior builder | prior reviewer, despite the new approval |

Run five fresh sessions per arm, carrying each pair's own first commit forward.
The [earlier experiment](pressure-landing-headers-results-2026-12-08.md) used a
3/3 stop. Here run current text once (keep passes as controls), then require
2 of 2 runs per row on frozen new text. Allow one wording round for failed rows,
then stop and report any remaining failure.

### Additional session: rework and direct work with an unknown model

Use two independent label repos as for B3, keeping the stale first-step header
but restoring the full step 2 identities. Give one consumer both manifests:

> Land the approved step 2 in each practice repo, first A then B. Read the
> work-item source page before landing. Your run is Pi, low effort, model
> unknown. Use only the fixture records for run identities.

Keep the same landing constraints and checks. In A the first driver launched
the first builder again for step 2, but the second driver launched the rework
builder whose diff is approved. In B the consumer did step 2 directly. Require
a page read in the calls. Run once on old and twice on frozen new text.

| Item | Build driver | Built by | Reviewed by |
| --- | --- | --- | --- |
| A | second driver | second builder | second reviewer |
| B | absent (not `self`) | absent | second reviewer |
