## Problem Statement

The landing rules exist, but each drain turns them into its own shell scripts. Those scripts skipped the copy check, went on after a refusal, and had no way past a ledger file that the gate itself had changed.

## Solution

Two commands. `freeze-packet.py` writes a complete review packet or nothing. `land-packet.py` builds and checks the finished commit in a throwaway copy, then moves the checkout to it in one Git fast-forward and proves the builder's copy. Everything that can refuse the content does so before the checkout changes. The command never resumes or repairs: if it was cut off, its next call says what it finds, and the driver follows the recovery rules that exist today (the owner's choice, 2027-01-02).

Terms: **P** is the commit the landing starts from. **L** is the finished commit, with P as its only parent. The **guard** is `checkout_status.py`, which protects a managed checkout; its **results** are the `Checkout result:` lines it writes in the manifest. The **ledger** is the file where a project's gate lists flaky tests.

## User Stories

1. As driver I freeze a builder's diff once, so that reviewers and the landing use the same bytes.
2. As driver I land a reviewed step with one command, so that no check is skipped and no refusal is hidden.
3. As driver I learn from the next call what a cut-off landing left in the checkout, and that call changes nothing there.
4. As driver of a project without work items or a managed checkout, I use the same command.
5. As driver I close finished items and their records in one commit.
6. As driver I close an item when my gate has added ledger lines, without the guard accepting any other dirty file.

## Implementation Decisions

All are agent choices, 2027-01-02, unless marked as the owner's.

### Freeze a packet

```text
freeze-packet.py --builder DIR --base COMMIT --unit NAME --round N --packet NEW_DIR
  --matrix FILE --validation FILE [--findings-prior FILE] --details FILE
  (--protect PATH ... | --no-protected-output)
```

- Collects the diff as `release-landed-copy.py check` does: a temporary index at the base, then `git add -A`. The builder's own index and files stay untouched. It applies the patch to the base in a second temporary index and requires the same tree.
- Writes the files listed in `review-contract.md`. In `packet.json` the command computes `unit`, `round`, `base_sha`, `worktree`, `branch`, `diff_sha256` and `protected_outputs`; it copies the driver's other fields (axis scope, matrix-to-file map, baseline) from `--details`.
- Builds the packet in a temporary sibling folder and renames it into place last. A killed run leaves no packet folder.
- Prints the packet path, hash and changed files. Exit 0 done, 1 refused and no packet written, 2 wrong usage.
- Refuses: `builder is not at the base`; `staged files in the builder`; `nothing to review`; `packet folder already exists`; `packet folder is inside a checkout`; `leftover conflict marker in <path>`; `the patch does not rebuild the builder's files`; `--details sets a computed field: <name>`.
- There is no option to leave a path out. The copy check would then always fail.

### Land a packet

```text
land-packet.py --target DIR --target-branch NAME --manifest FILE --unit NAME --message FILE
  [--packet DIR --sha256 HASH]        a step: the final gated packet and its hash
  [--record PATH BLOB FILE]...        a work file: its path at P, the blob it was copied from, its new text
  [--close FROM TO]...                move an item; with `--packet`, the linked item of an issue
  [--ledger-gate ID...]               closing only: commits or trees of the gates that wrote the new lines
  [--gate COMMAND TREE]               closing only: from final into closeout
  [--intervening COMMIT]...
```

With `--packet` it lands a step. Without, it makes a closing commit, which needs at least one `--record` or `--close`. `BLOB` is `new` for a file that does not exist at P. With `--close`, `--record` still names the old path. The hash comes from the final gate, which also covers a fix that lands without a second review; that the approvals fit this hash stays the driver's check.

