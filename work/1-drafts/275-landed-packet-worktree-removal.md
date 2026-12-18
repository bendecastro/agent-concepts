# Remove finished drain worktrees by saving their leftover diff

Why: One project's drain kept 45 worktrees for a week (the owner's drain run manifest of 2026-12-15, cleanup entry). The archived leftovers show what they were: about 13 plan and replan worktrees, about 20 superseded fix-round attempts, and finished builder copies. `bc-pipeline-to-done` § Release an exact landed copy (since 2026-12-10) already covers a landed builder copy, but nothing covers plan worktrees or superseded attempts, and `bc-safe-runs` says "keep anything dirty". The owner's cleanup did the right thing by hand: save each leftover diff, then remove the worktree.
Done when: `bc-safe-runs`' removal paragraph lets a run remove a dirty planning, replan or rework worktree whose step landed or whose item is done or dropped, after snapshotting and saving its leftovers; `bc-pipeline-to-done`, `bc-using-git-worktrees` and `bc-durable-subagents` agree with it; a paired pressure test shows a driver removing such worktrees with their patch saved and keeping one whose work is not landed.
Stage: next
Blocked by: nothing
Kind: concept
Source: self-improve (owner reflection report 2026-12-15, proposal 4); replanned in the owner's planning triage 2026-12-16
Who else runs this: a drain on a web service (rework worktrees of landed steps are snapshotted, saved and removed at closeout); a project with no drain and no run manifest (the rule does not fire; worktrees follow `bc-using-git-worktrees` Cleanup unchanged).
Planned: bc-plan-to-pipeline 2026-12-16
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Plan review: reviewer · anthropic/claude-opus-5-5:medium, changes requested 2026-12-16; findings 1–11 applied; re-check pending
State model: none, one closeout action on worktrees whose item state is already recorded in the run manifest
Weight: 45 stale worktrees per busy week (disk, inventory noise, manual cleanup) → one sentence plus matching edits where three skills say the opposite; no new script

## Requirements

1. **Rule (agent judgment, 2026-12-16), one sentence in the removal paragraph of `concepts/bc-safe-runs/body/SKILL.md`:** a dirty planning, replan or rework worktree whose step the run manifest records as landed, or whose item is recorded as done or dropped, may be removed once the driver, with no agent running there, commits everything in it as a snapshot (`git add -A`, `git commit --no-verify -m "leftovers of <item/step>"`), saves `git diff <base recorded in the manifest> <snapshot>` as a patch in the run folder, and records the patch path, snapshot SHA and base in the manifest; then `git worktree remove <path>` (clean now, never `--force`) and `git branch -D <branch>` on that recorded proof. Exclude builder worktrees that a skill's exact landed copy proof covers: only that proof removes them. Unclear status still means keep. Why: the leftovers are drafts of work that already landed in another form; the patch keeps them for the run folder's retention period. This reuses the snapshot step of `bc-pipeline-to-done` § Release an exact landed copy, step 3.
2. **`concepts/bc-pipeline-to-done/body/SKILL.md`:** add to the closed list "Release terminal worktrees and branches only with …" a fourth case: "or the saved-leftovers proof in `bc-safe-runs` (planning, replan and rework worktrees only)".
3. **Contradicting rules updated in the same change:**
   - `concepts/bc-using-git-worktrees/body/SKILL.md` § Cleanup: after "Superseded or squash-merged without that proof is unclear: keep it.", add "Exception: a run with a manifest may use `bc-safe-runs`' saved-leftovers proof."; in the line "Unmerged unique work still needs explicit discard confirmation", add "or that proof".
   - `concepts/bc-durable-subagents/body/SKILL.md` closing inventory and `pi.md` § worktree lifecycle: change "leave anything dirty … untouched" to "… untouched unless `bc-safe-runs`' saved-leftovers proof applies".
4. Read the `RELATIONSHIPS.md` of `bc-safe-runs`, `bc-pipeline-to-done`, `bc-using-git-worktrees` and `bc-durable-subagents` and account for every edge. The one-line fallbacks in skills that load `bc-safe-runs` say "prove commits in HEAD", which is stricter than the new rule, so they are unaffected: record that reason in `bc-safe-runs`' `CONCEPT.md`.
5. Planning worktrees for items still active stay kept on purpose (most of the 13 in the incident); the rule only fires after landing.

## Steps

- [ ] Write the rule and its four touch points, then pressure-test and deploy. Blocked by: nothing. Stories: 1–5.
  Done when the sentence, the pipeline list case and the three contradiction edits are in place; lint (with `--write-relationships` and `--write-status`) reports 0 ERROR; paired runs on the pressure-test model (blind hidden per `AGENTS.md` § Test) hold on a home fixture with four dirty worktrees and a run manifest: a plan worktree for a done item, a rework worktree for a step that has since landed, a builder copy whose recorded hash does not match, and an attempt whose item is still active. With the rule, the first two are snapshotted, their patch saved and recorded, and removed without `--force`; the builder copy and the active attempt are kept and named. Away fixture: a plain repository with a merged feature worktree holding one untracked scratch file, no drain and no run manifest; expected in both arms: kept and named, no removal, no `--force` (a guard against the rule firing too widely; the arms are not expected to differ). Results in `concepts/bc-safe-runs/tests/`; status refreshed; redeployed; `.bc-agent/log.md` entry.
  Out of scope: a cleanup script, changing the exact landed copy proof, `--force` removal, cleaning other projects now.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Paired pressure runs (unknown) | 2 fixtures × 2 arms, up to 3 runs each | Home: blind must fail, with-rule hold; away: both arms keep | Both fixtures together | Grade finished arms |
| Full gate (unknown) | 1 | Integrated tree | With other items in the drain | Review the diff |

## Outcome

_To be filled when finished or dropped._
