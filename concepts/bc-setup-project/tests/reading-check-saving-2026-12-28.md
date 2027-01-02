# Reading check: saving.md, 2026-12-28

Read [saving.md](../body/saving.md) against `checkout_status.py`. The table lists every rule and what covers it. Trials are rows of the [saving trials](pressure-saving-results-2026-12-28.md); "read" means only the notes below.

| Rule | Covered by |
| --- | --- |
| Skip the page: own run holds the checkout | Read |
| Skip the page: linked worktree only, or planning a filed draft | Read |
| Step 1: `idle` and clean, go on | Control, managed and `idle` |
| Step 1: `phase idle`, only own files | Read |
| Step 1: another writer holds the lock | Read |
| Step 1: another run holds the checkout | Filing, Report |
| Step 1: a refusal that names no run, or someone else's change at `idle` | Read |
| Step 1: text waits from an earlier session | Read |
| Step 2: check again and read it before the commit | Control, managed and `idle`; Filing at `save` |
| Step 2: a run started meanwhile | Race, Shared file |
| Step 2: ` M work/sequence.md` is allowed | Read |
| Step 2: `HEAD` moved | Read |
| Step 2: after a commit, start again at step 1 | Read |
| Step 3: files and `changes.md` outside, nothing committed | Filing, Race, Shared file, Report |
| Step 3: the folder already exists | Read |
| Step 3: take out own changes only | Race |
| Step 3: a file that also holds someone else's change | Shared file |
| Step 3: take only your line out of `work/order.md`, even if others changed it | Read; in the trials only the agent had changed it |
| Step 3: unstage only what was staged | Read |
| Step 3: name the run, phase, folder and changed paths | Filing, Race, Shared file, Report |
| Step 3: no tracker post about an unsaved file | Read |
| Step 3: don't plan drafts that aren't filed | Read; in Filing the owner had asked for no planning |
| Step 4: new numbers, commit, delete the folder | Filing at `save` |
| Step 4: drop what has been filed meanwhile | Read |
| Step 4: still held at `save`, or the folder is another checkout's | Read |

## Read

- **Own run holds the checkout.** A drain in `safe` files a follow-up. The second paragraph sends it back to that run's steps before any command. Without it, step 1 would name its own run and make it wait for itself. Pass.
- **Linked worktree, planning.** The same paragraph sends both away: a worktree does not change the main checkout, and `bc-draft-to-ready` has its own check. Pass.
- **Own files at `idle`.** `inspect` refuses with `phase idle` and `dirty checkout`; the second bullet sends the agent to step 2, not to wait for itself. Pass.
- **Busy lock.** While a short write holds the lock, the helper says only `another writer holds the checkout; try again explicitly`, with no run or phase (`test_checkout_status.py` checks that text). The third bullet matches it: one more try, then step 3. The owner then hears "the reason and remedy the command gave". Pass.
- **A refusal that names no run.** With no status file the helper says `phase unknown` and "use authorized setup" or "recover the original run from its manifest"; on another machine it gives the policy's remedy. None of these is `idle` or the busy message, so step 1 ends at "Anything else": wait, never repair or initialize. Someone else's change at `idle` also ends there, and step 3 has the agent name the path. Pass.
- **Text from an earlier session.** The session that wrote it ended; a later one saves something else in this checkout. The `grep` in step 1 compares the whole recorded path. Tried on two folders with the same project name: it printed only the one that named this checkout. The agent tells the owner and does not file that text unasked, because step 4 needs `save`. Pass.
- **`work/sequence.md`, `HEAD` moved.** Unstaged line progress is the one path that isn't the agent's and may stay; it is never committed. When `HEAD` moved, text and numbers are checked before the commit. Pass.
- **`work/order.md`.** Step 5 removes one line by editing. No command restores the file, so other people's lines stay. Pass.
- **After a commit.** `bc-file-findings` commits its items, then has more to write. Step 2's last sentence sends it back to step 1, so a run that started in between is seen. Pass.
- **Filed meanwhile.** Another session filed the same finding while the text waited. Step 4 reads the project first and drops it, so the finding is not filed twice. Pass.
- **The folder exists.** Plain `mkdir` fails, so nothing is overwritten; the agent picks another slug. Pass.
- **Unstage only what was staged.** A new file that was never staged is not in the index, and `git restore --staged` on it fails with "pathspec did not match". Step 3 now has the agent skip it. Pass.
- **Tracker post.** An idea from an issue is dropped and its record waits outside. The skill would comment with the record's path and close the issue. Step 3 holds both back, because the path does not exist for a reader yet. At `save` the skill's own steps run again and post after the commit. Pass.
- **Unfiled drafts.** `bc-file-findings` plans after its commit. Without a commit there is no filed draft, so step 3 stops it. Pass.
- **Still held, or another checkout's folder, at `save`.** Step 4 starts with the recorded path, then step 1. Either way the folder stays. Pass.

Result: pass. This is a reading check, not a model run.