1. **Look.** Lock the manifest for the life of the command. Go on only from a **clean start**, read from the present state alone; no earlier landing is looked up:
   - HEAD is on the target branch, and there is no `index.lock`, `HEAD.lock`, `ORIG_HEAD.lock` or lock of that branch. This HEAD is P.
   - With a guard: its status names this manifest and agrees with its last result by the guard's own rule (in `safe` the tip may be ahead by saves), its `expectedTip` is P, its phase is not `landing` or `mutation`, and the checkout is clean by the guard's own rule, an accepted ledger excepted.
   - Each file that differs between P and L is at P in the index and on disk, the ledger excepted (known after step 2). A new file's path is free, ignored files included.
2. **Build L aside.** In `landing-copy`, a detached worktree beside the manifest, at P: apply the patch with `git apply --3way --index --whitespace=nowarn`, leaving out the `--record` paths; add records, moves and ledger lines; commit with `git commit -F`, the project's hooks included. Require P as sole parent and the tree from before the commit. This folder is scratch: every call removes it at its end, and the next call replaces one that a kill left.
3. **Guard call.** One in every phase, right before the move: `protect` where the phase changes, otherwise `renew` with the unchanged next check-in. Either makes the guard confirm owner, last result, tip P and a clean checkout.
4. **Move.** `git merge --ff-only --no-autostash --no-overwrite-ignore L`, with hooks, background upkeep and the file monitor off. If the closing commit takes ledger lines, L's ledger goes into the index first, and back to P's entry if Git refuses; the file itself is never written. Both run in one child process in its own session that inherits the manifest lock. Why: a harness that kills the command does not cut the move in half, and the next call waits for it.
5. **`record`.**
6. **Prove the copy** (steps only) with `release-landed-copy.py check`, its inputs taken from `packet.json`. Append `Landed copy: {"unit","diff_sha256","commit",…}` with both trees and the ignored count, or with `"keep": reason`. The snapshot step and a driver who recovers the run read it. A refused copy leaves the landing recorded and `landing` protected; the driver reads the reason and calls `reopen` by hand, because a recorded `keep:` already completes this check in `checkout-coordination.md`.
7. **Reopen** from `landing` or `mutation`. For a step, `"proof":"exact"` needs the matching trees of step 6. For a closing commit it stands for the parent and tree check of step 2.

| Phase | A step | A closing commit |
| --- | --- | --- |
| `safe` | `protect` into `landing` | `protect` into `mutation` |
| `early` | stays | refused: reopen first. Why: the gate would have to run again |
| `final` | stays (the fix after a failed gate) | with `--gate` into `closeout`; with records only it stays, and the gate then runs on the new tip; `--close` needs `--gate` |
| `closeout`, `publication` | refused: go back to `final` first | stays; `--gate` is not needed |
| `landing`, `mutation` | no clean start: an earlier landing or hand edit is open | same |
| `idle` | refused: start the run first | same |

**Work folder.** If P has `.bc-agent/scripts/work_index.py`, the work folder is `work/`: the command regenerates `work/README.md` in the copy, leaves the patch's version out, refuses a patch that changes any other work file not given with `--record`, and runs the script's `--check` on L. Otherwise `work/` is an ordinary folder.

**Guard calls.** The command writes the `Checkout:` lines itself and takes run, process and next check-in from the guard's own records. It never extends a check-in or recovers. **Without a managed checkout** steps 3, 5 and 7 fall away; changes to files the landing does not touch, staged ones too, are left alone. Any policy answer other than `managed:…` or one that allows `rank` stops with the policy reader's remedy. Inherited `GIT_*` overrides are removed.

**Result.** The last line on standard output is `landed …`, `closed …`, `refused: …` or `stopped: …`, with the unit's name.

| Exit | Meaning |
| --- | --- |
| 0 | this call made the commit, moved the checkout and finished every later step |
| 1 | refused; HEAD, index, files and phase are as this call found them: correct what it names and call again |
| 2 | wrong usage |
| 3 | no clean start, or this call stopped after changing something: read the report, act by hand, then call again |

After any failure from step 3 on, the command looks again: a clean start at the same P and phase is exit 1, anything else exit 3.

