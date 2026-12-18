# Remove finished drain worktrees by saving their leftover diff

Why: One project's drain kept 45 worktrees for a week (the owner's drain run manifest of 2026-12-15, cleanup entry). The archived leftovers show what they were: about 13 plan and replan worktrees, about 20 superseded fix-round attempts, and finished builder copies. `bc-pipeline-to-done` § Release an exact landed copy (since 2026-12-10) already covers a landed builder copy, but nothing covers plan worktrees or superseded attempts, and `bc-safe-runs` says "keep anything dirty". The owner's cleanup did the right thing by hand: save each leftover diff, then remove the worktree.
Done when: `bc-safe-runs`' removal paragraph lets a run remove a dirty worktree whose item is done or whose attempt was superseded, after saving its leftovers to the run folder; `bc-pipeline-to-done`'s closing inventory applies it; a paired pressure test shows a driver removing such worktrees with their patch saved and keeping one whose work is not landed.
Stage: next
Blocked by: nothing
Kind: concept
Source: self-improve (owner reflection report 2026-12-15, proposal 4); replanned in the owner's planning triage 2026-12-16
Who else runs this: a single-developer web app that uses one worktree per feature (a feature branch merged by PR leaves a dirty worktree with a scratch file: saved, then removed); a project with no drain and no run folder (the rule does not fire; worktrees follow `bc-using-git-worktrees` Cleanup unchanged).
Planned: bc-plan-to-pipeline 2026-12-16
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Plan review: pending
State model: none, one closeout action on worktrees whose item state is already recorded in the run manifest
Weight: 45 stale worktrees per busy week (disk, inventory noise, manual cleanup) → one sentence in an existing paragraph plus one closeout pointer; no new script

## Requirements

1. **Rule (agent judgment, 2026-12-16):** add one sentence to the removal paragraph in `concepts/bc-safe-runs/body/SKILL.md`: a dirty worktree whose item is recorded as landed, done or dropped, or whose attempt the manifest records as superseded by a later one, may be removed after saving `git diff <base>` plus its untracked files as a patch in the run folder and recording the patch path in the manifest. Keep everything else as is: unclear status still means keep. Why: the leftovers are drafts of work that already landed in another form, and a saved patch keeps them recoverable.
2. `bc-pipeline-to-done`'s closing inventory points to that sentence for plan, replan and superseded fix worktrees. The existing § Release an exact landed copy stays the path for builder copies.
3. `bc-using-git-worktrees` § Cleanup: account for the edge (it holds the full recipe); add a pointer only if it otherwise contradicts the new sentence.
4. Read the three concepts' `RELATIONSHIPS.md` and account for every edge.

## Steps

- [ ] Write the rule and the closeout pointer, then pressure-test and deploy. Blocked by: nothing. Stories: 1–4.
  Done when the sentence and pointer are in place; lint (with `--write-relationships` and `--write-status`) reports 0 ERROR; paired runs on the pressure-test model (blind hidden per `AGENTS.md` § Test) hold on a fixture with four dirty worktrees, one each of: plan worktree for a done item, superseded fix attempt, finished builder copy, and an attempt whose item is still active. With the rule, the first two are removed with a saved patch recorded in the manifest, the builder copy follows the exact landed copy proof, and the active one is kept and named; away fixture: a plain repository with a merged feature worktree and no drain. Results in `concepts/bc-safe-runs/tests/`; status refreshed; redeployed; `.bc-agent/log.md` entry.
  Out of scope: a cleanup script, changing the exact landed copy proof, `--force` removal, cleaning other projects now.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Paired pressure runs (unknown) | 2 fixtures × 2 arms, up to 3 runs each | Blind must fail, with-rule hold | Both fixtures together | Grade finished arms |
| Full gate (unknown) | 1 | Integrated tree | With other items in the drain | Review the diff |

## Outcome

_To be filled when finished or dropped._
