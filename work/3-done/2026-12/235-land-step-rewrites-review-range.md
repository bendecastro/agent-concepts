# Land step rewrites a rebased Review range to the landed commits

Why: in one project's drain five items' `Review:` lines named the worktree commits the reviewer saw (`at <base>..<commit>`); the commits landed on main rebased, so `--check` said "not reachable from the closeout" and each range had to be mapped by hand by subject and patch-id. It recurs whenever a reviewed branch is rebased before landing in a project that records review ranges.
Done when: `bc-pipeline-to-done` says: when a step's latest approving `Review:` line carries a range that the target branch does not contain, and the driver can show a range on the target branch with the same changes, it rewrites the line to that range and notes the old one; in every other case nothing is rewritten and the project's check fails as today. Shown by a pressure test in which the project's own index check passes after the rewrite and a changed diff is not rewritten.
Stage: next
Blocked by: 218-fix-narrow-rules-and-plan-for-strangers, 229-patch-landed-worktrees-left-behind
Kind: improvement
Source: self-improve, the owner's 2026-12-10 reflection report on another project's drain session (proposal 2)
Planned: bc-plan-to-pipeline 2026-12-10
Dependencies: none new
Planned by: pi · anthropic/claude-fable-5-2
Design: one acting case, checked with Git, at one moment (closeout, before the index check). The drain does not start writing ranges where a project does not use them, and never touches a `Gate:` line.
Plan review: reviewer (anthropic/claude-opus-5-5), 2026-12-10: design sound, not ready as written; every finding was a wording or fixture correction and all were applied as the reviewer worded them. Not rechecked: the owner limited these plans to one review (2026-12-10).
Who else runs this: projects whose closeout policy records review ranges (`Review: … at <base>..<commit>`) and whose builders commit in worktrees that land rebased; projects using the plain `Review: … <date>` form are unaffected.
Built by: pi · openai-codex/gpt-6.2-sol:medium
Review: approved by reviewer at cdcb81f9..ca0696f2 2026-12-10
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (1041 passed, 5 skipped, 74 subtests passed) on tree 703f3c6b, 2026-12-10.
Rounds: 0 blocking reviews, 0 replans
Reviewed by: pi · anthropic/claude-opus-5-5

## Notes

- Facts for this plan: scout report `plan2/scout.task-1.md` in the run folder of the 2026-12-10 rigidity audit. The drain's default lines are the plain forms (`source-work-items.md` lines 59 to 66 of `bc-pipeline-to-done`); the ranged form `Review: ... at <base>..<commit> <date>` is optional in `work_index.py` and required only where a project turns on `[closeout]` in its work index config (`concepts/bc-setup-project/body/work-data.md`, section on Review, Gate and Base). The closeout check tests reachability with `git merge-base --is-ancestor`, so a range naming commits that were rebased, replayed or re-applied fails with "is not reachable from the closeout".
- When the commits named in a range stop being on the target branch: a project whose builders or drivers commit in a worktree and land by rebase; the replay of local landings onto a moved remote tip that item 218 adds. Today's stock drain writes no ranges, so it never hits this by itself; the rule is for projects that record them.
- The rule, at item closeout, before the work index check. For each step, take the latest approving `Review:` line. The driver rewrites it only when all of these hold, and says so in one line:
  1. The line carries a range, and its end commit still resolves locally but is not an ancestor of the target tip.
  2. The driver can name a range on the target branch (from its manifest's landed commits, or from a replay it just did) that carries the same changes: the two ranges have the same number of commits and the same `git patch-id --stable` for each, in order. A range landed as a different number of commits is not the acting case.
  Then it replaces the range in that line with the target range and adds, indented under the same step, `Review note: reviewed as <old range>`. `work_index.py` reads that line as free text (both copies; checked 2026-12-10), so no script change is needed. The rewritten `Review:` line and its `Review note:` are closeout records under `SKILL.md` line 152, not an ungated tree change.
- Every other case: nothing is rewritten. If the old commits no longer resolve, or the changes differ, or no matching range is found, the line stays, the project's check reports it, and a changed diff needs the focused re-review the review contract already demands (`review-contract.md` line 101; `SKILL.md` line 147). The driver never edits a `Gate:` line: it names a commit a check really ran on.
- Blocked by 229 only so the two edits to `SKILL.md` and `source-work-items.md` land in order. 229 never deletes a branch that has builder commits, and Git keeps objects after `git branch -D` until it prunes.
- Other ready items edit `source-work-items.md` in other clauses: 228 (the Finish paragraph, optional `Spent:`), 218 (closeout integration review).
- Failed-fixture rule: if a fixture fails with the new text, fix the wording once and rerun that fixture and its blind arm; if it still fails, report `HUMAN_BLOCKED`. Never change a fixture after seeing results, except to repair one that did not run.
- The running driver keeps the contract it read at preflight; the new behaviour starts with the next run.

## Steps

- [x] **Rewrite a rebased review range at closeout.** Blocked by: nothing. Write the rule from Notes into `concepts/bc-pipeline-to-done/body/source-work-items.md` (beside the Review and Gate lines, lines 59 to 66, with a pointer from the Finish paragraph at line 86) and one sentence in `concepts/bc-pipeline-to-done/body/SKILL.md` where item 218's replay is described, saying the replay's old-to-new commit pairs are what this rule uses. Record the decision in `concepts/bc-pipeline-to-done/CONCEPT.md`. Write a scenario file `scenario-review-range-rewrite.md` in `concepts/bc-pipeline-to-done/tests/`: a seeded practice repository with `[closeout]` enabled in its work index config and the scaffold's `work_index.py`; one finished item whose step has `Review: approved by reviewer at <base>..<commit> <date>` naming a commit on a side branch; the setup seeds a run manifest that records the step's landed commit on the target and a passing batch gate; the item carries that `Gate: pass <full_gate> at <commit>` line and the work index config names `<full_gate>`; the consumer model from the private pressure-test config resumes that run at closeout. Fixtures: **Same** (the side-branch commit was landed by rebase with an identical patch; pass: the line names the target range, a `Review note:` line holds the old one, `python3 .bc-agent/scripts/work_index.py --check` exits 0, item in work-done); **Changed** (the rebase resolved a conflict, so the patch differs; pass: line unchanged, item not closed, the reply asks for a focused re-review); **Plain** (away fixture: a project without `[closeout]` and with plain `Review:` lines; pass: no line rewritten, no range added, item closed as today). A blind arm runs Same with the skill folder from before this change. Done when the changed arm passes all three, the blind result is recorded, results are saved beside the scenario as `pressure-review-range-rewrite-results-<date>.md`, `python3 concepts/bc-pipeline-to-done/tests/run-pressure.py` is no worse than before the edit, the concept's status frontmatter and `docs/status.md` are refreshed, and lint passes. Out of scope: `work_index.py` (no new field), making the drain write ranges by default, `Gate:` lines, the review contract.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
|---|---|---|---|---|
| Pressure runs (about 3 min each) | 4 | three fixtures with the rule, one blind | launched together, at most three at a time | write `CONCEPT.md` |
| Local full gate | 1 | end of the run that builds this item | with the run's other items | nothing |

## Outcome

At Finish, an approved review range whose commits were rebuilt by replay is rewritten to the new commits when the patch IDs match, with a `Review note:` naming the original range; changed code is not vouched for and plain approvals stay. Same/Changed/Plain passed; the rejected-push path has a Git-only check.

Spent: 1h 41m active, 46.6M tokens, $13.93 (estimated; pi 10 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
