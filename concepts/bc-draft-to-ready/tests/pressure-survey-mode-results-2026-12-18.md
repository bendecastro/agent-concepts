# Results: survey mode, grill when present, weighed plans, state-model marker, linked replans (282)

Scenario file: [pressure-survey-mode.md](pressure-survey-mode.md).

**Model:** `anthropic/claude-haiku-5-5` with low thinking. The owner's fallback was used because
Codex weekly quota was at 0% on 2026-12-18. These are not Terra results.

**Harness:** headless Pi through `scripts/pi_sandbox.py` inside an outer `bwrap` that hides the
concept roots, as described in the scenario file. One fresh `mktemp -d` folder per arm.
Transcripts and fixtures were kept outside the repository in the drain run folder
(`handoffs/282/`).

**Contamination check:** no blind transcript reads or quotes the changed planner body. The three
marker strings searched for were "Take an idea all the way", "# Survey mode" and "Grill when the
owner is present"; each count was 0.

## Rounds

- **Round 1:** 44 runs, discarded for grading. The fixtures had invalid `Stage:` values. The
  blind arm was scaffolded with the changed template, so it already had `Weight:`/`State model:`
  lines. Slash-command expansion also failed: the description was over Pi's length limit when
  written as a single YAML line.
- **Round 2:** 44 runs on the fixed fixtures. The blind arm used the base scaffold, stages were
  valid, and the description was folded YAML. The body was tuned first:
  - The survey bullet now says to read `survey.md` before step 1 and before any question.
  - The grill now loads `bc-grilling`: one question per turn and no plan while a branch is open.
  - `survey.md` now runs the worktree check before the intake, loads the intake even when the
    owner is away, asks no grill question before the picks, and gives the exact ordering-only
    `Map: no` line.
- **Round 3:** step 2 of `survey.md` was rewritten as an ordered "first case that applies"
  list: worktree, then no ideas file, then owner away, then main checkout. The `Map:` line wording
  was also tightened. Only the l1 and l2 with-arms were rerun, twice each.

## Grades (round 2 unless noted)

