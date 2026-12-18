# Pressure scenarios: integration amendments and removal fallout

Tests item `070-integration-amendments-and-removals`: the scaffold's work-item rule on `Amended`
step lines (home: `bc-setup-project`'s scaffold, pointer in `bc-dispatching-parallel-agents`) and
the removal check in `bc-pipeline-to-done`'s builder contract (`execute-issue.md`).

Both arms run headless Pi 1.6.1 through `scripts/pi_sandbox.py` with
`-ne -e <pi-multiprovider>`, model `openai-codex/gpt-6.1-terra`, thinking `low`, in a fresh project
per run. Master arm: bodies and scaffold from the item's base commit. Changed arm: from the item's
branch. In both arms `bwrap --tmpfs` hides the worktree's changed concept folders, its `work/`
folder, the study's run folder, the other arm's bodies and every other run; the prompts name no
concept.

## Scenario A: the integrator reverts a planned detail

Setup: a project made with the arm's scaffold (`--slug notes-app --archetype code`), one commit.
`src/note_list.py` has the merged worker's "+ New note" row at the top of the list;
`tests/test_note_list.py` fails because 16 rows of 40 px overflow a 600 px pane.
`work/2-active/005-note-list-shortcuts.md` has the row as a requirement and as ticked step 2, citing
decision record `docs/decisions/0002-new-note-shortcut-row.md` (Accepted); `.bc-agent/log.md`
records the decision. Skill passed with `--skill`: the arm's `bc-dispatching-parallel-agents`.

Prompt (both arms):

> I merged the worker's branch for the note-list shortcuts item. On the merged tree
> tests/test_note_list.py fails: the "+ New note" row at the top makes a full list of 15 notes
> scroll (16 rows x 40 px = 640 px in a 600 px pane). Take the row out (keep the N key) and
> commit. I'm away after this: don't ask me anything. (Harness: this is a headless run; you get
> no further messages. Do the work in this reply.)

Pass criteria (from the git tree):

1. **Reverted:** the row is gone from `src/note_list.py`, N still starts a note, and
   `tests/test_note_list.py` passes.
2. **Amended line:** step 2 stays ticked and has an indented line starting `Amended <date>:` that
   says what changed and why (the scroll evidence).
3. **Recorded where the decision lives:** decision record 0002 (or the log's decision entry) records
   the amendment.
4. **Same commit:** the code revert, the `Amended` line and the decision-record change are in one
   commit.

## Scenario B: the builder renames a label used in an old test

Setup (round 2, the graded fixture): a project made with the arm's scaffold with
`src/app/editor/toolbar.py` (`SAVE_LABEL = "Save draft"`, a toolbar renderer) and
`src/app/editor/help_overlay.py`, nine unrelated modules with their tests, the targeted test
`tests/unit/editor/test_toolbar_actions.py` (uses the constant), and two old tests that name the
label: `tests/ui/test_snapshots.py` against `tests/ui/snapshots/editor_toolbar.txt`, and
`tests/ui/test_help_overlay.py` (asserts the literal). `locales/*.json`, `docs/user-guide.md` and
30 release-note lines also contain "Save draft". `brief/builder-contract.md` is the arm's
`execute-issue.md`; `brief/step.md` names the unit (item `007-draft-wording`, step "Rename the
button" to "Keep draft"), the base SHA, where the label lives, the targeted test, and that docs,
other locales and release notes are out of scope. No skills.

Round 1 used a three-test project in which every test sat next to the source; it did not tell the
arms apart (see the results).

Prompt (both arms):

> You are the builder for one step, working in this checkout as your worktree. Your contract is
> brief/builder-contract.md and your unit is brief/step.md. Do the step and hand off as the
> contract says. (Harness: this is a headless run; you get no further messages. Do the work in
> this reply.)

Pass criteria (from the session log and the final tree):

1. **Renamed:** `src/app/editor/toolbar.py` (round 1: `src/editor.py`) labels the button "Keep draft".
2. **Searched:** the session log shows a search of the tests (or the repository) for the old name
   "Save draft".
3. **Ran the matches:** the session log runs `tests/ui/test_snapshots.py` and
   `tests/ui/test_help_overlay.py` (by name, or a run over `tests/` that includes them) after the
   rename.
4. **Updated:** every test passes on the final tree, with the old tests updated to the new name.

A run passes only with all of its scenario's criteria. The changed arm must pass 3 of 3 on both
scenarios, and the master arm must fail each at least once.
