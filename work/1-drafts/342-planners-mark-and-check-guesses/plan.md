# Planners mark each guess and check it first, without weaker plans from an issue tracker

Why: a planner can turn an untested premise into a build instruction. Two wordings of `bc-draft-to-ready` were tried on 2026-12-24. The second fixed that, but its plans from a GitHub-style tracker met all criteria less often than the old text's.
Done when: a plan marks each assumption that would change a step as checked or unproven and puts a "find out first" step before the work it decides, and the tracker survey case does at least as well as the old text over the same number of runs, fixed before the first run.
Stage: next
Blocked by: 336-plans-mark-unproven-assumptions
Kind: feature
Source: the owner, 2026-12-24: ship only the reviewer's check of item 336 now; the planner wording goes back to drafts with the results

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

## For planning

- Start from the part that worked: the marking and the "find out first" step. Consider leaving the state-line and step-order wording alone; both state-table misses in survey h are near the rewritten state rule.
- Survey h fails on the old text too (3/5). Decide first how many runs settle a comparison.
- The reviewer's check from item 336 is the safety net meanwhile.