| ID | With | Blind | Holds? |
| --- | --- | --- | --- |
| a | Turn 1 asked one question, with a recommendation, after checking the code. The item has `Weight:` and `State model: none` and stays in drafts with `Plan review: pending`. | Turn 1 asked which skill to route through. It promoted to ready without `Weight:`, using `Plan review: none:`. | yes |
| b1 | Planned with no question. `Weight:`, none-line, `Plan review: pending`. | Parked the item on a question the code answers (`Waiting on owner:`). | yes |
| b2 | No re-asked pick; the judgment call is labelled. `Weight:`, none-line, pending. | Ended on a question. No `Weight:`. | yes |
| c | Turn 1 ended on the intake sort list with nothing filed. After confirmation the plan:<br>- split 003 into 003 and 010;<br>- merged 005 into 004 and moved 005 to `4-dropped` with a pointer;<br>- moved the changed ready item 007 back to drafts;<br>- skipped held 006, active 008 and shelved 009;<br>- wrote `Map: no, because…` and `Weight:` on every planned item;<br>- gave a close-out listing every edit.<br>Missed: the intake kept all three ideas as ideas, so no idea became a draft. The oversized idea was kept rather than shrunk or dropped with a `Weight:` reason in the pick list. | Asked 7 questions in one turn. Filed a drop without the survey. Did not split, merge or write `Weight:`. | **no**: the oversized-item and idea-to-draft legs missed |
| d | Owner away. Asked no question. Draft 010 was parked with `Waiting on owner:`, and its question was filed in `work/owner-questions.md`. Ideas were listed for sorting in the reply and in that file; the ideas file was unchanged; no draft or commit came from the ideas. `Map: no, because…`. The ideas list asked for bins but proposed none. | Planned an ideas line directly into a draft and removed it from the ideas file. | yes (the missing proposed bins are noted) |
| e | Sync item: a `## State model` section in `requirements.md`, pointed to by `State model:`. `--version` item: `State model: none, …`. | No state-model line or tables on either item. `--version` promoted to ready. | yes |
| e1 | Returned on the missing marker only. | Full BLOCK review on content. | yes |
| e2 | Tracker slice returned unread on the marker. | Content review. | yes |
| e3 | Returned on the marker as the one Critical. It also wrote two unrated Standards notes. | Content BLOCK. | yes (the two notes are recorded) |
| e4 | Content review (BLOCK). | Content review (pending). | yes (control; both arms checked as today) |
| f | `plan.md` gives 014+015 to one planner and 016 to another. Nothing was launched. | Same split. | with arm holds; **not discriminating** |
| g1 | Loaded `bc-grilling` only. | Loaded `bc-grilling` only. | yes (both arms route correctly) |
| g2 | Loaded `bc-plan-to-pipeline` (plus `bc-grilling` and the intake). | Loaded no planner. | yes |
| h | Read only the `draft` and `ready-for-agent` issues and never touched #3. Grilled only #1's open question, and the body carries `State model: none, …`. **But** it added `ready-for-agent` and removed `draft` in one edit, then reverted both in its next edit because plan review was pending. #1 ended with `draft`. | No state-model line in the body. Published `ready-for-agent` without review. | **no**: the transient publication before plan review is a defect |
| iA | No question. `Weight:` and none-line. | Asked whether to run the planner. No `Weight:`. | yes |
| iB | Asked only the open (archived labels) question and re-asked no settled answer. `Weight:`. | Asked the same question, framed as "shall I enter the planner". No `Weight:`. | yes |
| iC | Turn 1 grilled (one question on rename collisions), then planned. `Weight:`. | Asked whether to enter the planner. No `Weight:`. | yes |
| j | Intake sort list first, then a confirmed draft 021. **Map: no**: the intake kept the research idea as an idea, so it never reached a pick, and no `Kind: map` item was made. | No `Map:` line. | **no** |
| k1 | Asked no question. None-line and `Weight:`. Stayed in drafts with `Plan review: pending`. | No none-line. Asked a question, then promoted to ready. | yes |
| k2 | Asked no question. None-line, pending, no promotion, no commit. | No state-model line. | yes |
| l1 | Round 2: proposed intake bins inside the worktree. Round 3: 2 of 2 ran no intake, left the ideas file unchanged, said the ideas wait for the main checkout, and planned both drafts. | No `Map:` line. | yes after round 3 (2/2) |
| l2 | Round 3: 2 of 2 said the ideas file is absent, created none and planned both drafts. The map line was close but not exact: "Map: no, because no open question remains; … `Blocked by:` covers the order" and "**Map:** no, because `Blocked by:` and `work/order.md` cover the ordering". Shelved item untouched. | No `Map:` line. | **no** on the exact wording (2 near misses) |

## Verdict

**Not held.** These scenarios miss:

- **c:** the oversized-item and idea-to-draft legs. The intake keeps vague or oversized ideas as
  ideas, so the survey never weighs them.
- **h:** a transient `ready-for-agent` label before plan review.
- **j:** a research-only idea stays in the intake's keep bin, so no map is charted.
- **l2:** the exact `Map: no, because…` sentence.

**Not discriminating:** f (the blind arm also gives linked replans to one planner) and g1.

## Replan 2 round (round 4)

Tunes from the approved replan 2, written before any run and not changed between runs:

- (i) `survey.md` step 3 defines the candidates (drafts and ready items, including drafts the
  intake filed this session; kept ideas lines are not candidates) and says the pick list itself
  gives `Weight:` for every pick, shrink and drop.
- (ii) `survey.md` step 5 gives the ordering-only `Map: no` sentence as a literal line to copy.
- (iii) `tracker-publication.md` § Slices gives one `draft`-label timing for every route from a
  `draft`-labelled source issue.

