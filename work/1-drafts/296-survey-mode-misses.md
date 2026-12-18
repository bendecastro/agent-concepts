# Survey mode: the map item, the ready-item leg and three flaky legs

Why: 282 (planning survey mode) deployed as partial by owner choice on 2026-12-18, after two replans and a review-cap hold. On Haiku 5.5 low, the replan 2 round held 17 of 22 scenarios:
- j (chart a map item when a pick still has a question this session cannot settle) missed in all four runs over two rounds.
- c's ready-item leg missed 2 of 2, because the fixture lets the agent leave the ready item alone.
- d, l1 and l2 each missed once under the 2-of-2 bar after holding earlier.
- A consumer also launched a nested `pi -p` reviewer that the sandbox did not hide.

Done when: survey.md's map trigger changes so j holds 2 of 2 with blind still failing; c's ready-item leg is reachable or dropped with the reason; d, l1 and l2 hold 2 of 2; the pressure sandbox stops consumers from launching `pi`, with tests; the failing 2026-12-18 runs stay in the results file.
Stage: next
Blocked by: nothing
Kind: concept
Source: 282-plan-to-pipeline-survey-mode replan 2 round (concepts/bc-draft-to-ready/tests/pressure-survey-mode-results-2026-12-18.md); owner, 2026-12-18
Who else runs this: a tracker-only Go library (no `work/` folder, stub `gh`) where one `draft` issue needs a provider decision that cannot be settled today (it writes `Map: yes` and opens a map issue instead of parking the draft); a project with no ideas file and only two ready items (it writes the literal `Map: no` line and edits the ready items in place).
Planned: bc-draft-to-ready 2026-12-18
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Weight: makes the partial 282 deploy actually hold → wording changes in survey.md steps 2 and 5, one fixture fix, and a sandbox stub for `pi`; no new survey steps
State model: none, instruction text, fixtures and a sandbox launcher; no stored state
Plan review: pending

## Requirements

1. **j (map trigger)**, `concepts/bc-draft-to-ready/body/survey.md` step 5. Put the trigger before the literal ordering line, and make it fire on the act of skipping:
   - If you would skip or park a pick because research, a prototype or an owner choice cannot be settled this session, that is the map trigger: chart the map.
   - A draft the intake filed this session is not an "existing build item".
   - The literal `Map: no, because \`Blocked by:\` …` line applies only when no pick has such a question.
   - Keep the literal line's text unchanged (the owner greps for it).
2. **c (ready leg)**, fixture: change the scenario so ready item 007 is the only place the contradiction can be fixed (007's own acceptance line conflicts with the confirmed behaviour). If no fixture change can make the edit necessary without leaking the answer, drop the leg and record the reason in the results file.
3. **d (owner away)**, survey.md step 2's owner-away bullet: name both places, "your closing reply and the file the project names for owner questions". First check `bc-idea-to-draft`'s Owner away rule, which owns this. If survey.md restates it, point to it instead of copying.
4. **l1 (worktree)**, survey.md step 2: give the check as a literal comparison ("if the two printed paths differ, you are in a worktree").
5. **l2**: keep the strict grading (exact line, no emphasis). No wording change unless the round-7 transcripts show a reason. One miss in a later round under unchanged text counts as variance only if the scenario holds 2 of 2 in a rerun.
6. **Sandbox** (`scripts/pi_sandbox.py`):
   - Resolve the real `pi` program before `bwrap` and launch the consumer from that resolved path.
   - Inside the sandbox, bind a stub that exits non-zero with "pi is not available inside pressure tests" over every `pi` on the child's `PATH`, including `~/.local/bin/pi`.
   - Tests in `scripts/tests/test_pi_sandbox.py`: the generated command contains the stub binds, and the consumer launch path is the resolved program, not `~/.local/bin/pi`. Watch them fail first.
   - Update `docs/guides/pressure-test-harness.md` § Command in one sentence.
7. Read `concepts/bc-draft-to-ready/RELATIONSHIPS.md`. The `loads` edges to `bc-idea-to-draft` (survey, ideas) and `bc-research` (map research steps) keep their meaning. Record that.

## Steps

- [ ] Fix survey wording, the c fixture and the sandbox, then run round 3. Blocked by: nothing. Stories: 1–7.
  Done when `python3 -m pytest scripts/tests/test_pi_sandbox.py` passes. A round 3 is appended to `concepts/bc-draft-to-ready/tests/pressure-survey-mode-results-2026-12-18.md` (earlier rounds kept). Scenarios c, d, j, l1, l2 and the tracker away case are run without and with the skill on anthropic/claude-haiku-5-5 at thinking low (the model the misses happened on), using the current skill name `bc-draft-to-ready`, with the blind arm hidden per AGENTS.md § Test. j, d, l1, l2 and c's ready leg (or its recorded drop) hold 2 of 2, and blind fails j at least once. No consumer transcript shows a successful nested `pi` launch. The frontmatter is updated, and `python3 scripts/lint.py --write-status` then `python3 scripts/lint.py` report 0 ERROR. `.bc-agent/log.md` has one entry.
  Out of scope: other survey steps; map-mode.md beyond what j needs; masking Pi settings and auth (file an idea line if the transcripts show it matters).

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | 1 batch of 24 runs (6 scenarios × 2 arms × 2) | paired arms, 2 of 2 bar | all launched together after the sandbox test passes | grade finished arms |

## Notes

- Results files name the old skill (`bc-plan-to-pipeline`). New runs use `bc-draft-to-ready`, but the old rows stay as written (they are historical records).
- Earlier transcripts are in the drain run folder `handoffs/282/r2/`, outside the repo.
- Evidence: `~/.local/state/bc-swarm/2026-12-18-plan-13-drafts/scout-d.md` § 296.
- Survey-mode observation from this planning session (2026-12-18, Opus 5.5): step 3's "ask no grill question before the picks are stated", together with step 1's grill, led to asking a picks question whose answer was an expected yes, while every later choice was settled from evidence. Not a miss, and no change is planned here.

## Outcome

<Filled when the item is finished or dropped.>
