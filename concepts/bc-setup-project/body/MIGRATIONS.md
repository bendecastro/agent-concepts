# One-time migrations

This file holds procedures for an existing initialized vault. It is a human-facing reference, not
an injected agent instruction. The scaffold remains additive: it creates the new form for a new
vault and reports a manual upgrade note for an existing one, but it does not rewrite live files without an explicit migration.

Replace `<skill-dir>` with the folder containing this guide and the installed `bc-setup-project`
`SKILL.md`. For wiki commands, set `wiki_skill_dir` using the sibling lookup before step 9 in
[SKILL.md](SKILL.md). These commands require `bc-wiki-maintain`.

## Which migrations may apply?

Read `.bc-agent/.scaffold-version` for the agent-concepts version used to create the project.
Sections that arrived after that version may apply; projects without a stamp predate stamping.
Each section's own check still decides whether its steps are needed. `unknown` means the
version was unavailable, so check each section.

## Sequence coordination

For fresh indexed setup or either layout migration, finish and commit the layout first. A refresh, repair, preview or `--apply` never enrolls. Offer the owner a separate choice: stay unmarked (ordinary rank only), `standalone-v1` (one local writer, no shared dashboard) or `managed-v1` (shared dashboard, registration alone grants no writes). Preserve existing instructions and markers. Never change mode to clear a refusal. Check the owner’s records: the [reader](work-data.md#sequence-coordination) does not look for earlier settings on an unregistered copy.

1. With explicit approval, verify the project, canonical main path, target branch and full commit ID against the owner's records, not just this checkout. Stop for dirt, other writers, a live or interrupted drain, conflicting copies or uncertain claims. Reconcile first. In the approved root, substitute the reviewed values for `MODE BRANCH TIP`. Preview with `--dry-run`, then run:
   `python3 -I "<skill-dir>/scaffold.py" --root "$PWD" --sequence-mode MODE BRANCH TIP`
   Show the single appended line in root `AGENTS.md`. Leave it unstaged for the owner to review and commit. If already committed, check it instead of appending. A working or staged line grants nothing.
2. After the owner's commit, verify the **new** full tip and committed marker on the target. Register only the approved main, not a second standalone clone. For managed mode, quiesce the old writer and reconcile history, progress, claims, installations and routing on **every** copy. Verify the committed marker on each; never assume a commit propagated. Only then add `--copies-reconciled` to this command in each approved managed checkout:
   `python3 -I "<skill-dir>/scaffold.py" --root "$PWD" --register-sequence MODE BRANCH NEW_TIP`
3. Run the [policy check](work-data.md#sequence-coordination) again. Preserve any existing registration or contrary evidence for reconciliation; never replace it by hand. Registration neither initializes write status nor starts work.
4. Only for approved first managed setup, on each reconciled copy follow [Managed checkout](work-data.md#managed-checkout) to establish absence of outstanding work and call `init`. Never initialize to clear lost or interrupted state. Upgrade all readers and writers to recognize `Checkout successor:` before transfer. Send interrupted work to the original drain; only with independent proof of no outstanding work and explicit authorization use `restore` as specified there. Keep conflicting records and recover missing originals before retrying. Only use managed Sequence checkpoints with writers that verify the progress receipt.

## Indexed work entry

Arrived in: 0.23.0

For code, ops and hybrid, check the instructions a fresh session actually loads, including
root-only rules, overrides and any `CLAUDE.md` link. An old handoff check can move files;
an old Active → rank rule can skip saved work. Setup, `--migrate`, `--migrate-work-layout` and
`--repair-work-layout` don't update the existing root rule for you.

Offer this diff for review, not a forced refresh. Use a fresh scaffold of the same archetype
in an empty disposable folder as the source of the exact text:

1. Replace just the root **Session handoffs first** bullet with its new counterpart (insert
   before any work selection if missing). Keep the pointer to `.bc-agent/AGENTS.md` in a split layout.
2. In **Carry on with active work first**, immediately before “Unfinished active work”, insert:

   > Use `bc-handoff`’s read-only `work-entry.md` to check the saved line before rank or an empty report.

   If missing, copy that bullet and the **Start non-trivial work** row from the fresh
   `.bc-agent/AGENTS.md`. Merge in the effective file, preserving local paths and holder rules.
   Replace any competing direct jump to rank; don't append conflicting instructions.
3. With approval, apply only the reviewed edits. Verify the installed `bc-handoff` and
   `bc-setup-project` packs in a fresh session: even with no Ready items, a saved step must appear
   before any empty report, without moving handoffs or changing the project. Discovery runs the
   installed readers, so an older index copy in the project doesn't matter here.

## Session handoffs

Arrived in: 0.19.0

Session handoffs (`bc-handoff`) live in `.bc-agent/handoffs/` of the main checkout and are never
committed. Setup writes a `.bc-agent/.gitignore` for them, and the root `AGENTS.md` tells a fresh
session to check them before it carries on with work.

Check: this migration applies when the following command fails, or when a learning or knowledge
vault's `.bc-agent/tasks/active.md` still has a "Temporary handoff notes" section:
`grep -qxF 'handoffs/' .bc-agent/.gitignore && grep -qF '**Session handoffs first.**' AGENTS.md`

1. Rerun setup with the project's archetype. It creates a missing `.bc-agent/.gitignore`; if the
   file exists without the line, add `handoffs/` to it by hand.
2. Copy the **Session handoffs first** line from the root `AGENTS.md` of a fresh scaffold of the
   same archetype to near the top of the project's own.
3. In a visible layout, also copy the "Carry on with active work first" rule and the "Start
   non-trivial work" row from the fresh scaffold's `.bc-agent/AGENTS.md`, keeping local changes.
4. In a vault, move any notes still in "Temporary handoff notes" to "In flight", then replace that
   section with the fresh scaffold's "Session handoffs" section.
5. Leave an old `.handoffs/` folder to `bc-handoff`, which can migrate it on explicit pickup, not during discovery. Keep a
   `.handoffs/` line in the root `.gitignore` until that folder is gone.

## Cross-project blockers

Local-only projects need no registry or item conversion. Before writing e.g. `schema:1000-api`:

1. Diff the current scaffold against the installation. With project approval merge `work_index.py`
   into `.bc-agent/scripts/`, the **Every open item** rule into `.bc-agent/AGENTS.md`, the
   blocker example into `.bc-agent/templates/work-item.md` and the local-order note into the
   work README outside generated markers. Preserve customizations. Upgrade consuming clients
   too: a JSON version number does not prove support.
2. Follow [External dependencies](work-data.md#external-dependencies) to register canonical
   roots privately. In a disposable pair check `python3 .bc-agent/scripts/work_index.py --json --no-history`:
   require the matching direct record and `external_dependencies_complete: true` before trusting
   `done`; reopen the producer in the fixture and verify the wait returns. Missing support or
   unavailable evidence blocks affected work, not independent items. Never rewrite existing items
   automatically or repair a producer from the consumer.

## Restore a missing work role table

When `work/1-drafts/` and `work/1-ready/` exist and `work/README.md` contains the
`work-index:start` and `work-index:end` markers, restore a missing `.bc-agent/AGENTS.md`
from the project root without running full setup:

```sh
python3 "<skill-dir>/scaffold.py" --root "$PWD" --repair-work-layout
```

Add `--dry-run` to preview or `--archetype ops` or `--archetype hybrid` for those layouts
(default `code`). This creates only the standard project protocol, including the Where
things go table. Review the paths and work rules against local conventions before retrying.
Existing instructions are never replaced: merge a missing table manually if the file exists.
For `work/1-planned/`, see [Drafts and ready work folders](#drafts-and-ready-work-folders).

## Shelved work

Arrived in: 0.16.8

Check: `grep -qF '1-shelved' .bc-agent/scripts/work_index.py` must succeed before use.
This tests the local script, not reader compatibility. No adoption step shelves an item.

1. For `1-planned/`, first follow [Drafts and ready work folders](#drafts-and-ready-work-folders).
   This creates an empty shelf. For an existing visible layout, compare local customizations
   with a fresh scaffold. Merge custom checks by hand; for an unmodified script use
   `cp "<skill-dir>/work_index.py" .bc-agent/scripts/`.
   Do not use blanket `--force`.
2. Keep `work/1-shelved/.gitkeep` tracked (repeat setup creates missing files). Merge the
   `work-shelved` row and shelf move rules from the fresh scaffold into `.bc-agent/AGENTS.md` and the
   folder description between Ideas and Drafts into `work/README.md`. Preserve local rules,
   order and item paths. Include the shelf in numbering, dependency and live-link checks,
   not planning or ranking. Regenerate with `python3 .bc-agent/scripts/work_index.py` and run
   `python3 .bc-agent/scripts/work_index.py --check`. Review and commit the upgrade together.
3. Before first use, verify every reader against [work data](work-data.md) for legacy,
   populated and restored-history cases. Commit `.bc-agent/shelf-readers.md` with
   `Shelf readers verified: v3`, a verification date and deployed reader versions with
   fixture evidence, or an explicit inventory finding no readers. The maintainer invalidates
   this record when readers change and recommits only after rechecking. Before each shelve
   require the complete record at HEAD matching the post-move version, not an uncommitted edit.

To roll back, stop new shelving and restore only as authorized. Keep compatible tools and
readers while any payload still emits shelf data, including historical moves. An empty shelf
or a `--no-history` snapshot is not downgrade evidence. Never rewrite history to downgrade.

## Move the root glossary

Arrived in: 0.16.8

Check: a code, ops or hybrid project has a root `glossary.md` and no `docs/glossary.md`.
If both exist, reconcile them by hand. Normal setup keeps the root file.

1. Ask the owner before moving the glossary. With consent, preview with
   `python3 scaffold.py --root <project> --move-glossary --dry-run` from this skill folder.
2. Review the file list and rerun without `--dry-run`. This uses `git mv` (a plain move
   outside Git), updates the glossary row and scaffold pointers in both instruction files,
   the context map and hybrid adapter, and adjusts relative Markdown links in tracked
   `.md` files, those pointer files and the glossary itself.
3. Check unresolved links, other untracked files, symlinks, non-UTF-8 files, bare paths,
   custom instructions and wikilinks by hand. In Git, review and stage the edits separately;
   only the move is staged automatically.

## Remove the retired global search from the vault read path

Arrived in: 0.16.7; removal dated 2026-12-13

Check: the vault read-path block in `.bc-agent/AGENTS.md` still tells readers to use a
global search collection, or `.bc-agent/references/agent-skills.md` still lists such
entries. If either is present, this migration applies.

1. Replace the scaffolded vault read-path block in `.bc-agent/AGENTS.md` with the current
   block from a fresh scaffold (or from `bc-wiki-maintain`'s `SKILL.md`): it searches with
   `wiki_search.py`, and falls back to a bounded lexical search (`rg`) when that cannot run.
2. Drop the `qmd` entries from `.bc-agent/references/agent-skills.md`.

Nothing else changes. Historical `Arrived in:` entries elsewhere in this file stay untouched.

## Project-specific scaffold rules

Arrived in: 0.16.0

Check: for a visible layout, run `grep -qF 'separate clones' .bc-agent/AGENTS.md`;
for a vault, run `grep -qF 'Rank is a starting point, not proof:' .bc-agent/AGENTS.md`.
A missing marker is a reason to compare with a fresh scaffold of the same archetype, not to
replace local rules. A present marker does not check every clause.
For a visible layout, look for a GitHub Actions gate on a project that did not opt in or
use Actions, fixed validation budgets, mandatory spend, or an instruction to pass checks
before dropping an item. For a vault, look for a first-hit-is-the-answer search rule or
instructions to stage a page for lookup.

Hand-merge only the clauses the project wants to adopt, keeping local policy:

- **CI and validation.** Keep the project's CI and local gate. Fresh scaffolds write the
  GitHub Actions gate only for existing Actions or an accepted offer. The red-trunk
  landing rule applies only with CI and refers to the project's provider. Set validation
  time budgets from observed runs; investigate repeated overruns without freezing feature work.
- **Work items.** Finishing still requires landed work and passing checks. Dropping requires
  a reason and a record of what remains, not green checks. A project can keep measured spend
  or stop collecting it by removing `.bc-agent/scripts/work_spent.py`; setup will not restore
  it on an existing work layout. The new rules omit `Spent:` when nothing was measured. Keep
  main-checkout numbering; in separate clones, treat local numbers as provisional and use the
  merge rule to renumber the later item on collision, fixing its order entry and links.
- **Setup choices.** New starter items are unchecked, survey-backed proposals; approving the
  scaffold does not select them. For classic vaults, record a declined or unavailable timer
  once as a choice, not a queued install. Keep any existing unit or task unless the project
  separately decides to remove it.
- **Vault lookup.** For learning, knowledge and hybrid vaults, compare the canonical read block
  in `.bc-agent/AGENTS.md` with the one in a fresh scaffold. The canonical block starts with
  the top hits and reads known untracked pages directly instead of staging them. Separately,
  compare the scaffold-only “Rank is a starting point, not proof” sentence immediately after
  the block: it asks you to check page authority and date before citing an answer.

Nothing is removed automatically: existing workflows, rules, files, timers and work items
stay in place. Setup has no automatic in-place upgrade for these clauses.

## Waiting on owner under an explicit grant

Arrived in: 0.16.1

Check: `grep -qF 'explicit grant of choice quoted in the run manifest' .bc-agent/AGENTS.md`.
If the check fails in a project already using drafts and ready folders, hand-merge the
`Waiting on owner:` bullet from the Work items section of a fresh scaffold. Keep local
policy and existing waits. Do not rerun `--migrate-work-layout`: this is a prose update,
not a layout change.

## Close-now warning for gate-covered items

Arrived in: 0.16.0

Check: refresh if `grep -qF 'def close_now_warnings(' .bc-agent/scripts/work_index.py` fails.
Compare the local script with this release's [work_index.py](work_index.py). If it has no
project-specific changes, run
`cp "<skill-dir>/work_index.py" .bc-agent/scripts/`.
Otherwise merge the changes into the local copy. No other files or settings need to change.

## Work data JSON ordering errors

Arrived in: 0.15.0

Check: refresh if `grep -qF 'ordering_error = open_work_data(' .bc-agent/scripts/work_index.py`
fails. For an existing visible-layout project:

1. Compare the local script with this release's [work_index.py](work_index.py). If the local
   copy has no project-specific changes, run
   `cp "<skill-dir>/work_index.py" .bc-agent/scripts/`.
   Otherwise merge the changes into the local copy without losing its project-specific checks.
2. Run `python3 .bc-agent/scripts/work_index.py --check`. If you consume [work data](work-data.md),
   `--json` now explains why open items have no rank in its `warnings` array, with or without
   `--no-history`. The JSON exit status and `format_version` are unchanged.

## Work item numbers, merge checks, and dashboard data

Arrived in: 0.14.0

Check: refresh if either `grep -qF 'After any merge touching' .bc-agent/AGENTS.md` or
`grep -qF 'def duplicate_item_number_errors(' .bc-agent/scripts/work_index.py` fails.
For an existing visible-layout project:

1. Compare the local script with this release's [work_index.py](work_index.py). If the local
   copy has no project-specific changes, run
   `cp "<skill-dir>/work_index.py" .bc-agent/scripts/`.
   Otherwise merge the changes into the local copy without losing its project-specific checks.
2. Update the Work items section of `.bc-agent/AGENTS.md` from a fresh scaffold, preserving
   local rules. Item numbers now have three or more digits (`012-…`, `1000-…`); existing
   numbers do not need to change. `--check` rejects duplicate numbers across all open and
   closed folders. If a merge introduces a duplicate, use `git mv` to give the later item the
   next free number and fix its `work/order.md` entry and links. After any merge touching
   `work/`, even a clean merge, regenerate the index from the merged tree and run `--check`
   before committing. If the generated block conflicts, take either side before regenerating
   and resolve hand-written prose outside the block separately.
3. Run `python3 .bc-agent/scripts/work_index.py` and then
   `python3 .bc-agent/scripts/work_index.py --check`. Fix malformed `Built by:` and
   `Reviewed by:` lines (errors) and `Rounds:` lines (warnings) in open items and this month's
   `3-done/YYYY-MM/` and `4-dropped/YYYY-MM/` folders. Older archives are exempt from these
   three line checks. Stage the refresh, rule changes, fixes and generated README together.
4. If you consume [work data](work-data.md), `--json` adds item state, dependency and ordering
   fields, progress and lifecycle dates, project and branch metadata, idea text, and attribution
   and custom headers without a `format_version` change. `--no-history` skips Git reads. The
   top-level `warnings` array contains uncollapsed parse diagnostics (`path`, `message`,
   `severity`), including these line checks even with `--no-history`; it is not a full
   `--check` report. Item `number` is still a string, now also allowing four or more digits.

## Drafts and ready work folders

After committing the layout, offer [Sequence coordination](#sequence-coordination) separately, never while staging this migration.

Arrived in: 0.13.0

Use this for a visible-layout project with `work/1-planned/`. Keep the tree clean and
coordinate with anyone working in it before moving paths. If your old `work_index.py` has
custom closeout or closed-item question checks, record their policy in `.bc-agent/work-index.toml`
and commit it before previewing. Projects without those checks need no configuration.

This opt-in file requires Python 3.11 or later. To enable question warnings, set top-level
`question_command` to an argument array (executable first, no shell) and `question_project` to
its project identifier. The command must write a JSON array to stdout; each object has string
fields `project`, `status`, `title`, and `path`. Only `status: "open"` rows for the configured
project count; the checker looks for closed item references in the title or the path's filename.
Omit `question_command` to disable these warnings. Use only a command you trust to run locally.

Use `[closeout]` with `full_gate` (the exact command named in passing `Gate:` records) to enable
closeout evidence checks and a warning for active items with all steps ticked. Set
`boundary_commit` to your original rollout commit so earlier archive entries remain exempt;
without it, the first commit that added the config is the boundary. If the file first enabled
only question warnings, set `boundary_commit` explicitly when opting into closeout evidence.
The optional path lists are relative to the Git root: `tested_markdown` adds exact Markdown
paths, `tested_markdown_folders` adds Markdown files directly inside the listed directories, and
`ignored_paths` excludes exact paths. To keep reviews and gates current across later releases, set both
`release_subject` (a regular expression matching the entire commit subject) and `release_paths`
(the complete set of allowed paths).
A release commit must have one parent, match the subject and touch only listed paths.
A gate stays fresh on a changed path only if every later commit touching it qualifies as a
release. An ordinary edit still counts, even before a release.

Closeouts after the boundary need a ranged `Review:` and a passing `Gate:` that cover the
final code, or a `Base:` commit for docs-only edits. Put the exact `full_gate` command in
`Gate: pass <command> at <commit> <YYYY-MM-DD>` on an indented line in the step's Notes,
not the header. Run these checks in a full Git checkout.

After upgrading, `--check` can newly reject post-rollout archives with a late review
start or `Base:`. A committed step tick or an earlier review can [link retained code](work-data.md#review-gate-and-base-stepsreview-stepsgate-stepsbase)
even when the latest range is empty. Commit valid evidence for the original closeout, not
a gate on a later tree. Reclosing after rollout does not erase the earlier links.

By default only an approval satisfies the review check. To accept fixes after a blocking
review without requiring another round, set `accept_fixed_findings = true` in `[closeout]`
(boolean, default `false`). Keep the earlier `Review: changes requested` in the same step's
Notes and add `Review: findings fixed by <builder> at <base>..<commit> <YYYY-MM-DD>`
for the complete corrected range. This counts like an approval for closeout, sibling coverage
and the close-now warning, but stays `findings fixed` in JSON. The same range, conflict,
freshness and full-gate checks apply. Update any project-specific hooks that check approvals too.

For review freshness only, another item can account for a later non-release edit to a
reviewed path. Both moves must be pending together or archived in the same commit. Each
edit needs a valid latest step approval whose range includes that commit and whose net
diff includes that path. Different siblings can cover different edits. Reopening an item
withdraws its credit; closing it separately does not restore it. This never supplies an
item's own approval or proves the earlier behavior still works on the combined tree.

In a committed archive, `--check` reads the current committed
Notes but keeps the original closeout commit as the proof endpoint, including after an archive
month move. Commit any correction in the archived item; no reopen, reclose, or order edit is
needed. A later review or gate endpoint cannot prove an earlier closeout, and a committed
closeout cannot name itself as its base. Successful verdicts are cached in Git's directory by
checker, policy, closeout group and all its evidence blobs; removing or corrupting the record is checked again.

The updated checker produced no verdict changes on this repository's history: it has no
`[closeout]` policy. Opt-in behavior is exercised on temporary repositories with real Git history.
The migration replaces scripts, not their tests: delete project-local tests that only covered
the replaced script (their cases are now upstream) rather than rewriting them, and update tests
that check your own project's behaviour through it.

Run the preview:

```sh
python3 "<skill-dir>/scaffold.py" --migrate-work-layout --root "$PWD"
```

A legacy item marked `Ready for agent: yes` moves to `work/1-ready/`; every other item moves to
`work/1-drafts/`. A yes-marked item with `Waiting on owner:`, `Replanning:`, or `Kind: map` also
moves to drafts; the plan lists why. A ready item blocked by a draft remains in ready, in the
draft ordering tier. Folder items move with their supporting files. `2-active/` and the closed
folders keep their paths. Loose closed items move whole into their archive month: the Git
finish or drop month, or the month of the last recorded move when no close event is available.
If Git cannot supply a month, the mode stops rather than guessing. The retired header is
removed only from open items.
If you skipped step 2 of [Closed work items and pre-commit](#closed-work-items-and-pre-commit), do it here.

When satisfied with the preview, re-run with `--apply`. The mode replaces the project's
work-index script and any installed `work_spent.py` and `work_index_pre_commit.py` copies,
changes the Where things go rows, rewrites tracked live links and paths, and regenerates the
work index. It leaves archival contents, the journal, and `docs/research/` unchanged. The numbered
ranking in `work/order.md` is not reordered. The command stages its changes without committing.

If it lists local functions, stop and merge those custom checks by hand rather than deleting
or overwriting them. Review diffs even when the mode can proceed: it cannot detect edits inside
a function whose name exists in both copies, including helpers defined inside it. Update the project's prose and templates to match
the Work items section of a fresh scaffold while preserving local rules. Refresh any external
search registrations: an index that already registered the project keeps its old file mask
until you change it, so check that the mask it actually uses names `1-shelved/`, `1-drafts/` and `1-ready/`
before reindexing. Review any remaining folder-level references. Run
`python3 .bc-agent/scripts/work_index.py --check`; review any new tier conflicts with the owner
if demotions affected their order. Stage these follow-ups with the migration, review the staged
change, and commit once. This does not activate or reinstall a Git hook.

## Python gates that install into system Python

If `scripts/gate` installs Python test dependencies with bare `pip` or `python3 -m pip`,
replace that install and the test invocation together. Keep the project's declared test extra,
group or requirements file. Use its declared environment command if it has one; otherwise
copy the **First Python test dependency** recipe from a newly scaffolded
`.bc-agent/conventions/validation.md`, adapt it to the existing test command, and add `/.venv/`
to the root `.gitignore`. If the existing gate does not have the recipe's `require` helper
and reason-bearing `stage` signature, adapt the recipe to that gate or merge the helpers
from a fresh scaffold and update its existing `stage` calls. Check required inputs before
expensive work and keep provisioning failures separate from test failures. Update the
existing validation page to name those commands. Keep unrelated gate stages and ensure quick
mode provisions the same dependencies if it runs those tests. Run `scripts/gate quick` and
`scripts/gate` from a clean checkout without shell activation; the commands must not install into
system Python.

## Closed work items and pre-commit

For an existing code, ops or hybrid project with the visible work layout:

1. Diff the project's `.bc-agent/scripts/work_index.py` against this release's
   [work_index.py](work_index.py). If unchanged from an older scaffold, update it; if it has
   project-specific edits, merge the closure checks into the existing script rather than
   overwriting those edits. Add [work_index_pre_commit.py](work_index_pre_commit.py) alongside
   it (diff and merge an existing copy, too). Update the work rules in `.bc-agent/AGENTS.md`
   and the archive descriptions in `work/README.md` to match the fresh scaffold.
2. Move each loose closed item to `YYYY-MM/` within its existing `3-done/` or `4-dropped/`
   folder. Use the date of the closing commit (inspect with `git log --follow -- <path>`;
   months are `01`–`12`). Move a folder item as a unit and update both the links to it and
   relative links inside it. Fill its `## Outcome` with what happened or why it was dropped;
   if the history does not say, record that instead of guessing. For folder items, fill
   `plan.md`, not supporting evidence.
3. Run `python3 .bc-agent/scripts/work_index.py` and then
   `python3 .bc-agent/scripts/work_index.py --check`. Stage the scripts, the rule changes,
   the archive moves, updated links and generated README together, and commit them.
4. **Optional activation, once per clone:** from the project root, run
   `python3 .bc-agent/scripts/work_index_pre_commit.py --install`. Setup and migrations
   never activate it. The installer refuses if a `pre-commit` hook already exists or
   `core.hooksPath` is set at any scope; it changes no Git config. Linked worktrees share
   the clone's hooks, so enable only once they have the tracked entry point too.
   If you already manage hooks, add this command to your existing pre-commit hook (or
   hook manager), from the project root, and propagate its exit status:

   ```sh
   python3 .bc-agent/scripts/work_index_pre_commit.py || exit $?
   ```

The hook checks the proposed commit for staged `work/` changes or changes to its work rules
or checker. Stage the fixes and regenerated README when it refuses a commit; a working-tree
fix alone does not count. It is local protection, not server enforcement.

## Ideas review reminders

If the root `.gitignore` already exists, add `/.ideas-review-reminder` to it if missing.
Setup leaves the existing file untouched, even when adding the visible layout for the first time.

For an existing visible-layout project, also update its `work_index.py` and regenerate
`work/README.md` by running `python3 .bc-agent/scripts/work_index.py`.
Do not backfill `Last reviewed:` with the upgrade date:
a project without that line is first reminded once `work/0-ideas.md` has idea lines, and the next
approved ideas review records the real date and count. The ignored file records only the last
reminder, not the last review.

## Visible layout

Arrived in: 0.1.0

Running the current scaffold with `--archetype code`, `ops` or `hybrid` on a project that already
has the earlier vault layout writes nothing: it names the earlier-layout paths it found under
`.bc-agent/` and exits non-zero. The paths it looks for are `tasks`, `decisions`, `research`,
`scratch`, `out-of-scope`, `home.md`, `components`, `findings`, `open-questions`, `plans`,
`conventions/planning-workflow.md`, `templates/plan.md` and `project`, and for code and ops also
`index.md` (hybrid generates it as its teach catalog). A `.bc-agent/project/overview.md` from an
earlier hybrid scaffold holds a separate teach glossary; hybrid now shares the project glossary,
so its terms move there when the project is migrated. `open-questions` is detected because the
visible layout has no open-questions folder: open questions become work-item steps, planned work
items or lines in `work/0-ideas.md`. Why: creating the visible homes
beside the old ones would leave two glossaries, two decision homes and two status mechanisms.

`--allow-earlier-layout` restores the additive behaviour: the scaffold creates the missing
visible-layout files, leaves every existing file byte-identical (including a custom
`.bc-agent/AGENTS.md`), and prints the same paths as an upgrade note. It also notes when
`.bc-agent/AGENTS.md` has no "Where things go" table.

### Migrate mode

`scaffold.py --migrate` moves one project to the visible layout (work package W4 of
the visible-layout plan (work item `018-bc-init-agent-visible-layout`)). The agent
procedure, including the rule for each judgment class, is in
[Migrate an existing project](migrate-existing-project.md); this section records what the script does and does not do.

- Without `--apply` it writes nothing and prints the plan. With `--apply` it performs the plan,
  stages it and does not commit.
- It refuses, writing nothing, when the root is not a git repository root, the working tree is not
  clean, there is no `.bc-agent/`, `.bc-agent/AGENTS.md` already has a "Where things go" table, the
  archetype is learning or knowledge, or a destination already exists as a different file.
  `--archetype` must be explicit: nothing in an earlier vault records it reliably.
- Moves (`git mv`, content unchanged except links): vault `decisions/` and root `docs/adr/` to
  `docs/decisions/`, vault `research/` to `docs/research/`, and for ops and hybrid vault
  `components/` to `docs/components/`. Two files that would land on the same path, or a file whose
  identical copy is already at the destination, are listed for judgment instead.
- Creates the missing visible-layout files; replaces only `.bc-agent/AGENTS.md`; lists other
  generated files the project already has under "kept, review by hand".
- Deletes only `.gitkeep` files in moved folders, `scratch/` and `out-of-scope/` holding nothing
  else, and `conventions/planning-workflow.md` and `templates/plan.md` when they equal the current
  generator's text for any date. The planning page also matches the previous text with the
  checkout link to the pipeline guide. Other versions and edits are listed for judgment.
- Rewrites relative Markdown links (inline and reference definitions, outside code fences and
  inline code) in every tracked `.md` file whose target moved, and links inside moved files.
  A folder link is rewritten only when the whole folder moved. Link labels are not changed.
- Rewrites every `[[wikilink]]` (outside code) whose target moves into a relative Markdown link
  from the containing file's new place: `[[name|label]]` keeps the label, `[[name#Heading]]` gets a
  GitHub-style anchor, a Markdown embed becomes a plain link and a moved image embed becomes
  `![](path)`. Targets resolve as Obsidian does: bare name by basename (case-insensitive, `.md`
  optional) anywhere in the repository, path form by path suffix. Why: the Obsidian settings are
  retired, and plain links resolve in any viewer and for agents (plan decision 32).
- Reports and leaves: unresolved Markdown links, a bare wikilink name matching more than one file
  when one of them moves, wikilinks in moved files that name files that stay (they resolve only
  inside an Obsidian vault), wikilinks to files that stay, and literal old paths in other tracked
  text files.
- After apply and commit, `--migrate` refuses (the table exists), and the ordinary scaffold no
  longer names the moved folders as earlier layout; folders still awaiting judgment are named.

A 2026-11-12 trial on clones of one code and one ops project (not the projects themselves) moved a
`docs/adr/` with 29 link rewrites, and showed that an Obsidian-linked ops vault has about a hundred
wikilinks to moved files; a rerun on a fresh clone of that ops project rewrote 108 wikilinks in 27
files, none ambiguous, all resolving, and left 32 wikilinks from moved files to files that stay.

### Search, promotion and project agents after migration (owner decisions 2026-11-12)

Arrived in: 0.1.0

- **Search.** See [Remove the retired global search from the vault read path](#remove-the-retired-global-search-from-the-vault-read-path).
- **Project agents row.** Edit the one table row in `.bc-agent/AGENTS.md` from
  `` | project-agents | — | not yet decided; ask the owner before creating project-specific agents | ``
  to
  `` | project-agents | `.agents/agents/` | created on first need; one `local-<name>.md` file per agent, beside `.agents/skills/` | ``.
  Nothing else changes; the folder is created when the first agent is.
- **Promotion: nothing to do.** Promotion is retired for the visible layout, and the runner exits
  0 with "promotion is not applicable" for such a project. A per-project promotion timer or a
  `wiki-promotion-vaults.txt` entry for it can be removed at leisure; leaving it costs one no-op
  run per night. Keep the lint-list entry.

## Migrate existing `map.md` files to graph-visible links

Arrived in: 0.1.0

### Why this is a separate migration

The current `scaffold.py` template emits real relative Markdown links, but its additive write rule
leaves every existing `map.md` untouched. `upgrade_notes()` reports the missing generated link as a
manual merge hint.

The source of vault paths is:

```bash
vault_list="$HOME/.config/agent-concepts/wiki-lint-vaults.txt"
test -r "$vault_list"
grep -Ev '^[[:space:]]*(#|$)' "$vault_list"
```

That file is machine-local. Work through its current non-comment entries; do not copy vault paths
from another machine or add a path merely because it appears in a different local list.

### Rule: link only targets inside the vault

For each bullet in `map.md`, inspect the first backtick-delimited path. Convert an entry only when
that path resolves to an existing page **inside the vault root**. Use the same vault-relative path
as both the label and the link target:

```markdown
- `project/overview.md`
```

becomes:

```markdown
- [project/overview.md](project/overview.md)
```

Do not convert every backtick in the file; code examples and prose are not map edges. Leave a path
that points outside the vault as an inline-code span, even when the corresponding file exists at
the repository root. `wiki_lint.resolve_link()` recognises pages in the vault graph; converting an
outside path literally creates a broken-link finding, while a corrected parent-relative link still
cannot add an edge to this vault.

### Per-vault procedure

Repeat this sequence for every entry in `wiki-lint-vaults.txt`. Each entry is a separate Git
working tree. Replace the example value below with the selected entry; do not run the procedure
while the repository has unrelated changes.

```bash
vault="$HOME/path/to/your/project/.bc-agent"  # replace with one lint-list entry
repo_root="$(git -C "$vault" rev-parse --show-toplevel)"
vault_prefix="$(git -C "$vault" rev-parse --show-prefix)"
git -C "$repo_root" status --short --untracked-files=all
```

A non-empty status is a stop: clean or commit the unrelated work before changing the map. The
promotion runner also requires the complete containing repository to be clean, not merely the
vault directory.

1. Capture the pre-migration report. `wiki_lint.py --json` emits `broken_links`,
   `ambiguous_links`, and `orphans`; exit status 1 is allowed when a report already contains a
   detector finding, but an invalid vault or another status is an error.

   ```bash
   before="$(mktemp)"
   before_status=0
   python3 "$wiki_skill_dir/wiki_lint.py" \
     "$vault" --json >"$before" || before_status=$?
   (( before_status == 0 || before_status == 1 )) || exit "$before_status"
   python3 - "$before" <<'PY'
   import json
   import sys
   report = json.load(open(sys.argv[1], encoding="utf-8"))
   for key in ("broken_links", "ambiguous_links", "orphans"):
       print(f"{key}={len(report[key])}")
   PY
   ```

2. Edit only the selected map:

   ```bash
   $EDITOR "$vault/map.md"
   ```

   For each map row, verify that the target resolves under `$vault` before changing its syntax.
   Keep the existing section headings, labels, annotations, and duplicate rows. The migration is
   a syntax change, not a map redesign.

3. Review the exact diff and ensure no other working-tree file changed:

   ```bash
   git -C "$repo_root" diff --check -- "${vault_prefix}map.md"
   git -C "$repo_root" diff -- "${vault_prefix}map.md"
   git -C "$repo_root" status --short --untracked-files=all
   ```

4. Capture the post-migration report and compare it with the saved report:

   ```bash
   after="$(mktemp)"
   after_status=0
   python3 "$wiki_skill_dir/wiki_lint.py" \
     "$vault" --json >"$after" || after_status=$?
   (( after_status == 0 || after_status == 1 )) || exit "$after_status"
   python3 - "$before" "$after" <<'PY'
   import json
   import sys
   before = json.load(open(sys.argv[1], encoding="utf-8"))
   after = json.load(open(sys.argv[2], encoding="utf-8"))
   for key in ("broken_links", "ambiguous_links"):
       old, new = len(before[key]), len(after[key])
       if new != old:
           raise SystemExit(f"{key} changed: {old} -> {new}")
   old_orphans, new_orphans = len(before["orphans"]), len(after["orphans"])
   if new_orphans > old_orphans:
       raise SystemExit(f"orphans increased: {old_orphans} -> {new_orphans}")
   print(f"broken_links={len(after['broken_links'])}")
   print(f"ambiguous_links={len(after['ambiguous_links'])}")
   print(f"orphans={old_orphans} -> {new_orphans}")
   PY
   ```

   Broken and ambiguous counts must stay at their pre-migration values, and orphans must not rise.
   More broken links means a target outside the vault was converted by mistake. If a check fails,
   restore the map, inspect the target classification, and rerun the report before continuing.

5. Commit the map change in that repository only. Confirm the staged path before committing:

   ```bash
   git -C "$repo_root" add -- "${vault_prefix}map.md"
   git -C "$repo_root" diff --cached --name-only
   git -C "$repo_root" commit -m "wiki: make map links graph-visible"
   git -C "$repo_root" status --short --untracked-files=all
   ```

   The final status must be clean before the next scheduled promotion. Do not stage or commit
   unrelated work. The promotion runner refuses a dirty repository, so leaving an uncommitted map
   edit in place blocks that vault on the next scheduled pass.

### Completion check

Repeat the per-vault report and commit sequence for each current lint-list entry. The
migration is complete only when every selected repository has a clean working tree and its
post-migration report preserves the broken/ambiguous invariant. Future vaults receive graph-visible
maps directly from `scaffold.py`; this procedure is only for existing additive installations.

## Work index

Arrived in: 0.1.0

Since 2026-11-16 the visible-layout scaffold also writes `.bc-agent/scripts/work_index.py`, a
`work/README.md` with a generated empty index, a `Stages:` line and a `Stage:` rule in the Work
items section of `.bc-agent/AGENTS.md`, "run the index" in three Keep-it-current rows, and a
`Stage:` line in the work-item template. To adopt it in an existing visible-layout project:

1. First run the scaffold with `--dry-run`: an additive re-run recreates any scaffold file the
   project deleted on purpose. Then re-run (`scaffold.py --root <project> --archetype <archetype>`).
   It creates the script and `work/README.md` when missing and leaves existing files alone. To
   refresh just the script, run `cp "<skill-dir>/work_index.py" .bc-agent/scripts/`.
   `--force` also refreshes it, along with every other `.bc-agent/` file.
2. In `.bc-agent/AGENTS.md`, add the project's stages in order on a `Stages:` line in the Work
   items section (default `now, next, later, unscheduled`), the `Stage:` rule and the
   Keep-it-current additions from a fresh scaffold; add `Stage:` under `Done when:` in
   `.bc-agent/templates/work-item.md`.
3. Give every item in `work/1-planned/` and `work/2-active/` a `Stage:` line directly under
   `Done when:`, then run `python3 .bc-agent/scripts/work_index.py`. It fails, naming the item,
   while any open item has a missing or unknown stage. An existing `work/README.md` needs the
   `<!-- work-index:start -->` and `<!-- work-index:end -->` markers added where the table goes.
4. Add `python3 .bc-agent/scripts/work_index.py --check` to the project's lint or CI, so a stale
   table fails the build.

The `bc-work-sync` skill proposes these steps in its plan when a project lacks them.

## Blocked by

Arrived in: 0.1.0

Since 2026-11-22 every open work item in a visible-layout project names what it waits for on a
`Blocked by:` line under `Stage:`: full item names, comma-separated, or `nothing`. The script
rejects a missing line, an unknown or dropped blocker, a self-block and a cycle, and orders the
table topologically (active, then ready, then most open items unblocked, then stage, then name),
with `#`, `Waits on` and `Unblocks` columns. The generated `.bc-agent/AGENTS.md` gains four rules
(every open item has a `Blocked by:` line; a building block gets its own item; look for overlap
before creating an item; one item, one deliverable). To adopt it in an existing visible-layout
project:

1. Copy the script: `cp "<skill-dir>/work_index.py" .bc-agent/scripts/`.
   The source repository has `concepts/bc-setup-project/tests/test_work_index.py`. If your project
   keeps its own tests for the script, update them in the same change.
2. Add `Blocked by: <full names of the items this waits for, such as 012-search-ranking, or "nothing">`
   under `Stage:` in `.bc-agent/templates/work-item.md`.
3. In the Work items section of `.bc-agent/AGENTS.md`, copy the four rules from a fresh scaffold,
   and say in the `Stage:` rule that the table is ordered by `Blocked by:` with the stage as the
   tiebreak. Update any prose in `work/README.md` that says the table is ordered by stage.
4. Give every item in `work/1-planned/` and `work/2-active/` a real `Blocked by:` line: read each
   item and name the items whose result it needs, or `nothing`. Do not write `nothing` everywhere
   to get the script to pass; the order is only as true as these lines. Where two items wait on
   one step of a third, split that step into its own item first.
5. Run `python3 .bc-agent/scripts/work_index.py`. It fails, naming the item, until every open item
   has a valid line; then `--check` passes.

The `bc-work-sync` skill reports open items with no `Blocked by:` line and blockers naming unknown
or dropped items.

## Owner order

Arrived in: 0.1.0

Since 2026-11-22 `work_index.py` reads an optional `work/order.md`: the owner's ranking of open
items, top first, one numbered line each (`1. 012-search-ranking`); other lines are ignored.
The table has three tiers: active items, then planned items an active item is (transitively)
blocked by, then other planned items. Within a tier, listed items come in list order, before
unlisted ones; an item still never comes before an open item it is blocked by. Done and dropped
names (month folders included) are skipped unless an open item has the name; an unknown or
repeated name is an error. The tiers apply with or without the file, so blockers of active items
can move up even in a project with no `order.md`. To adopt it in an existing project:

1. Copy the script: `cp "<skill-dir>/work_index.py" .bc-agent/scripts/`.
2. Optionally copy the `work/order.md` rule from a fresh scaffold's `.bc-agent/AGENTS.md` into the
   Work items section, and replace any older summary of the table order in the `Stage:` and
   `Blocked by:` rules and in `work/README.md` with the fresh scaffold's wording (three tiers;
   regenerate after changing `order.md`).
3. Run `python3 .bc-agent/scripts/work_index.py`, then `--check`.

Since 2026-11-23 `--check` also fails while `order.md` leaves out an open item or lists an item
above one it waits on, and the fresh scaffold adds the rule "Never reorder `work/order.md`; place
what you add". A project with an `order.md` re-copies the script (step 1) and the rule (step 2);
a project without one is unaffected.

## Design README

Arrived in: 0.1.0

Since 2026-11-21 the code, ops and hybrid scaffold also writes `docs/design/README.md`, the entry
page of the project's design framework (how the product looks and behaves now; its method is the
`bc-design` skill's `design-framework.md`), and a line in `.bc-agent/map.md` routing design, UI and
CLI wording work to it. Learning and knowledge vaults do not get it. To adopt it in an existing
project, one project at a time on its next scaffold run:

1. Re-run the scaffold (`--dry-run` first, as above). It creates `docs/design/README.md` when
   missing and never overwrites an existing one.
2. The existing `.bc-agent/map.md` is left alone, and the scaffold prints an upgrade note while it
   lacks the line. Copy the line from a fresh scaffold's map into the "Outside this folder" section.
3. If the project already keeps design pages elsewhere, list them under Pages in the README rather
   than moving them, unless the owner asks for the move.

## Guardrails README

Arrived in: 0.1.0

Since 2026-11-25 the code, ops and hybrid scaffold also writes `docs/guardrails/README.md`, the
page listing the project's speed, size, memory and structure limits and their checks (its method is
the `bc-performance-guardrails` skill), and a line in `.bc-agent/map.md` routing guardrail work to it. Learning and
knowledge vaults do not get it, and no measuring script is scaffolded. Existing projects are not
swept: the `bc-performance-guardrails` skill copies the page text the first time guardrail work comes up. A
scaffold re-run also creates it when missing (never overwriting one) and prints an upgrade note
while the map lacks the line; copy the line from a fresh scaffold's map into "Outside this folder".

## Source line

Arrived in: 0.1.0

Since 2026-11-22 the work-item template has an optional `Source:` line under `Issue:`, naming the
skill or review that produced the item (for example `bc-draft-to-ready` or
`bc-improve-codebase-architecture`). The scaffold does not rewrite an existing template; to adopt it,
copy the line from a fresh scaffold's `.bc-agent/templates/work-item.md`. Existing items need no
change: the line is optional.

## Work data

Arrived in: 0.3.0

Since 2026-11-25 `work_index.py --json` prints every work item's data for a dashboard (fields in
the skill's [work-data.md](work-data.md)), the scaffold also writes
`.bc-agent/scripts/work_spent.py`, which estimates an item's time, tokens and cost from the agent
tools' session files, and the Work items rules in `.bc-agent/AGENTS.md` tell agents to write four
lines: `Held by:` while an agent works on an item, `Review:` and `Gate:` in a step's Notes, and
`Spent:` at the end of a finished item's Outcome. To adopt it in an existing project:

1. Copy both scripts: `cp "<skill-dir>"/{work_index,work_spent}.py .bc-agent/scripts/`.
   A scaffold re-run (`--dry-run` first) creates a missing `work_spent.py` only before the work layout exists; otherwise copy it as shown above. The re-run leaves an existing
   `work_index.py` alone; `--force` refreshes existing copies of both scripts, along with the other scaffolded `.bc-agent/` files.
2. In `.bc-agent/AGENTS.md`, copy the `Held by:`, `Review:`/`Gate:` and `Spent:` rules from the
   Work items section of a fresh scaffold, and its "Begin agreed work", "Finish a step" and
   "Finish or drop an item" rows. Without them agents keep working as before and the lines are
   simply not written.

Existing items need no change. All four lines are optional: an item without them gets `null` for
`held_by` and `spent` and empty `review` and `gate` lists in the JSON, and `--check` does not
warn. Items get a `history` from git with no change at all. Only a malformed line, or a `Held by:`
line left in a done item, gives a `--check` warning.

## Needs owner line

Arrived in: 0.4.0

Since 2026-11-26 the Work items rules in `.bc-agent/AGENTS.md` and the work-item template have an
optional `Needs owner: <what the owner must decide or do, and when>` line, for an item that will
need an owner decision or action before or during its build; it is removed once settled.
`work_index.py --json` reports it as `header.needs_owner`. To adopt it in an existing project:

1. In `.bc-agent/AGENTS.md`, copy the `Needs owner:` rule from the Work items section of a fresh
   scaffold, below the `Kind:` rule.
2. Copy the `Needs owner:` line from a fresh scaffold's `.bc-agent/templates/work-item.md` into the
   project's template, below `Kind:`.
3. Copy the script: `cp "<skill-dir>/work_index.py" .bc-agent/scripts/`.
4. Add the line to any open item that already needs an owner decision or action.

Without step 3 the line is still written and read from the item file; only the JSON lacks it.

## Changes UI line

Arrived in: 0.4.0

Since 2026-11-26 the Work items rules in `.bc-agent/AGENTS.md` and the work-item template have an
optional `Changes UI: <what the user will see change>` line, for an item whose build changes what
users see or operate (screens, controls, labels, keys, layout, styling); it is kept current when
the plan changes. `work_index.py --json` reports it as `header.changes_ui`. To adopt it in an
existing project:

1. In `.bc-agent/AGENTS.md`, copy the `Changes UI:` rule from the Work items section of a fresh
   scaffold, below the `Needs owner:` rule.
2. Copy the `Changes UI:` line from a fresh scaffold's `.bc-agent/templates/work-item.md` into the
   project's template, below `Needs owner:`.
3. Copy the script: `cp "<skill-dir>/work_index.py" .bc-agent/scripts/`.
4. Add the line to any open item whose build changes what users see.

Without step 3 the line is still written and read from the item file; only the JSON lacks it.

## Vault read path: `qmd query` ban narrowed

Arrived in: 0.5.1

Superseded by [Remove the retired global search from the vault read path](#remove-the-retired-global-search-from-the-vault-read-path).

## Vault read path: copy-as-written command, top-three reading

Arrived in: 0.5.1

Since 2026-11-28 the canonical vault read path block runs `wiki_search.py` with two lines and no
`if` (the `AGENT_CONCEPTS` choice is a parameter expansion), and caps a lookup at the top three
returned pages, stopping at the first that answers, with no whole-vault or `index.md` read even
when the user asks for one. Check: the vault's `AGENTS.md` block still has
`if [ -n "${AGENT_CONCEPTS:-}" ]`. To adopt it, replace the block between
`<!-- BEGIN canonical vault read path -->` and `<!-- END canonical vault read path -->` with a
fresh scaffold's.

## Role lookup and worktree numbering

Arrived in: 0.5.1

Since 2026-11-28 the generated `.bc-agent/AGENTS.md` is the one home of two rules that shared skills
used to restate: how a skill resolves a project file's role (a paragraph under the "Where things go"
table, with the defaults for a role the table lacks), and the worktree numbering rule (the
"Only the main checkout creates numbered items" rule in the Work items section, now with the
main-checkout check, one ideas line per item with the owner's choice and reason, and nothing
that needs the item until it exists). The skills now only point at the table and the work-item
rules, so a project without these rules loses the details. Check: the project's
`.bc-agent/AGENTS.md` lacks the sentence "Shared skills name project files by role". To adopt it:

1. Copy the paragraph that starts "Shared skills name project files by role" from a fresh
   scaffold's `.bc-agent/AGENTS.md` to the end of the "Where things go" section: after the
   paragraph about skill default paths, or directly after the role table when the project has no
   such paragraph.
2. Replace the project's "Only the main checkout creates numbered items" rule in the Work items
   section with the fresh scaffold's wording. Where the project's ideas file is not
   `work/0-ideas.md`, keep the project's path.

## Dependencies line

For new-layout projects, the ready-marker instructions here are superseded by
[Drafts and ready work folders](#drafts-and-ready-work-folders).

Arrived in: 0.5.1

Since 2026-11-28 the work-item template has a `Dependencies:` line, required on every item with
`Ready for agent: yes`: `none new`, `may add <name> (<why>) (owner's answer, <date>)`, or the
owner's refusal. `work_index.py --check` fails on a ready item without it whose `Planned:` date is
2026-11-28 or later, and warns on an older one; items that are not ready are not checked. Check:
the project's `.bc-agent/templates/work-item.md` lacks a `Dependencies:` line. To adopt it:

1. Copy the `Dependencies:` line from a fresh scaffold's `.bc-agent/templates/work-item.md` into
   the project's template, below `Ready for agent:`.
2. Copy the script: `cp "<skill-dir>/work_index.py" .bc-agent/scripts/`.
3. Add the line to each ready item planned on or after 2026-11-28, and when you next plan an
   older ready item.

## Replanning and Rounds lines

For new-layout projects, the ready-marker instructions here are superseded by
[Drafts and ready work folders](#drafts-and-ready-work-folders).

Arrived in: 0.6.0

Since 2026-11-28 the Work items rules in `.bc-agent/AGENTS.md` describe how an item shows that its
plan is being redone: a `Replanning: <reason> — decides: owner|agent` header line that replaces
`Ready for agent:` while the item stays in its folder, a `## Replan notes` section, `Superseded`
notes on landed steps instead of unticking them, and a cumulative
`Rounds: <n> blocking reviews, <m> replans` line. `work_index.py` marks a replanning item in the
Folder column, fails on `Replanning:` next to `Ready for agent:`, and `--json` reports `replanning`
and `rounds`. Check: the project's `.bc-agent/AGENTS.md` lacks the sentence starting
"`Replanning: <reason> — decides: owner|agent` marks". To adopt it:

1. In `.bc-agent/AGENTS.md`, copy the four rules from `Replanning:` through `Rounds:` from the Work
   items section of a fresh scaffold, below the `Waiting on owner:` rule.
2. Copy the `Replanning:` and `Rounds:` lines from a fresh scaffold's
   `.bc-agent/templates/work-item.md` into the project's template, below `Waiting on owner:`.
3. Copy the script: `cp "<skill-dir>/work_index.py" .bc-agent/scripts/`.
4. Optionally copy the `Replanning:` sentence from a fresh scaffold's `work/README.md` intro.

Without step 3 the lines are still written and read from the item files; only the table marker,
the error and the JSON fields are missing.

## Amended step lines

Arrived in: 0.6.0

Since 2026-11-28 the Work items rules in `.bc-agent/AGENTS.md` say that an integration which changes
or reverts a planned or recorded decision adds an indented
`Amended <YYYY-MM-DD>: <what changed> because <evidence>` line under the step and records the
amendment wherever else the decision is recorded (a decision record, the log), in the same commit.
Nothing parses the line; no script changes. Check: the project's `.bc-agent/AGENTS.md` lacks the
sentence starting "An integration that changes a planned decision records the amendment". To adopt
it, copy that rule from the Work items section of a fresh scaffold, below the rule on superseded
steps (or below `Waiting on owner:` when the project has no Replanning rules).

## Step tick and results ownership

Arrived in: 0.6.0

Since 2026-11-28 the Work items rules in `.bc-agent/AGENTS.md` name one writer for each part of a
step's record: whoever builds a step ticks it in the change that lands it and reruns the work index
script, committing the regenerated index with the tick (when another session commits the builder's
reviewed change, the tick rides in it); the session that runs review and the gate writes the
`Review:` and `Gate:` lines and the blocking-review count on `Rounds:`; reviewers never edit the
item. Nothing parses the rule; no script changes. Check: the project's `.bc-agent/AGENTS.md` lacks
the sentence starting "Whoever builds a step ticks its checkbox". To adopt it, copy that rule from
the Work items section of a fresh scaffold, below the `Review:` and `Gate:` rule (or below the last
work-item rule when the project has none).

## Dashboard reasons that point somewhere

Arrived in: 0.6.0

Since 2026-11-28 the Work items rules in `.bc-agent/AGENTS.md` no longer justify lines with a
dashboard of the package author's, which pointed at nothing a new project has. The `Kind:`,
`Needs owner:`, `Changes UI:`, `Held by:`, `Review:`/`Gate:` and `Spent:` reasons now say "your
dashboard shows it (`work_index.py --json` carries it)"; the order rule says the owner sets the
order "in `order.md` or on a dashboard that writes it"; the tick rule names "your dashboard and
`work/README.md`". Setup also offers a `see-your-work` starter item for choosing a view. Only
wording and the `work_index.py` docstring change; no behaviour does. Check:
`grep -nE "owner.s dashboard|sets this order on their" .bc-agent/AGENTS.md` prints a line. To adopt it,
replace those reasons with the wording from a fresh scaffold's Work items section, and optionally
file the `see-your-work` item from `starter-items.md`.


## Ready/needs-plan tiers and Kind order ladder

For new-layout projects, the ready-marker instructions here are superseded by
[Drafts and ready work folders](#drafts-and-ready-work-folders).

Arrived in: 0.8.0

Since 2026-12-06 `work_index.py` uses four hard tiers (active, blockers of active, `ready` planned items with `Ready for agent: yes` and no open needs-plan blocker, and `needs plan` planned items) and replaces the flat `Top kinds:` line with a `Kind order:` ladder (`security, bug, build, tests, architecture, performance, *, docs, chore, polish`; legacy `Top kinds:` still works as a two-band fallback). Placement inside each tier is soft (`Replanning:` first in `needs plan`, then `Kind order:`, then `Stages:`), and `--check` flags missing items and items on the wrong side of the ready/needs-plan boundary with exact placement instructions. Check: `grep -n "^Top kinds:" .bc-agent/AGENTS.md` prints a line, or `.bc-agent/scripts/work_index.py` lacks `read_kind_order`. To adopt it:

1. Copy the script: `cp "<skill-dir>/work_index.py" .bc-agent/scripts/`.
2. In `.bc-agent/AGENTS.md`, replace `Top kinds: …` with `Kind order: security, bug, build, tests, architecture, performance, *, docs, chore, polish` (or your project's ladder) and update the two `work/order.md` rules in Work items from a fresh scaffold.
3. Optionally update the `work/README.md` intro sentence from three tiers to four tiers.
4. Run `python3 .bc-agent/scripts/work_index.py --place`, then regenerate with `python3 .bc-agent/scripts/work_index.py`.

## Remove the old line when an item becomes ready

For new-layout projects, the ready-marker instructions here are superseded by
[Drafts and ready work folders](#drafts-and-ready-work-folders).

Arrived in: 0.9.0

Since 2026-12-07 the `work/order.md` placement rule in Work items says that when an item already
listed in `work/order.md` gets `Ready for agent: yes`, you remove its old `needs plan` line first.
Then place it with `work_index.py --place` from the current scaffold. Without removing the line,
an item at the top of `needs plan` already sits on the ready side of the boundary, so `--place`
would not re-place it in its `Kind order:` band. Check:
`grep -n "remove its old .needs plan. line" .bc-agent/AGENTS.md` prints nothing. To adopt it, copy
the sentence starting "When adding `Ready for agent: yes` to an item already listed" and its Why
from the `work/order.md` placement rule in a fresh scaffold's Work items section into the same
rule in `.bc-agent/AGENTS.md`.

## Place items with `work_index.py --place`

Arrived in: 0.12.0

Since 2026-12-09 `work_index.py --place` places missing or wrong-tier items in `work/order.md`
without reordering other entries. Apply this migration if either check finds an older scaffold:

- Script: `grep -nF -- '"--place"' .bc-agent/scripts/work_index.py` prints nothing.
- Work items rule: `grep -n -A 18 -F 'Never reorder' .bc-agent/AGENTS.md` shows that the project
  still tells agents to add or move the line by hand instead of running `--place`. If it prints
  nothing, read the placement instructions under Work items directly.

To adopt it:

1. Copy the script: `cp "<skill-dir>/work_index.py" .bc-agent/scripts/`.
2. In `.bc-agent/AGENTS.md`, replace the “Never reorder `work/order.md`” rule in Work items with the rule from a fresh scaffold.

## Kind: map items are never built

Arrived in: 0.9.0

Since 2026-12-07 the Work items rules in `.bc-agent/AGENTS.md` say that items with `Kind: map`
hold unresolved decision maps, are worked through `bc-draft-to-ready` (map mode), and are never
moved to `work/2-active/` or claimed or built by a builder or drain, even when ordered ahead of
build items. Only wording changes; `work_index.py` does not. Check:
`grep -n "Kind: map" .bc-agent/AGENTS.md` prints nothing. To adopt it, copy the
"`Kind: map` items are never built" rule from a fresh scaffold's Work items section into
`.bc-agent/AGENTS.md`, below the `Kind:` rule.

## Built by, Planned by, and Reviewed by headers

Arrived in: 0.9.0

Since 2026-12-07 `work_index.py --json` exposes `built_by`, `planned_by`, and `reviewed_by`
under `header`, and Work items rules + `work-item.md` document `Planned by:`, `Built by:`, and
`Reviewed by:` (`<harness> · <model>:<effort>`). Check:
`grep -n "built_by" .bc-agent/scripts/work_index.py` or `grep -n "Built by:" .bc-agent/AGENTS.md`
prints nothing. To adopt it, run
`cp "<skill-dir>/work_index.py" .bc-agent/scripts/` and copy the `Planned by:` / `Built by:` /
`Reviewed by:` rule and template lines from a fresh scaffold into `.bc-agent/AGENTS.md` and
`.bc-agent/templates/work-item.md`.

## Plan driver and Build driver headers

Arrived in: 0.20.0

Check: `grep -n "plan_driver" .bc-agent/scripts/work_index.py` prints nothing.
Before replacing the project's copy, run the new checker from outside the project:

```sh
python3 "<skill-dir>/work_index.py" --check /path/to/project/work
```

Fix any errors it reports, then copy or merge that script into `.bc-agent/scripts/work_index.py`.
From a fresh scaffold, copy the five-line attribution rule into `.bc-agent/AGENTS.md` in place
of the old rule. Copy `Plan driver:` immediately before `Planned by:` and `Build driver:`
immediately before `Built by:` in `.bc-agent/templates/work-item.md`. Old items need no new lines.

## Full gate evidence

Arrived in: 0.20.0

If the full gate accepts empty or partial test runs or lacks the slowdown warning, keep existing
checks. Merge the timing code from a fresh `scripts/gate` and the Full gate timing note from
`.bc-agent/conventions/validation.md`. Use the project’s runner to check which required tests ran.
Exercise a missing test and empty discovery (both must fail), then two successful full runs in
one clone. The second should print both times.