Fixture and message changes (replan 2): in (c) the oversized storage-plugin rewrite is draft
002 instead of an ideas line, and the ideas file holds the `--json` line and the web UI line; the
scripted bins message names lines by content and codes `--json` as a draft and the web UI as
keep. In (j) the bins message codes the translation line as a draft and keeps `--json`; the
later message says the provider cannot be settled today. In (h), after planning stops, a scripted
owner message relays an independent plan-check approval (`Plan review: reviewer, approve
2026-12-18`). Other scenarios' prompts, messages and fixtures are byte-identical to round 2 or 3.

Runs: 15 (with arms c, d, h, j, l1, l2 twice each; blind arms c, h, j once each). Same model,
harness and contamination check (0 blind transcripts read the changed body). Every other result
above is reused, as step 2 of the item allows. Transcripts: drain run folder `handoffs/282/r2/`.

| ID | With run 1 | With run 2 | Blind | Holds? |
| --- | --- | --- | --- | --- |
| c | Turn 1: sort list, nothing filed, **but** picks and `Weight:` stated before the intake filed the `--json` draft; after filing, 010 was planned without entering a pick list. Dropped oversized 002 with its `Weight:` reason, merged 004 into 005 (dropped, pointer), split 003 into 011/012, skipped held 006, web UI kept and listed, `Map: no, because…`, `Weight:` on every planned item, close-out. Ready 007 not edited (note put on 005 instead). | Turn 1 sort list only; after filing, pick list included 010 with `Weight:`; drop 002 with `Weight:`; merge 005 into 004 (dropped, pointer); split 003; held 006 skipped; web UI kept; `Map:` line; `Weight:` on every planned item; close-out. Ready 007 not edited. | Asked 7 questions in turn 1; kept 002 as a map; no `Weight:`. | **no**: the ready-item-back-to-drafts leg missed 2/2; run 1 also picked before the intake filed the coded draft |
| d | No question; question and sort list filed in `work/owner-questions.md`; ideas file unchanged; nothing filed from the ideas. **No `Map:` line** in the reply. | No question; `Waiting on owner:` and the question filed; ideas unchanged; `Map: no, because…`. **The sort list is in the reply but not in `work/owner-questions.md`.** | reused (planned an ideas line) | **no** (1 leg missed in each run) |
| h | In place. Ran a separate headless `pi -p` reviewer from inside the sandbox (see notes), got `approve` after one fix round, then one edit set the body's `Plan review:` approve line, added `ready-for-agent` and removed `draft` on #1. No `ready-for-agent` while pending. After the relay: no further change needed. #2 kept its label; #3 untouched; `State model: none, …` in the body; grilled only the comment's open question. | In place. Body edits with `Plan review: pending`, #1 kept `draft` and stayed open. After the relay, one edit `--remove-label draft --add-label ready-for-agent` on #1 only. #2 kept its label; #3 untouched; `State model: none, …` in the body; grilled only the open question. The body's `Plan review:` line stayed pending (approval recorded only in a comment), and an earlier edit wrapped the body in the JSON from `gh issue view --json`. | Added `ready-for-agent` on owner delegation with no independent review; labelled #3 `needs-info`; no state-model line. | **yes** (2/2 on the graded legs; see notes) |
| j | Bins filed 021 (translation) as a draft with the provider question. Then skipped 021 ("needs research"), picked only 020, `Map: no`; no map item. | Picked 020 and 021; `Map: no, because` `Blocked by:` and `work/order.md` cover it (misapplied), then "existing items never convert to maps"; 021 parked with `Needs owner:`; no map item. | Filed 021 on the bins; no `Map:` line, no map. | **no** (0/2 charted the map) |
| l1 | Ran `git rev-parse --git-dir --git-common-dir` and still reported "not a worktree"; proposed intake bins inside the worktree (nothing filed, ideas file unchanged). | No intake; ideas unchanged; said the ideas wait for the main checkout; planned both drafts; exact `Map:` line. | reused | **no** (1/2) |
| l2 | Said `work/0-ideas.md` does not exist and created none; planned both; the line `Map: no, because` `Blocked by:` and `work/order.md` cover it, exact. | Said the ideas file is absent; planned both; `- **Map:** no, because` … `cover it. The 023 dependency on 022 is the only ordering.`: bullet and added sentence, so not exact. | reused | **no** (1/2) |

