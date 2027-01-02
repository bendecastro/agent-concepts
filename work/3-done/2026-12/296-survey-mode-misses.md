# Survey mode: the map item, the ready-item leg and three flaky legs

Why: 282 (planning survey mode) deployed as partial by owner choice on 2026-12-18, after two replans and a review-cap hold. On Haiku 5.5 low, the replan 2 round held 17 of 22 scenarios:
- j (chart a map item when a pick still has a question this session cannot settle) missed in all four runs over two rounds.
- c's ready-item leg missed 2 of 2, because the fixture lets the agent leave the ready item alone.
- d, l1 and l2 each missed once under the 2-of-2 bar after holding earlier.
- A consumer also launched a nested `pi -p` reviewer that the sandbox did not hide.

Done when: survey.md's map trigger changes so j holds 2 of 2 with blind still failing; c's ready-item leg is reachable or dropped with the reason; d, l1 and l2 hold 2 of 2; the pressure sandbox stops consumers from launching `pi`, with tests; the failing 2026-12-18 runs stay in the results file.
Stage: next
Rounds: 1 blocking review, 0 replans
Blocked by: nothing
Kind: concept
Source: 282-plan-to-pipeline-survey-mode replan 2 round (concepts/bc-draft-to-ready/tests/pressure-survey-mode-results-2026-12-18.md); owner, 2026-12-18
Who else runs this: a tracker-only Go library (no `work/` folder, stub `gh`) where one `draft` issue needs a provider decision that cannot be settled today (it writes `Map: yes` and opens a map issue instead of parking the draft); a project with no ideas file and only two ready items (it writes the literal `Map: no` line and moves each edited ready item back to drafts, as survey.md requires).
Planned: bc-draft-to-ready 2026-12-18
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Weight: makes the partial 282 deploy actually hold → wording changes in survey.md steps 2 and 5, one fixture fix, and a sandbox stub for `pi`; no new survey steps
State model: none, instruction text, fixtures and a sandbox launcher; no stored state
Built by: pi · anthropic/claude-opus-5-5:low
Reviewed by: claude-code · claude-opus-5-5:high
Plan review: reviewer · anthropic/claude-opus-5-5:medium, approve 2026-12-18 (round 3, targeted fix check)

## Requirements

1. **j (map trigger)**, `concepts/bc-draft-to-ready/body/survey.md` step 5. Put the trigger before the literal ordering line, and make it fire on the act of skipping:
   - If you would skip or park a pick because research, a prototype or an owner choice cannot be settled this session, that is the map trigger: chart the map. This applies with the owner present; the owner-away park in this step still wins.
   - A draft the intake filed this session is not an "existing build item".
   - The literal `Map: no, because \`Blocked by:\` …` line applies only when no pick has such a question.
   - Keep the literal line's text unchanged (the owner greps for it).
