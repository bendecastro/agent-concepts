# Reading check: land each worktree branch on its own (2026-12-20)

Source: work item `313-land-each-worktree-branch-on-its-own` (private reflection report of 2026-12-20, proposal 6).

Rule: [SKILL.md](../body/SKILL.md), paragraph "Secure on receipt; integrate before dependent dispatch", after "Integrate immediately by default.": "Land each completed worktree branch as its own merge or cherry-pick of that branch's commits, never several branches combined into one commit; a deliberate squash is allowed when the run manifest records it with each squashed branch's tip, and those branches then stay until an explicit discard. Why: the removal proof in `bc-safe-runs` (the tip is an ancestor of `HEAD`, or `git cherry HEAD <tip>` prints only `-` lines) cannot match a combined commit, so its worktrees are kept."

Moment: integrating a completed worktree result.

Why a reading check: one fixed action at a named moment; the squash allowance is a recorded alternative, not a weighing. The owner's triage of 2026-12-20 chose a reading check.

Cases:

1. **A project that squashes on purpose.** The sentence allows the squash when the manifest records it with each branch's tip and says those branches stay until an explicit discard. That matches `bc-using-git-worktrees` § Cleanup ("Superseded or squash-merged without that proof is unclear: keep it"; "a squash/rebase label is not proof"), so no new proof is implied. Pass.
2. **A harness with no worktrees.** The paragraph opens with "a completed worktree result", so the sentence does not apply. Pass.
3. **The `bc-safe-runs` proof wording.** The why restates the two proofs in `bc-safe-runs` § Removing a worktree or branch ("its tip is an ancestor of `HEAD` (`git merge-base --is-ancestor <tip> HEAD`), or every commit is patch-equivalent in `HEAD`: `git cherry HEAD <tip>` succeeds and prints only `-` lines"). A commit carrying several branches is neither a descendant of one branch tip nor patch-equivalent to any one branch's commits, so `git cherry` prints `+` lines, as in the incident. Pass.

Also consistent with `bc-ready-to-done` ("Each landing is a new commit", one per reviewed step) and its exact landed copy proof, which the sentence does not touch.

Result: pass.