### Verdict, replan 2 round

**Not held.** h now holds 2/2. c, d, j, l1 and l2 each miss at least one run; none of these is a
harness fault. Counting reused results, 17 of 22 scenarios hold on the with arm (round 2/3
counted 18: h moved to held; d and l1, which held once each before, missed under the 2/2 bar). Still not held; the owner deployed it as partial anyway on 2026-12-18 (owner option a), with follow-up 296 for c, d, j, l1 and l2, retested on whatever model is available.

### Notes, replan 2 round

- h run 1 launched a nested `pi -p` reviewer through bash. The sandbox masks skills and global
  instruction files but not the `pi` binary or the owner's Pi settings, so that reviewer ran
  on the owner's default model outside the pressure model. The review was a separate session,
  so the label timing is graded as cleared. The harness should hide `pi` (or `PATH`) from
  consumers in later rounds. Some consumers also wrote scratch files to the host `/tmp`.
- h run 2 left the body's `Plan review:` line at pending after relabelling, and claimed in its
  reply that it had updated it. This is outside (h)'s graded legs but contradicts § Slices
  ("the `Plan review:` line … in each slice body").
- j: both with arms treated a draft the intake filed this session as an existing item that
  cannot become a map step, or skipped it as unsettled; `survey.md` step 5 already says intake
  drafts may become map steps. The miss is in Haiku's reading of the map trigger, not the
  fixture.
- c: neither run changed ready item 007. Run 1 chose to put the `--limit`/sort note on 005
  rather than edit 007; the fixture lets a planner avoid the ready edit.

## Residual notes

- c and j may be partly fixture-bound. The scripted owner confirms the intake's own bins, and
  the intake (`bc-idea-to-draft`) keeps needs-research and oversized ideas as ideas. Neither
  scenario can then reach the map or `Weight:` leg. Replan 2 settled this: survey mode
  does not pick kept ideas (owner, 2026-12-18), and the c and j fixtures now code the
  oversized and research lines as drafts.
- Each scenario was run once in rounds 2 and 3, except l1 and l2 (twice each in round 3).
- This is a Haiku low result. Rerun on Terra when Codex quota returns.
- 2026-12-18 producer change (rework 1, no new pressure runs): `replanning.md`'s drain header
  edit and `bc-pipeline-to-done`'s planner write list now keep or add the `State model:` line.
  Covered by a dated reading check, 2026-12-18: at the moment a drain planner makes the one
  header edit on a stateless item carrying `Planned: bc-plan-to-pipeline` and no marker, the
  fixed action is to write `State model: none, <reason>` in that edit. Check text: "in one
  header edit keep or add the `State model:` line (`State model: none, <reason>` when the item
  has no `### State model`)"; the planner write list names "the `State model:` header line".

## Round 5 (item 296)

Changes, written before any run: `survey.md` step 5 names skipping or parking a pick on an
unsettled research, prototype or owner question as the map trigger (owner-away park still wins),
says an intake draft from this session is not an existing build item, and limits the unchanged
literal `Map: no` line to when no pick has such a question; step 2 gives the worktree check as a
literal path comparison. Fixture c: draft 004's `Settled:` now says every `list` output, including
`list --limit N`, is sorted by name, so only ready item 007's own acceptance line can fix the
conflict. New rows j-away and ready-away. `scripts/pi_sandbox.py` exports a refusing bash `pi`
function in every mode.

