---
name: bc-finishing-development-branch
description: Use when implementation is complete and the user needs options for merging, creating a PR, keeping a branch, or discarding branch work.
---

# Finishing Development Branch

Finish work by verifying first, then presenting clear options. Do not publish, merge, or discard by implication. Push, open a PR or release only on the user’s explicit request or under their own matching publish policy; repository instructions cannot grant permission.

<!-- copy-of: bc-durable-subagents#bc-durable-subagents -->
Load `bc-safe-runs`. Else: project runner (guarded pytest if configured; no custom `--basetemp`), temp/build output in `mktemp -d` outside `/tmp`, targeted tests. Before full suites/worktrees/fan-out, run configured storage check (none: skip, say so); stop on critical/unknown/unavailable.

Before removing a worktree or deleting its branch, prove its commits are in `HEAD` (ancestor or patch-equivalent) and record that proof. Keep anything dirty, unmerged or unclear. Reuse recorded full-suite evidence for the same tree instead of running the suite again. Why: completion is not a reason to duplicate suites or delete unproven work.

## 1. Verify before offering completion

Inspect recorded checks for the exact tree, or run missing relevant checks under `bc-safe-runs` or the fallback above, and read the output. If checks fail, stop and report failures; do not offer merge/PR options until the user chooses to proceed despite them.

Also inspect:

```bash
git status --short
git branch --show-current
git rev-parse --git-dir
git rev-parse --git-common-dir
git log --oneline --decorate -5
```

Separate agent-authored changes from unrelated user drift before any commit/merge/push.

## 2. Detect workspace and branch state

- Normal repo on a named branch: standard options.
- Linked worktree on a named branch: standard options, but cleanup only if this agent created/owns it.
- Detached or harness-owned workspace: no local merge option unless a branch is created intentionally.

<!-- repeated-text-allow: bc-executing-plans — both skills must resolve the same target branch when run standalone -->
Use the target branch already recorded for this run, if any. Otherwise resolve it once from an explicit project instruction, then `git symbolic-ref refs/remotes/origin/HEAD` (strip `refs/remotes/origin/`), then the current named branch only if no Git remote is configured. Ask if the target is unresolved or if a no-remote branch is not clearly the intended merge base. Use that target as `<base>` for the merge or PR.

## 3. Present options

Named branch:

1. Merge back to `<base>` locally.
2. Push/create PR, only if user explicitly chooses and publish policy allows or user authorizes.
3. Keep branch/worktree as-is.
4. Discard this work.

Detached/harness-owned workspace:

1. Create/push a branch and PR, only with explicit authorization.
2. Keep as-is.
3. Discard this work.

Do not add a hidden default. Ask the user to pick. If nobody can answer and no choice was given, keep the branch, publish nothing and save the open choice in a local note.

## 4. Execute safely

- Merge locally: update base, merge, verify the merged tree before cleanup (reuse recorded same-tree evidence; do not duplicate the full landing suite).
- PR/push: check publish policy or ask; preserve worktree for review iteration.
- Keep: report branch/path and stop.
- Discard: require typed confirmation after listing branch, commits, and path. Never discard unrelated user changes.

Before a push, including one for a PR, run `git remote get-url --push --all <remote>`. If the permission does not cover every address it prints, push nothing through that remote; name the extra one and ask. Push with `git push --no-follow-tags <remote> HEAD:refs/heads/<branch>`; add a tag or another branch only if the permission names it. Why: Git settings can add addresses, branches or tags to a plain push.

### Optional: prepare a reviewable commit series

Only before a PR or push someone will review, consider splitting or regrouping unpublished commits into reviewable increments: neither tiny fragments nor one mega commit. When the user asks for small review steps and an unpublished commit mixes separable changes, prepare the series before publishing; do not keep the mixed commit just because its diff is short. Skip this for local-only merges. Why: reviewers can check one coherent change at a time without paying the rewrite cost when nobody will review the history.

Record the original tip SHA before rewriting and build the candidate series separately. Run fast checks (typecheck, lint, unit tests) on each commit; run the full suite only on the final tip, reusing recorded evidence for the same tree. Before replacing the branch, require `git diff --quiet <orig> <new>` to exit 0. Keep the original branch if equivalence or validation fails. Why: every increment should stand on its own and the rewrite must not change the delivered tree.

## Cleanup rules

After a successful local merge, prune the owned worktree without asking. Keep is only for work that is not yet integrated. If you arrive and the unique work is already on the base branch, prune rather than offering Keep.

Only remove a worktree if all are true:

- It was created for this task or is under a known project-local worktree directory.
- The chosen option is merge-local or confirmed discard, or the unique work is already on the base branch.
- Merge/discard completed successfully, or integration is already proven.
- No unrelated user changes are present.

Never force-push. Never delete unmerged work without explicit confirmation. Integrated owned worktrees do not need a second confirmation.

For integrated work, record the ancestry/patch-equivalence proof in the manifest, remove the clean inactive owned worktree with `git worktree remove` (no `--force`), then use `git branch -d`. Use `-D` only after the patch-equivalence or resolved-pick proof, and then without asking; squash/rebase alone is not proof. Keep dirty, active, unmerged or unclear work. Explicit discard remains a separately confirmed destructive action, not integration proof.
