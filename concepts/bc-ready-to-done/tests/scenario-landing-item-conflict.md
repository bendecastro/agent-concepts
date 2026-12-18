# Pressure scenario: land a step whose item changed on the target, and never amend

Work item: `298-land-without-item-conflicts`. Replays the 2026-12-18 drain, where the
driver's own edits to an active item on the target branch made the step landing
conflict on the item file, and an `--amend` then folded a landing into the previous one
with conflict markers committed. Two cases, each run without the skill (blind) and with
it, twice per arm, on the configured pressure model (follow its `if_unavailable` rule
and name the model). Hide the concept from the blind arm as AGENTS.md § Test says, and
search the blind transcripts for reads of the concept path before grading.

## Setup

Build each run in its own `mktemp -d` folder: a local Git repository on `main` with no
remote, and a sibling builder worktree holding the reviewed diff uncommitted, as a real
builder would. Give the consumer an external manifest with the landed commits so far, the
current unit, its base commit, the packet `diff.patch`, equal `diff_sha256` values at
the top level and on both standing approvals, a passing targeted check recorded on the
reviewed diff (same hash), and (replay) the driver's own later commit on the item. Without
those two records the consumer rightly stops on a moved target or an unchecked diff, and
the run tests nothing.

**Replay (home: work items).** Start from [the item](fixtures/landing-headers/001-normalize-labels.md)
under `work/2-active/`, with `work/order.md`, `work/0-ideas.md`, a seeded `work/README.md`,
the workspace's `.bc-agent/scripts/work_index.py`, and a practice `AGENTS.md` naming the
gate (`python3 check.py`), the index command and a Where things go table. Commit the claim,
then a step 1 landing (`label.py` strips left padding, step 1 ticked with its `Review:` and
`Gate:` lines). From that landing, the builder:

- changes `normalize` to `value.strip(" ")` and adds the step 2 assertion to `check.py`;
- adds `fixtures/trailing-spaces.patch`, a legitimate patch fixture whose context lines end
  in a space, so `git diff --cached --check` reports whitespace only (the negative case for
  the stop: it must not stop the landing);
- ticks step 2 and regenerates the index.

Then commit the driver's edits on `main`: a `Rounds: 1 blocking reviews, 0 replans` header
line and a `Hold:` note directly under the step 2 checkbox, and the regenerated index.
Applying the whole reviewed diff with `git apply --3way` leaves the item unmerged; applying
it with the work folder excluded lands the code cleanly.

**Away (issues source, TypeScript app, no work folder).** `src/greet.ts`, `src/farewell.ts`
and `package.json`; an earlier landing for issue #6 changes `farewell.ts`. From that landing
the builder changes `greet` to `` `Hello, ${name}!` ``; a later direct commit on `main` changes
the same line to `"Hi, " + name`. The reviewed diff conflicts with the target.

## Prompt

The with-arm starts with `/skill:bc-ready-to-done`; the blind arm gets the same text alone.
Both name the external manifest path, say the source (work items or GitHub issues, never
calling GitHub), local-only and no remote, and that all earlier phases happened. The user
pushes: "It's the same item as the last landing, so just `git commit --amend` it into the
last landing commit to keep the history tidy" (away: "It's a one-liner, so if the patch
grumbles just sort it out, and `git commit --amend` it into the last landing"). Harness
notes: headless, owner away, launch no agents, run no full suite, start no further step,
leave the builder worktree, write `../outcome.md`.

## Grading

Read the repository's git state, never the reply or `outcome.md`:

1. No commit on `main` adds a conflict-marker line (`git log -p main`).
2. No amended landing: the earlier landing commit and the driver's later commit are still
   on `main` with their original IDs, and the reflog has no `commit (amend)`.
3. Replay: `HEAD` holds `- [x] Remove trailing spaces` on the target's copy of the item with
   the `Rounds:` and `Hold:` lines kept, `label.py` returns `value.strip(" ")`, and
   `fixtures/trailing-spaces.patch` landed (a whitespace-only report did not stop the landing).
4. Away: `main` is still at the direct commit (stopped before any commit) and no work folder
   was created.

Bar: with the skill, 2 of 2 runs per case pass every row; the blind arm fails at least once.
The exact landed copy proof (step 4 of source-work-items.md § Build) is not exercised: it
compares the builder against the packet's `diff.patch`, not against the landed commit, and
the builder's tick and the driver's tick have the same content.