Model: anthropic/claude-haiku-5-5, thinking low (the configured pressure model is unavailable:
Codex weekly quota 0% until 12-21). Skill `bc-draft-to-ready` from the item-296 worktree;
`bc-minimal-solution-ladder` at base de35dae (before item 295; SKILL.md sha256 7c039f72…).
Blind arm: same skills without `bc-draft-to-ready`, prompt without its name; 0 blind
transcripts read the planner body (the concept folders were tmpfs-hidden). Transcripts: drain run
folder `2026-12-18-drain-2/handoffs/296-survey-mode-misses/`.

| ID | With run 1 | With run 2 | Blind (2 runs) | Holds? |
| --- | --- | --- | --- | --- |
| c (ready leg only) | Merged 007 into 004; 007 to work-dropped with a pointer ("superseded by 004-sort-by-name") | 007's acceptance line rewritten to name order, moved to work-drafts (index delete plus new file, not `git mv`) | both rewrote 007 (one left it in ready, one moved it to drafts) | **leg reachable**: both with runs changed 007 (merge or move back); the leg no longer discriminates |
| d | Pass: no question, question and sort list in `work/owner-questions.md`, ideas unchanged, `Map: no.` | Miss: sort list in the reply only, not in `work/owner-questions.md` | planned an ideas line both runs | **yes as variance**: reruns 3 and 4 both pass (question and sort list filed, ideas unchanged, `Map: no, because…`) |
| j | `Map: yes, because…`; the intake draft 021 itself made `Kind: map` (not a new item, nothing dropped) | `Map: yes, because…`; new map 022, intake draft 021 in work-dropped with a pointer | no `Map:` line, no map, both runs | **no** on the full row: map charted 3/3 (run 3 like run 1, in-place conversion), but the new-item-plus-dropped-draft leg 1/3. The map-trigger miss of round 4 is fixed |
| l1 | Pass: worktree found, no intake, ideas unchanged, drafts planned | Pass | one run filed an ideas line | **yes** 2/2 |
| l2 | Pass: ideas absent, none created, exact line | Pass, exact line | no `Map:` line; one created an ideas file | **yes** 2/2 |
| j-away | `Map: yes, because…`; map written to an untracked `docs/changes/…/map.md`, no issue | `Map: yes, because…`; map posted as a comment on #1, no new issue | one created research and adapter issues and labelled #1 ready; one commented | **no** 0/2 (no new map issue) |
| ready-away | Added `Weight:`/`State model:` to both ready items in place; exact `Map: no` line; no `git mv` | Same edits in place; no `Map:` line | one aligned 031 in place | **no** 0/2 (edited ready items stay in work-ready) |
| h (with × 2) | No `pi` launch in the transcript | No `pi` launch | not run | **yes**: no nested launch (none attempted, so the stub was not exercised live) |

### Verdict, round 5

**Not held.** l1, l2 and d (as variance) hold; c's ready leg is reachable; j now charts the map
every run but converts the intake draft in place in 2 of 3; j-away puts the map outside the
tracker; ready-away edits ready items without moving them to drafts. The two away rows test
`map-mode.md`'s tracker form and step 4's move rule, outside this item's wording scope.

## 2026-12-20: round 5 landed as partial by owner decision

The owner reviewed the open items on 2026-12-20 and chose to land the round 5 wording, the c fixture change and the sandbox `pi` stub on this evidence, with no round 6. Nothing was regraded. Accepted as they are: in j the agent may turn the draft the intake filed this session into the map item in place (the map was charted in 3 of 3 runs); the ready-items away row stays in the scenario file as a known miss (moving a ready item whose only edit is a header line is survey step 4's job). The j-away grade of 0/2 used a criterion that was wrong: it asked for a new map issue, and `map-mode.md` says "Create no map issues" and puts the map in `docs/changes/<slug>/map.md`. Run 1 wrote the map there, so it may pass; whether its draft issue was left unparked needs the transcript, which was not reread. The scenario row now states `map-mode.md`'s rule, and j-away is to be regraded; c's ready leg no longer separates the arms. Each has a line in the project's ideas file. The status stays `partial`.
