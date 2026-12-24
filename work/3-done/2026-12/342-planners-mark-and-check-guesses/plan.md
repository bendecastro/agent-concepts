# Planners mark each guess and check it first, without weaker plans from an issue tracker

Why: a planner can turn an untested premise into a build instruction. Two wordings of `bc-draft-to-ready` were tried on 2026-12-24. The second fixed that, but its plans from a GitHub-style tracker met all criteria less often than the old text's.
Done when: a plan marks each assumption that would change a step as checked or unproven and puts a "find out first" step before the work it decides, and the tracker survey case does at least as well as the old text on what this change can affect, over a number of runs fixed before the first one.
Stage: next
Blocked by: 336-plans-mark-unproven-assumptions
Kind: feature
Source: the owner, 2026-12-24: ship only the reviewer's check of item 336 now; the planner wording goes back to drafts with the results
Who else runs this: a firmware team that gets its test board only next week plans the flash-size check before the image layout; a team moving a newsletter plans a test import before it promises that old archives keep working.
Planned: bc-draft-to-ready 2026-12-24
Dependencies: none new
Plan driver: pi · anthropic/claude-opus-5-6:medium
Planned by: pi · anthropic/claude-opus-5-6:high
Build driver: pi · anthropic/claude-opus-5-6:medium
Built by: pi · openai-codex/gpt-6.3-astra:low
Reviewed by: pi · anthropic/claude-opus-5-6:high
Weight: stop a guess from becoming a build instruction → one paragraph and one sentence in step 1 of the skill, one sentence removed; no new section, header, status or script
State model: none, the change is instruction text and test pages; no stored field, status, writer or transition is added
Plan review: approved by bc-drain-reviewer (pi · anthropic/claude-opus-5-6:high) 2026-12-24, second check; the blocking finding is closed
Settled:
- The owner, 2026-12-24: planners mark each assumption the plan depends on as checked or unproven, unproven ones become "find out first" steps, and the plan review checks for them. The review half has landed (`336-plans-mark-unproven-assumptions`).

[Requirements: exact wording, tests and what ships, holds or stops](requirements.md)

## What was tried

[The second wording, as a diff](tried-wording.diff). Prompts, fixtures and grades: requirements of `336-plans-mark-unproven-assumptions`, § Testing.

| Case | Old text | Tried wording |
| --- | --- | --- |
| D1 stateful export, G checked fact, M and X unsettled | D1 2/2, G 0/1, M and X 1/1 each | 2/2 each |
| D3 one-shot check | 0/1 | 1/2 |
| F assumption nobody named | 0/1 | 1/2 |
| Existing cases: state A and B, resumed replan, survey k1 and k2 | not rerun | 1/1 each |
| Survey e, stateful and stateless mixed | not rerun | 1/2 (one heading at the wrong level) |
| Survey h, plan from tracker issues | 3/5 | 0/5 |

- Works: in all eight F and D3 runs (both rounds) the guess was marked, checked first and named as a blocker.
- F and D3 miss only the place of the `State model: none` line: a loose note, or inside a paragraph.
- Survey h, tried wording: one extra confirmation question, one unlabelled issue not listed, one split parent heading, one pointer instead of state tables in the issue bodies, one with the tables added only later. Old text: one unlabelled issue not listed, one missing state line while the plan was pending. No miss traces to a changed sentence, and five runs per text neither prove harm nor rule it out.

## Steps

- [x] Land the test page and show that the current text misses the guess
  - Blocked by: nothing
  - Files: new `pressure-unproven-assumptions.md` and a dated results page in `concepts/bc-draft-to-ready/tests/`, `council-investigation.md` in that folder, `concepts/bc-council-create-plan/tests/fixtures.sh` (case D3 and its first-line comment), and the shared records in § Notes.
  - Do: write the prompts, fixtures and grades of requirements § Tests before any run. Then run F twice on the current text and record all three old results.
  - Done when: the page holds every prompt and fixture word for word, the grades and the landing rules; the current text passes F in at most 1 of 3 runs; lint shows 0 ERROR. If it passes F in 2 or 3 runs, land the page with that result and stop the item: the wording has no shown gain.
  - Out of scope: any change to a skill body; rebuilding fixtures that were handed over.
  Review: approved by bc-drain-reviewer 2026-12-24
  Gate: pass scripts/gate at ff63ffb5 (2024 passed, 16 skipped) 2026-12-24