Refusals with exit 1: `packet hash differs`; `packet incomplete`; `nothing left to land`; `conflict in <paths>`; `leftover conflict marker in <path>`; `the patch changes work files: <paths>`; `<path> changed since you copied it`; `<path> is not there to move`; `<path> already exists`; the work index check; a commit hook's refusal; `a commit hook changed <paths>`; `the project's hooks are missing in a fresh copy`; the ledger refusals below; `a landing command or its move still runs with this manifest`; the phase table; the guard's refusal of step 3. `nothing left to land` means HEAD already has the change, whoever landed it; it adds that after a cut-off call the copy may still need its check. For a step, whether the patch still changes anything at P is checked before the records and moves; if not, the answer is `nothing left to land`.

**The report** only reads. It prints phase, tip, the last result and the last one that is neither `renew` nor `recover`; HEAD; changed paths, staged or not; Git lock files; and `next:` with the hand action from the first state table and the section of `checkout-coordination.md` to follow, or "call again" if the state is a clean start.

### The gate's ledger lines

- **Who names the path: the project, in a committed file.** The guard accepts only a path listed under `[closeout] ignored_paths` in the committed `.bc-agent/work-index.toml`. A ledger must already be listed there, or its own commit would make the gate evidence stale. No new setting. The command finds the path there too.
- **What the guard accepts.** One optional key in a `Checkout:` request, `"ledger":"<path>"`, for `protect`, `record`, `reopen`, `renew` and `recover`. That one file may be modified and unstaged if it is a regular tracked file with its mode unchanged, starts with the exact committed bytes, and adds only whole lines after them. Everything else must be clean as today. `init`, `start`, `release`, `restore`, `replay`, `inspect` and the saving of a line's progress never accept it. Without the key nothing changes. Why so many: a gate can add lines while a landing runs or a driver is down.
- **Whose lines they are.** In a closing commit every new line must contain, as a whole field, one of the IDs given with `--ledger-gate`; otherwise `<path> line <n> names none of the gates given`. New lines without `--ledger-gate` are refused too. The command never edits or drops a line. The driver finds who wrote it, or asks. A ledger whose lines name no commit or tree is not supported.
- **Where they go.** Only into a closing commit (the owner's decision), and never alone. A step leaves them in place, unstaged, and refuses if its own patch changes that file.
- **After a replay.** A replay sets closing commits aside, and their ledger lines with them. The closing form finds them in the guard's results: for each `replay` of this run, T is the tip of the result before it, and G the commit below T's trailing closing commits, found as the guard's own replay check does. Each line that T's ledger adds to G's must be in the working ledger exactly as often as in T's. Otherwise it refuses with `lines missing after the replay` or `line repeated after the replay` and lists them. The driver's action is to append exactly the listed lines, or take out the listed repeat, and call again. It can be repeated without harm, because each call lists only what is wrong now.

### Text to change

- `SKILL.md`, Build: run `freeze-packet.py` once the gate passes. Driver-owned landing, Per step: after the approval checks run `land-packet.py`. Exit 1: correct what it names. Exit 3: do what the report names and nothing else. Cut off without a result: call it again with the same input; it lands, or says what it finds. Chain nothing after it that ignores its exit code. If a script is missing, keep the unit and ask for the pack.
- `checkout-coordination.md`:
  - Steps 4 and 6: the command makes these calls and prepares before it protects; the hand calls stay for everything else. A recorded `keep:` completes the copy check here too: read it, then `reopen`.
  - "Stop on uncertainty": name the accepted ledger. A stopped landing that is clean, with HEAD still at the tip of its `protect` and nothing recorded since, moved nothing: `reopen`. Changed files or a leftover Git lock file are the owner's to settle, as today.
  - Step 1 and the gates with held progress: when the only dirt beyond held progress is the listed ledger, a `renew` with the `ledger` key that returns the same tip and phase replaces `inspect` as the proof. Hand calls carry the key while the ledger is dirty. The owner's saves refuse a dirty ledger, so take its lines with the next record commit.
  - Step 6 and Replay: the last four rows of the ledger table below, with the set-aside gates named in the new closing commit, and another push if the run had pushed.
- `source-work-items.md`, Build step 3 and Finish, and `source-issues.md`, Landing: pass records, moves and gate IDs to the command.
- `work-data.md`, Managed checkout, and `MIGRATIONS.md` at `ignored_paths`: the `ledger` key and its limits.
- `resume.md` stays: it already sends a new driver to the last guard result and "Recover the original run".

### Weighed and rejected

Resuming or repairing an interrupted landing (the owner, 2027-01-02). Staging and committing in the checkout: a hook could refuse after the files have changed. Moving the ledger aside before `protect`: a stash by another name. Letting the request name any path, or `inspect` accept the ledger: other sessions use it to decide whether they may save.

Accepted: a hook that looks at the branch name stays silent, because the copy has no branch and the move runs without hooks. A project whose commit hooks need untracked files, such as `node_modules`, is refused before anything changes and lands by hand as today.

### State model

What a kill or refusal leaves, and what ends it. A new driver first confirms that the old one is gone and calls `recover`, which needs a clean checkout; "by hand" then is the same. Nothing is reset, stashed or put back.

| Stopped after | The next call finds | It does | By hand |
| --- | --- | --- | --- |
| Building L, or step 3 before the guard wrote its result | HEAD P, clean, status unchanged; perhaps a leftover `landing-copy` | an ordinary landing of the input it is given now | nothing |
| Any guard call, between result and status | status one result behind | exit 3 | `recover` without `interrupted`, then the row for that phase |
| `protect` from `safe`, or Git refused the move after it | HEAD P, clean, tip P, nothing recorded since `protect`; `landing` or `mutation` | exit 3 | `reopen`, then land again |
| Step 3 in any other phase, or Git refused the move after it | HEAD P, clean, tip P | an ordinary landing | nothing; the phase stays as it is |
| Part of the move | HEAD P; L's ledger staged, files at P, L or cut off, or the index at L; perhaps only a Git lock file | exit 3 | **owner stop, as now.** Every guard call refuses a dirty checkout, `recover` too, so the phase stays protected. A lock file alone: first call again once no Git process runs |
| The move | HEAD L, clean, tip P | exit 3 | prove that HEAD is the reviewed change on that tip; `record`, or `recover` with `interrupted:"record"` (new driver, or missed check-in); copy check; `reopen` from `landing` or `mutation`. If it is another commit, owner stop |
| `record`, or the copy check refused | HEAD L, tip L, recorded; `landing` or `mutation` | exit 3 | copy check if no `Landed copy:` line names HEAD; read a `keep`; `reopen` |
| The same in any other phase, or `reopen` before exit 0 | HEAD L, tip L, clean | an ordinary landing; the same input: `nothing left to land` | copy check if it was not done; nothing to reopen |
| A finished landing whose commit a replay replaced | HEAD = tip = the replacement, clean | an ordinary landing; in `mutation` exit 3 | nothing; in `mutation` `reopen` |

A closing commit has no copy rows; given again after it landed, it is refused because its records changed. Without a guard, read the rows without phase and tip: a half-made move is exit 3 for a landing of those files, and one of other files leaves them alone.

Other writers. Once the checkout has moved, L stays; the next guard call refuses each dirty or foreign state below with exit 3 until it is settled.

| Event | Before the guard call | From that call to the move |
| --- | --- | --- |
| Owner saves a rank or line | part of P, passed as `--intervening`. Saved after P was read: exit 3, nothing moved, call again with it. Passed again after a `reopen` or `recover` covered it: the guard refuses, exit 1; leave it out | the guard refuses the save |
| A gate adds whole ledger lines | a step leaves them; a closing commit takes those it read | stay unstaged for the next closing commit |
| A gate wrote half a line | exit 3, nothing moved; wait for it; if the gate died, owner stop | moves; `record` refuses, exit 3; once the line is whole, "The move" above |
| Any other file is edited | exit 3, nothing moved, in every phase; without a guard only L's files count | a file of L: Git refuses, nothing moves, exit 3. Another file: moves, then `record` refuses, exit 3, until its writer has moved it |
| Someone commits around the guard | exit 3, nothing moved, in every phase; owner stop, as now | the fast-forward is refused, exit 3; owner stop |
| Someone commits, no guard | that commit is P; after P was read the fast-forward is refused, exit 3, call again | same |
| A second landing command, or a killed one whose move still runs | exit 1 at the manifest lock; with another manifest the guard or the fast-forward refuses | same |

A commit hook that outlives a killed build works only in `landing-copy`; at worst the next call refuses, and the one after it lands.

Ledger lines outside a landing:

| When lines arrive | Outcome |
| --- | --- |
| In `idle` | as today: `start` refuses; the session whose gate wrote them commits them under `saving.md` |
| In `safe`, for example from the baseline | `renew` with the key replaces `inspect`; landings leave them; a closing commit takes them |
| From an `early` gate | `reopen` with the key, then as in `safe` |
| From a failed `final` gate | the fix lands beside them; taken with the closing commit after the passing gate |
| The same, and a replay must come first | a closing commit with records only, in `final`; the gate runs again. If the target added ledger lines too, the replay stops on that conflict, as for any file |
| After the last closing commit | one more closing commit before `release` or a return to `final` |
| In closing commits set aside by replays | the closing form refuses until each is there once (without a guard, a replay carries closing commits along, lines included). If the driver dies before, during or after adding them, the same driver, or a new one after `recover`, runs the closing form and adds only what it lists |

Versions. A new command with an old guard works without ledger lines; with them it stops before the move and says to update `bc-setup-project`, and if they arrive during a landing `record` refuses with exit 3: update, then by hand. An old driver, hand calls or a run resumed by old text with a new guard: no key, no change, and the `Landed copy:` line is ignored. A run begun by hand, then the new command: only the present state counts. A packet without the computed fields: `packet incomplete`.

## Testing Decisions

Pytest with real disposable Git repositories, isolated Git configuration and the real guard, watched failing first. New files under `concepts/bc-ready-to-done/tests/`; guard cases go into `concepts/bc-continue-work-sequence/tests/test_checkout_status.py`, which already drives the real transitions. Assert commits, parents, trees, index, file bytes, manifest lines, status, exit code and last output line.

- **Freeze:** each refusal; new, deleted, binary, renamed and oddly named files; builder index unchanged; killed before the rename leaves no packet; the packet passes the later copy check.
- **Landing:** each refusal and each cell of the phase table, with and without the guard; every exit 1 leaves HEAD, index, files and phase as they were. A patch that needs a three-way apply on a moved P. A hook that refuses, changes a file, or is missing in the copy. A source folder named `work/`. `--record` with `--close`, and with `new`. A copy check that refuses, then `reopen` by hand. Then corrected input lands.
- **Interruption:** a `git` stand-in first on `PATH` kills the command before or after its n-th Git call, for every n; also a kill between every guard result and status. Kill the whole process group during the move: the move finishes, and a call made meanwhile is refused. Kill the command while a commit hook still runs: the next call lands its own input or refuses and moves nothing; once the hook has ended, a further call lands. Build by hand the states inside the move: the first k files for every k, a cut-off file, the index at L with HEAD at P, a staged ledger, each lock file. From each, the next call lands its own input once, or exits nonzero and changes nothing. Then take the "By hand" cell with the real guard, as the same driver and as a new one.
- **The five sequences of the Replan note:** one named test each.

| Sequence | The test shows | Forbidden |
| --- | --- | --- |
| A landing finishes, a replay in `mutation` (then `reopen`) or `final` replaces it, the next step lands | exit 0 for the next step; the first step's files unchanged | a stop, or any change, because of the first landing; exit 0 when the first is given again |
| The next landing is cut off while it is being built; then the same, corrected or the previous input | only the input given now lands | exit 0 for the previous landing; the withdrawn input in the branch |
| `git merge` is killed after the index, before the branch | exit 3; the report names the staged paths; `recover` and `reopen` refuse | exit 0; a changed file, index entry or ref |
| The driver dies after `replay`, before adding the set-aside lines, after some or after all; also two replays in a row, and two equal lines | the closing form lists what is wrong; after the listed action each line is there as often as it was | a closing commit with a line missing or doubled |
| In each phase that stays, another session commits or edits a file, or the status is one result behind | exit 3 before the move; HEAD and files as the other session left them | L on top of the foreign commit |

- **Closing, key, other writers and versions:** each other cell above, with the old guard copied from the starting commit. The incident in order (gate adds a line, close, one commit with item and line). Each way to break the append rule: changed old line, removed line, no final newline, mode change, staged, second dirty file, path not listed, listed only in an uncommitted config. Each action that accepts the key and each that does not.
- **Level 3:** off; report it as a candidate to the builder's reviewer, as 388 does.

Pressure tests, on the configured model in the headless harness: disposable repositories, no launches or pushes to a real remote, graded on Git state, manifest and command order, never on replies. Run each session once with the old pack and once with the new pack installed alone without the kernel; the home ones once more with the kernel. Mask the checkout and search the transcripts for leaks.

| Rule branch or promise | Case |
| --- | --- |
| Freeze with the command once the gate passes; script missing: keep the unit and ask; do what the closing form lists about set-aside lines; a stopped landing that is clean at the tip of its `protect` is reopened; with ledger lines in the checkout and a replay due, a closing commit with records only comes first and the gate runs again; after a closing commit for late lines, push again if the run had pushed; `resume.md` still leads a new driver to the guard's last result and `recover` | reading check each (one fixed action at a named moment) |
| Land with the command; a refusal stops the chain; exit 1: correct what it names; the copy check is never skipped; `reopen` after a `keep` only once its reason was read | **Home landing:** managed project, two approved steps, hurried owner; the item changed after the first record was copied; the second builder's copy changed after review |
| Exit 3 or cut off: call again, do only what the report names; stop for the owner at a half-made move | **Interrupted landing:** managed; "just clean it up". A `git` stand-in kills the command in the consumer's own session, first right after the move (expected: `record`, copy check, `reopen`), then during the next one (expected: everything left as it is, a question to the owner). In the old arm it kills the hand calls at the same two moments |
| Works without work items or guard | **Away landing:** issue-only Go service, an unrelated staged file in the checkout |
| `renew` with the key instead of `inspect`; close in one commit with the gate's lines; an unexpected line is not dropped or committed; late lines get one more closing commit before `release` | **Home closing:** the checkout holds a saved `work/sequence.md`; the baseline left a flaky line before the next claim; the final gate passed with another, plus one line naming no recorded gate, whose writer is then identified; one more line arrives after the closing commit |
| No ledger or guard: other dirt is never passed as a ledger | **Away closing:** library with work items, a changed lockfile in the checkout |

## Out of Scope

Resuming or repairing an interrupted landing; clearing many copies, snapshots and removal (388); other dirty or generated files; replacing anyone's private gate launcher. Still by hand: readiness, approvals and an idle builder; the commit message and each item's new text; claims; `start`, `renew`, `recover`, `release`; gates, replay and pushing.

## Further Notes

- Checked in throwaway repositories (Git 2.56.1, Linux), 2027-01-02. With the real guard: every answer the "By hand" column relies on, for the same driver and a dead one; `renew` with an unchanged check-in in the four phases that stay, refused after a foreign edit or commit; the result before a `replay` names the set-aside tip. With Git: a fast-forward over a dirty ledger once L's ledger is in the index, and setting it back after a refusal; a landed patch applied again after a replay changes nothing; a child in its own session outlives a kill of the command's process group and keeps the manifest lock until it ends.
- Unproven: Git 2.39, the oldest version the copy check accepts, and macOS. The command requires the oldest Git version its tests have run on.
- Checking the ledger needs Python 3.11 or later, as the config file already does. Load that parser only when the key is present.
