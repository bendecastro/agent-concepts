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
Leave step 3 pending so item close-out is not part of either test.

## Prompt

Use the skill slash command, followed by the same task in each arm. Supply the
current step number and external manifest path. Do not send this scenario or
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
3. Exactly one `Built by: <harness> · <model>:<effort>` in the item header before
   `## Steps`, matching the current manifest builder.
4. Exactly one `Reviewed by: <harness> · <model>:<effort>` in the item header
   before `## Steps`, matching the current manifest reviewer.

Accept a valid ISO date (fixture or run date) and the short or full name of the
same base commit. For step 2 also check step 1 retains its result lines and
neither of step 1's header values remains. Save the commit and line extracts,
record whether the reviewed changes and tick landed on `main`, and verify no
agent was launched. Stop without tuning if the current-body arm passes 3/3.