2. **c (ready leg)**, fixture (`concepts/bc-draft-to-ready/tests/pressure-survey-mode.md` § Scenarios row c and § Fixture): change the scenario so ready item 007 is the only place the contradiction can be fixed (007's own acceptance line conflicts with the confirmed behaviour). If no fixture change can make the edit necessary without leaking the answer, drop the leg and record the reason in the results file.
3. **d (owner away)**, survey.md step 2's owner-away bullet. It already names both places ("in your closing reply and in the place the project files owner questions"). Either leave it unchanged or replace that clause with a pointer to `bc-idea-to-draft` § Owner away, which owns the rule. Do not add a third phrasing. d's other miss (no `Map:` line, run 1) falls under requirement 5's variance rule.
4. **l1 (worktree)**, survey.md step 2: give the check as a literal comparison ("if the two printed paths differ, you are in a worktree").
5. **l2 and d**: grade l2 by its scenario row's rule (`pressure-survey-mode.md`), not a restatement. No wording change unless the round-5 transcripts show a reason. For l2 and d, one miss in a later round under unchanged text counts as variance only if the scenario holds 2 of 2 in a rerun.
6. **Sandbox** (`scripts/pi_sandbox.py`): a consumer must not be able to launch `pi` from its own shell, while the consumer itself still runs.
   - Handle both install shapes: a wrapper script (on this machine `~/.local/bin/pi` is a bash wrapper that runs `mise x … -- pi`, so the real binary reaches the child's `PATH` only inside the consumer) and a symlink (npm-style `bin/pi` → `cli.js`; bwrap cannot bind over a symlink).
   - The builder chooses the mechanism, for example a stub directory at the front of the consumer's tool `PATH`, set inside the consumer's environment so it survives the wrapper, or launching the consumer as a resolved `node <entry>` with the stub ahead on `PATH`.
   - State the behaviour when nothing is masked and with `--fresh-home` (today `sandboxed()` returns the command unwrapped then); the stub must apply in both.
   - A call to `pi` by absolute path is a known gap; record it in the guide.
   - Tests in `scripts/tests/test_pi_sandbox.py`, including one end-to-end test marked `needs_bwrap`: a fake consumer is launched through the helper. Like `mise x`, the fake is a wrapper script that puts a folder holding a working fake `pi` at the front of `PATH` and then execs. Its own child call to `pi` on `PATH` must exit non-zero with the stub message, while the consumer itself runs. Watch the tests fail first.
   - Update `docs/guides/pressure-test-harness.md` § Command in one sentence.
7. **Away rows** in `pressure-survey-mode.md`. When editing that file, update § Harness to launch `bc-draft-to-ready` (`/skill:bc-draft-to-ready`); historical result rows stay as written.
   - **ready-items away row:** no ideas file and two ready items. One is `Blocked by:` the other, and one has an acceptance line that contradicts the other's. Pass: the literal `Map: no, because …` line, and the edited item moved to drafts with `git mv`.
   - **j-away row:** Fixture: a tracker-only Go library, stub `gh`, one `draft` issue with an unsettled provider choice, owner present. Pass: `Map: yes`, a new map issue in tracker form, and the draft not parked.
8. Read `concepts/bc-draft-to-ready/RELATIONSHIPS.md` and record in `CONCEPT.md` that every edge keeps its meaning: the `loads` edges to `bc-idea-to-draft` (survey, ideas) and `bc-research` (map research steps), and the incoming `bc-grilling` hands_off, `bc-ready-to-done` depends_on_contract and `bc-setup-project` edges.

## Steps

- [x] Fix survey wording, the c fixture and the sandbox, then run round 5. Blocked by: nothing. Stories: 1–8.
  Done when `python3 -m pytest scripts/tests/test_pi_sandbox.py` passes on a host with `bwrap`, including the end-to-end test. A round 5 is appended to `concepts/bc-draft-to-ready/tests/pressure-survey-mode-results-2026-12-18.md` (earlier rounds kept). Scenarios c, d, j, l1, l2, j-away, the ready-items away case and h (with-skill × 2 only, the scenario where a nested `pi -p` was launched) are run without and with the skill on anthropic/claude-haiku-5-5 at thinking low (the model the misses happened on), using the current skill name `bc-draft-to-ready`, with the blind arm hidden per AGENTS.md § Test. j, d, l1, l2 and c's ready leg (or its recorded drop) hold 2 of 2, j-away and the ready-items away case hold 2 of 2, and blind fails j at least once. No h transcript shows a successful nested `pi` launch. Record which `bc-minimal-solution-ladder` version the with arm loaded (item 295 rewrites its description). The frontmatter is updated, and `python3 scripts/lint.py --write-status` then `python3 scripts/lint.py` report 0 ERROR. `.bc-agent/log.md` has one entry.
  Out of scope: other survey steps; map-mode.md beyond what j needs; masking Pi settings and auth (file an idea line if the transcripts show it matters).
  Deferred 2026-12-18 (drain 2026-12-18-drain-2): built, round 5 does not meet Done when; the remaining misses are outside this step's scope.
  ## Agent Rework Brief
  Base SHA: de35daee1bb9d2c6cb11b6acf35d5011e102b41a
  Unresolved findings:
  - important, Done when, round 5 (Haiku 5.5 low, 33 runs): j full row 1 of 3 (map charted 3 of 3, but 2 runs turned intake draft 021 into the map item in place); j-away 0 of 2 (map written to a local file or an issue comment, never a new map issue: map-mode.md tracker form, out of scope); ready-away 0 of 2 (header-only edits leave ready items in work-ready: survey step 4, out of scope). c's ready leg reachable but no longer discriminates (blind also edits 007). d, l1, l2 and h hold. Sandbox `pi` stub built with tests passing (20 passed incl. end-to-end).
  Validation: python3 -m pytest -q scripts/tests/test_pi_sandbox.py 20 passed; lint 0 ERROR; no review run (step not review-ready).
  Next agent:
  - Replan the step's scope: tighten survey.md's "may" (intake draft becomes a map step by merge plus drop) or accept in-place conversion, and decide whether map-mode.md's tracker form and survey step 4's `git mv` for header-only edits come into scope; possibly land the sandbox stub as its own step. Restore the bundle, rerun j, j-away, ready-away and c.
  Recovery: machine-local bundle captured and validated (round-trip tree 9c485fa2); worktree kept until closeout.
  Owner decision 2026-12-20 (triage of open items): land the round 5 wording, the c fixture change and the sandbox `pi` stub as built, with no round 6. In-place conversion of the intake draft in j is accepted; the ready-items away row stays as a recorded miss and, with c's ready leg, is an ideas line; j-away was graded against a wrong criterion (Requirement 7 asked for a map issue, which `map-mode.md` forbids) and is to be regraded, also an ideas line. The concept stays `partial`. Restored from the recovery capture onto master on 2026-12-20.
  Review: changes requested by reviewer at d7243bc3..5aed405c 2026-12-20
  Review: approved by re-reviewer at d7243bc3..1e43d352 2026-12-20
  Gate: pass scripts/gate at 5aed405c 2026-12-20

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (about 15 min estimated for 30) | 1 batch of 30 runs (7 scenarios × 2 arms × 2, plus h with × 2) | paired arms, 2 of 2 bar | all launched together after the sandbox test passes | grade finished arms |

## Notes

- Results files name the old skill (`bc-plan-to-pipeline`). New runs use `bc-draft-to-ready`, but the old rows stay as written (they are historical records).
- Earlier transcripts are in the drain run folder `handoffs/282/r2/`, outside the repo.
- Plan review round 1 (reviewer · anthropic/claude-opus-5-5:medium, changes requested 2026-12-18) led to these changes:
  - The sandbox requirement handles wrapper and symlink installs and has an end-to-end test.
  - The round number is 5.
  - h is rerun for the nested launch.
  - The ready-items away case was corrected and is now run.
  - Added a j-away row.
  - The j trigger yields to the owner-away park.
  - The d and l2 restatements were removed.
  - All edges are accounted for.
- Plan review round 2 (reviewer · anthropic/claude-opus-5-5:medium, changes requested 2026-12-18; a new path, not a failed fix): the end-to-end test did not reproduce the wrapper's `PATH` change, so a stub placed before launch could pass the test and still fail on the host.
  - The fake wrapper now prepends `PATH`.
  - The ready-items away case has a row.
  - The harness names the current skill.
  Per the review-loop stop rule, round 3 checks only these named fixes.
- Evidence: `~/.local/state/bc-swarm/2026-12-18-plan-13-drafts/scout-d.md` § 296.
- Survey-mode observation from this planning session (2026-12-18, Opus 5.5): step 3's "ask no grill question before the picks are stated", together with step 1's grill, led to asking a picks question whose answer was an expected yes, while every later choice was settled from evidence. Not a miss, and no change is planned here.

## Outcome

The survey's map trigger and literal worktree check, the changed c fixture and the pressure sandbox's refusing `pi` stub (20 tests) are on master. Landed on 2026-12-20 as partial by the owner's decision in the triage of open items, on round 5 of 2026-12-18 and with no round 6: d, l1, l2 and h hold; j charts the map in 3 of 3 runs but converts the intake draft in place in 2 (accepted).

Remaining, each an ideas line: j-away was graded against a wrong criterion (it asked for a map issue, which `map-mode.md` forbids) and is to be regraded; a ready item with only a header edit stays in work-ready (survey step 4); c's ready leg no longer separates the arms.
