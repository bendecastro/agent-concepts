# Save in a managed main checkout

For ideas, findings, reports, work items or an approved change that you save in a main checkout whose committed root `AGENTS.md` sets `Sequence coordination: managed-v1`. Another run may be landing or testing there; a commit or a changed file would spoil its result.

Skip this page if your own run holds the checkout (follow that run's steps) or you write only in a linked worktree. Planning a draft after you file it follows `bc-draft-to-ready`'s own check.

Run every command from the main checkout. `<this-dir>` is the folder that holds this page.

## 1. Before your first write

```sh
python3 -I "<this-dir>/checkout_status.py" "$PWD" inspect; git status --short; git rev-parse HEAD
grep -rslxF --include=checkout.txt -- "$(pwd -P)" "${XDG_STATE_HOME:-$HOME/.local/state}/agent-concepts/waiting"
```

- **It prints `{"phase": "idle"}`:** go on. Write, check and commit without stopping for an answer in between.
- **It refuses with `phase idle`, and the only changes are files you wrote earlier:** go to step 2.
- **It says `another writer holds the checkout`:** run it once more. If it still says so, go to step 3.
- **Anything else:** go to step 3. Never repair, initialize or take over the status.

If `grep` prints a path, text from an earlier session waits in that folder. Tell the owner.

## 2. Before each commit

Run the first line of step 1 again and read its answer before you run `git commit`; never put both in one command. A run can start after your first check, and now your own files make the check refuse. Commit only if both are true:

- the refusal says `phase idle` and `dirty checkout`;
- every changed path is yours alone, or is ` M work/sequence.md` (the line's progress; never commit it).

Otherwise go to step 3. If `HEAD` moved since step 1, first check your text and item numbers against the new files. After a commit, start again at step 1 for the next write.

## 3. Wait

Commit nothing, whatever the reason to hurry. Keep the work outside the project:

```sh
umask 077
W="${XDG_STATE_HOME:-$HOME/.local/state}/agent-concepts/waiting/$(basename "$PWD")/$(date +%F)-<slug>"
mkdir -p "$(dirname "$W")" && mkdir "$W" && pwd -P > "$W/checkout.txt" && echo "$W"
```

If the folder exists, use another slug. Put each finished new file in it under the path it is meant for, such as `$W/docs/report.html`. For a change to an existing file, write in `$W/changes.md` which lines to add or remove. Don't copy the whole file: it may change while you wait.

If you had already changed the checkout, take out your changes only:

1. Copy your work to the folder and compare each copy with `cmp`.
2. Unstage your paths: `git restore --staged -- <path>`.
3. Delete a new file once its copy matches. Put back a file that only you changed: `git restore -- <path>`.
4. In `work/order.md` remove just your line, then run `python3 .bc-agent/scripts/work_index.py`.
5. Run `git status --short`. None of your changes may be left.

If a file also holds someone else's change, leave that file and name it. Never stash or reset.

Then tell the owner which run holds the checkout and its phase (or the reason and remedy the command gave, and any changed paths that aren't yours), the folder, and that `save` will finish it. Don't keep checking. Don't post or close anything in a tracker that points at an unsaved file, and don't plan drafts that aren't filed yet.

## 4. When the owner says `save`

1. Check that `checkout.txt` in the folder names this checkout, then do step 1. If it still says wait, leave the folder as it is and name the current run.
2. Read the project as it is now. Give items a new free number and drop anything that has been filed meanwhile.
3. Write, check, do step 2 and commit as the skill you are using says.
4. Only after the commit succeeds, delete that waiting folder.