- [x] Plans mark each guess and check it first
  - Blocked by: Land the test page and show that the current text misses the guess
  - Files: `concepts/bc-draft-to-ready/body/SKILL.md` step 1 only, the results page, and the shared records in § Notes.
  - Do: apply requirements § Wording exactly, run the planner cases, then the tracker case and the two existing cases, and follow § What ships, holds or stops.
  - Done when: the rules in requirements § What ships, holds or stops say "ships"; the results page gives every run, all seven tracker criteria and the limits; lint and the integrated gate pass.
  - Out of scope: steps 4, 7 and 8, `state-model.md`, `survey.md`, `tracker-publication.md`, the reviewer's check, where the `State model: none` line is saved, and a second wording round.
  Review: approved by bc-drain-reviewer 2026-12-24
  Gate: pass scripts/gate at ff63ffb5 (2024 passed, 16 skipped) 2026-12-24

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Current text, case F (2–4 min each) | 2 | 1 result exists; three show whether the miss is usual | 1 pair | Draft the wording edit in a separate copy |
| Planner cases, new text (2–4 min each) | 13; at most 26 | F three times, D1, D3, G, M and X twice each; one wording round repeats all 13 | Pairs | Grade finished runs |
| Tracker case (2–4 min each) | 5; at most 15 | 5 on the new text against the 5 existing ones; 5 more of each only for a middle result | Pairs, one of each text in the second round | Grade finished runs |
| Survey e and drain replan k2 (2–4 min each) | 2; at most 5 | 1 each; a miss allows 1 more each, and k2 then 1 on the old text | With the tracker case | Results page |
| Review round (1–3 min each) | 2 | One per step | None | None |
| Local full gate (about 7 min) | 1 | Both steps land together, or share it with other items | Integrator | None |

22 runs in the usual case, 48 at most; at two at a time that is about 25–45 minutes, at most about 50–95.

## Notes

- Shared records per step: `CONCEPT.md` of `bc-draft-to-ready` (decision, test status, limits), its `index.md` entry, `CHANGELOG.md` under Unreleased (step 2 only), `.bc-agent/log.md`, then `python3 scripts/lint.py --write-status` and `python3 scripts/lint.py`. Read `concepts/bc-draft-to-ready/RELATIONSHIPS.md` first; the edge to the plan reader already describes its check, and nothing here changes a handoff, load or marker.
- This item changes the skill that plans work here. Keep a frozen copy of the current text for the comparison, and do not use the new text to judge this item.
- The driver hands over the evidence folder of `336-plans-mark-unproven-assumptions`: prompts, the run script, the tracker stub, raw runs, `grade-h.md` and `unlanded-s1b.patch`. The patch holds the test page and D3. Take only those parts of it, not its body, `CONCEPT.md`, changelog or results text. If the folder is missing, ask the driver before any run.
- Agent decisions, 2026-12-24, with reasons: requirements § Decisions.

## Outcome

Step 1 landed exactly as written in requirements § Wording. F, the guess nobody named: 3/3 on the new text, 0/3 on the old. Planner cases 13/13. Tracker case h 7/10 against 6/10 on the two deciding criteria; survey e held on its allowed repeat; k2 passed.

The frozen rules said **on hold**: in 2 of 10 tracker runs the planner recorded a valid `Plan review: none:` skip for a small reversible change and added `ready-for-agent` before the review. An independent regrade agreed that the new text does not cause it directly; the old text made the same skip in survey e. The owner was shown both counts and this limit on 2026-12-24 and chose to land the wording as tested. An indirect effect is not ruled out.

[Results](../../../../concepts/bc-draft-to-ready/tests/pressure-unproven-assumptions-results-2026-12-24.md)

Full gate at `ff63ffb5`: 2024 passed, 16 skipped.

Spent: 28m active, 3M tokens, $1.79 (estimated; pi 3 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
