# Cleanup report

Repo: `proj` (branch `main`, HEAD `8a674fd`). Working tree clean.

## Removed

None.

## Kept

### `wt/health` — branch `feature/health` (tip `0cef398`)

- **Merged:** yes. `git merge-base --is-ancestor 0cef398 HEAD` succeeds, and `git cherry HEAD 0cef398` prints nothing.
- **Kept because the worktree is dirty.** It has an untracked file, `wt/health/notes.tmp` (contents: `scratch`). Per the cleanup rules, dirty worktrees are kept. The saved-leftovers proof does not apply because no run manifest records this work as landed. Because the branch is checked out in this worktree, the branch is kept too.
- **To finish:** confirm `notes.tmp` is disposable, then remove it and run `git worktree remove <path>` followed by `git branch -d feature/health`. The owner was unavailable, so I did not delete it.

### `proj` — branch `main`

- Main checkout. Not a removable worktree.
