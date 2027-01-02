# Work data: the `work_index.py --json` fields

`python3 .bc-agent/scripts/work_index.py --json [--no-history] [work-dir]` prints one JSON object describing every work item in `work/1-shelved/`, `work/1-drafts/`, `work/1-ready/`, `work/2-active/`, `work/3-done/` and `work/4-dropped/` (month folders included). It writes no files, so a dashboard can run it as often as it likes. The other options: `--check [--verbose] [work-dir]` prints the table's warnings and errors to stderr and exits 1 on any error (including an out-of-date table, a closed item outside its calendar-month folder, an unfilled Outcome, or a duplicate item number across any open or closed folders); with more than three warnings of one kind it usually prints one collapsed line per kind, and `--verbose` prints every warning on its own line. This page lists every field, where it comes from, and whether you can rely on it.

- **Stable**: the field is provided by a script implementing this reference, and its meaning does not change. A missing source line gives `null` (or an empty list), never a missing key.
- **Best-effort**: the field is read from text people and agents write by hand, so it can be missing, stale or loosely formatted. Show it, but do not build logic that breaks when it is odd.

`format_version` changes only on a breaking change (a field removed, renamed or given a new meaning). New fields are added without a version change. Ignore keys you do not know, and allow for older scripts with the same version to omit newer keys.

**Compatibility:** Version `3` is required exactly when `shelved` appears in an item's `folder` or `state`, or an emitted history event's `folder`, `from` or `to`. A restored or archived item can therefore require version `3` even with an empty shelf. `--no-history` omits those events, not current shelf items. Neither an empty folder nor the word in free text changes the version. See [reader verification and rollback](MIGRATIONS.md#shelved-work).

Otherwise the layout selects the version. New-layout projects default to version `2`. They report `draft` and `ready` as item and history folder values, even if a ready item still has blockers. The retired `header.ready_for_agent` is omitted except on items still in legacy `1-planned/` (which report `folder: "planned"`). Projects that still use only the old layout return version `1` with legacy folder values; `state` uses `Ready for agent: yes` for `1-planned/` items only. History always preserves `planned` for past `1-planned/` events; a move from `draft` to `ready` is a planning event, not an active-period boundary.

`--no-history` makes no Git calls. Every `history` is `[]`; `head`, `branch`, `created`, `started`, `finished` and `changed` are `null`. If `held_by` is present, its `committed`, `author` and `age_seconds` are `null`. There are no history events, and thus no history authors, in this mode. The rest of the payload comes from the working tree.

## Top level

| Field | Source | Reliability |
|---|---|---|
| `format_version` | the script (`3` for shelf data; otherwise `2` for new layout or `1` for legacy) | stable |
| `stages` | the `Stages:` line in `.bc-agent/AGENTS.md` (default `now, next, later, unscheduled`) | stable |
| `items` | one entry per item file or folder, ordered drafts, legacy planned, ready, shelved, active, done, dropped, then by folder, numeric item number and name | stable |
| `sequence` | [optional authored run](#optional-authored-run) in the selected work directory | stable |
| `warnings` | uncollapsed item diagnostics and any ranking failure (below); `[]` when none | stable |
| `ideas` | idea text and review data from `work/0-ideas.md` | stable |
| `generated_at` | the time the payload was generated (ISO 8601, UTC) | stable |
| `project` | the name of the folder containing `work/` | stable |
| `head` | full SHA of the checked-out Git commit, or `null` when unavailable or skipped; working-tree fields can include uncommitted changes | best-effort |
| `branch` | current Git branch name, or `null` on a detached HEAD, outside Git, or with `--no-history` | best-effort |

Each `warnings` entry has `path` (relative to `work/`), `message` (human-readable text), and `severity` (`warning` or `error`, as in `--check`). Item diagnostics use the item's `path`. They cover malformed `Rounds:`, `Plan driver:`, `Planned by:`, `Build driver:`, `Built by:`, and `Reviewed by:` on open and current-month closed items, and the `Held by:`, `Spent:`, and step-record warnings checked across the archives as well.

With a `[closeout]` policy, each active item with all steps ticked gets the warning `close it now: later merges will make its review stale` if its latest `Review:` is approved, or is a `findings fixed` record the project accepts, and its end commit is an ancestor of or equal to a commit recorded as `Gate: pass <policy.full_gate>` in any item's step Notes. `--check` prints this warning once per covered item without collapsing it. `--no-history` skips it; `--check --no-history` also makes no Git calls and prints that the closeout evidence check was skipped.

For a committed closeout, `--check` reads the step Notes from the same item's current committed archive path and checks them against the original move into done. Commit a correction to those Notes without reopening or changing the order, and give the correction the same review as the original record. Neither uncommitted Notes nor a later tree can prove the earlier closeout. The effective base must precede that closeout and must be the genuine baseline; reachability alone cannot tell the checker which baseline the author intended. For a pending closeout, `--check` still reads working Notes, uses `HEAD` as the endpoint, and rejects uncommitted code changes.

When open items exist but all their `rank` values are `null`, `warnings` includes one ordering error. Its `path` is `README.md` for a table-ordering failure or `0-ideas.md` if the ideas file is missing. The `message` names the reason (for example, an unknown name in `order.md` or a dependency cycle). This diagnostic is available with or without `--no-history`; JSON still prints and exits 0. This is not a full `--check` report: it does not include table drift, order checks that do not prevent ranking, closure checks, or the closeout evidence check.

## Optional authored run

Both JSON modes read `sequence.md` in the selected work directory. A missing `sequence` key means an older reader; `null` means no file. The index never creates, locks or edits it. A sibling lock alone does not prevent reading. Nothing here changes rank, eligibility, history, warnings or `--check`. Text is data, never permission to run. The reader does not interpret command tasks; continuation checks the pinned text against separate owner agreement and the reviewed `planRevision`.

For read-only candidate validation, add `--sequence-stdin` to `--json` and pipe the complete proposed Markdown bytes on stdin. This mode returns just the v1 `sequence` object for those bytes against the selected project's current items, not the enclosing work data. Check status and the whole revision; this validates a snapshot, not continuity with earlier bytes or authority to write.

Paste this into `work/sequence.md`:

```sequence
{"version":1,"batches":{},"steps":[
  {"id":"read","kind":"task","text":"Read handoffs"},
  {"id":"pause","kind":"break"}]}
```

Use UTF-8 Markdown with LF or CRLF, at most 2 MiB (2,097,152 bytes) including prose and progress. Larger files are invalid with both revisions null: the reader stops before hashing an incomplete source. Writers must treat this as unknown state, not absence, and keep the entire replacement within the limit. Surrounding prose is ignored. Reserve fence lines for exactly one `sequence` block followed optionally by one `progress` block, each opened and closed on lines exactly as above (no indentation, trailing spaces, extra backticks or tilde fences). Each body is a single JSON object. Duplicate keys, extra or missing fields and unknown versions are invalid.

A complete example with named work:

```sequence
{"version":1,"batches":{"docs":{"items":["012-intro","018-index"]},"later":{"live":{"folder":"ready","take":2,"exclude":["021-map"]}}},
 "steps":[
  {"id":"read","kind":"task","text":"Read handoffs"},
  {"id":"prep","kind":"plan","batch":"docs"},
  {"id":"first","kind":"deliver","batch":"docs","items":["012-intro"]},
  {"id":"pause","kind":"break"},
  {"id":"second","kind":"deliver","batch":"docs","items":["018-index"]},
  {"id":"links","kind":"investigate","text":"Check links"},
  {"id":"fix","kind":"act","from":"links","text":"Plan accepted repairs"},
  {"id":"finish","kind":"deliver","batch":"later"}]}
```

Use integer `version` 1, a `batches` object and an ordered `steps` array (both may be empty). Step IDs and batch keys are unique within their own namespace and match `[a-z0-9]+(-[a-z0-9]+)*`. Keep IDs when reordering or editing; do not recycle them. Every step requires `id` and `kind`. Supply nonblank string `text` for `task`, `investigate` and `act`; optional but nonblank for `plan` and `deliver`. Omit `text` on new breaks. The only other fields are:

- `task` and `break`: none. A break does not split a batch implicitly. V1 still reads nonblank `text` on old breaks. Preserve it exactly in unrelated edits and completed history. At an unfinished break with text, stop for review instead of consuming it. Show the text as data (“This text won't run”). Only the author may repair it: **Make task then break** previews moving the exact text to a fresh task immediately before the retained break ID; **Keep break only** requires explicit confirmation to drop it. Neither repair starts work.
- `plan` and `deliver`: required `batch` key. Plan alone is fine. One delivery without `items` takes the whole batch. Otherwise every delivery has a nonempty `items` list; together they must partition membership without overlaps, outsiders or omissions, even across breaks. A live partition must match the preview, then the frozen list. When preview is unavailable only count, exclusions and distinctness can be checked; revalidate before use.
- `investigate`: optional boolean `acceptAll`, default false, scoped to this ID only. `act`: required `from` naming an earlier investigation by ID, never by title.

Each batch has exactly one field:

- `items`: ordered, nonempty, distinct local index `name` strings, not paths, filenames, numbers or qualified references. Use at least three ASCII digits, a dash and a nonempty printable suffix without whitespace, slash, backslash, colon or comma. Copy `name` exactly, including a trailing `.md` if present in the index. Fixed membership retains those names and order after moves, closure or reranking. Missing or ambiguous names get a batch diagnostic, never a substitution by number.
- `live`: object with `folder` (`draft` or `ready`), `take` (positive integer) and optional `exclude` (distinct names as above, may be empty). Filter by folder and exclusion, then take the first N in ascending public rank. Missing ranks, ambiguous candidates or too few names leave the preview null with a batch diagnostic. Never filter by eligibility: check current item state and external dependency evidence separately. A foreign wait cannot change selection. The first assigned plan or delivery freezes the query and full ordered names together, even for a subset. Frozen names behave like fixed names thereafter.

Without a progress block the reader supplies this initial state. If supplied, use this complete object; `seen` is null or a previously acknowledged plan hash. Acknowledgement does not mark a step complete.

```progress
{"seen":null,"completed":[],"current":null,"frozen":{},"results":{},"stop":null,"suggestions":{}}
```

The reader supports these assignment and result records. It does not write progress, decide findings, authenticate consent or run work. All progress fields are required. Compare snapshots as JSON values (array order and types matter, object key order does not); do not add default fields to the authored objects.

- `completed` is an ordered prefix of `{id,assignment,outcome}` records with nonblank evidence in `outcome`. `current` is null or the immediately following `{id,assignment}`. Store the exact step object as `assignment.step`, not just the title. For `plan` and `deliver` include `assignment.batch` (the exact definition object) and `assignment.items` (the full ordered list, not the delivery subset). `frozen` maps each assigned live key, and only those keys, to that same ordered list. Never refresh it from a later rank.
- `results` maps assigned investigation IDs to `{findings,decision,accepted,evidence}`. `findings` is an array of `{id,text}` with locally unique IDs using the step ID syntax and nonblank text. `evidence` is nonblank text. `accepted` is an array of distinct finding IDs from that result. `pending` permits none and cannot complete; `reviewed` permits any subset including none; `preapproved` requires the original `acceptAll:true` and every finding ID. A completed investigation requires a resolved result. For `act` include that exact source result as `assignment.result`. An empty acceptance implies no action. Recheck evidence independently: a single file cannot detect a consistent rewrite of all copies of history.
- `suggestions` maps completed planning batch keys to `{groups,reason}`. `groups` is a nonempty ordered array of nonempty arrays of full names. Together they partition the exact assigned membership once each. The order can differ from rank and from the assignment. `reason` is nonblank text. This advice neither edits deliveries nor adds breaks.
- `stop` is null or `{kind,at,reason,next}`. Use nonblank text for `reason` and step IDs for `at` and `next` (null exceptions below). Never infer progress from either ID.
  - `blocked` or `decision`: retain `current` if pinned, including a pending investigation and its findings. Both IDs name that assignment, or the first upcoming step if stopped before pinning.
  - `break`: record the consumed break and its outcome in the completed prefix, clear current and name that last break in `at`. `next` names the first upcoming step or is null at the end. Even a first or last break stops.
  - `finished`: no current, no remaining steps when recorded; `at` names the last completed step (null for an empty run), `next` is null. An empty remainder without such a record does not imply a finished stop.
  - When pending, the unassigned suffix may differ. Keep the old hint even if edited, reordered or deleted; it cannot refer back into the completed prefix or override a pin. Compare it with the first uncompleted step on explicit return. An appended suffix does not clear a finished stop. No stop, edit or acknowledgement authorizes automatic resume.
- The reader limits live preview expansion to 8 MiB per document, charging 32 bytes plus the ASCII-escaped JSON string length for each candidate added, even if a later shortage discards that list. Excess expansion is invalid, not a truncated selection.

For a present file `sequence` has these fields:

- `revision`: lowercase hexadecimal SHA-256 of all file bytes, including prose. `planRevision`: the same hash over only the bytes after the opening sequence line ending and before the first backtick of the closing line. Include all whitespace and the final line ending; do not normalize or reserialize.
- `plan` and `progress`: the authored plan and supplied or initial progress. `pending` is true if `seen` is null or differs from `planRevision`.
- `status` in descending precedence: `invalid`, `conflict`, the recorded stop kind, `running` with a current assignment, otherwise `ready`. `steps` lists `{id,status}` in authored order (`completed`, `current`, `upcoming`). `batches` maps each key to `{mode,items}` with mode `fixed`, `live` or `frozen` and ordered names or null for an unavailable live preview. `diagnostics` lists `{id,message}` for affected batches without invalidating unrelated steps. Do not use a diagnosed batch until reconciled.
- For unreadable, malformed or unsupported input, including a symlink or nonregular file, `status` is `invalid`. Inconsistent saved assignments, bindings or frozen records instead report `conflict`. In either case `diagnostics` contains `{id,message}` entries (`id` may be null). Hashes are null when unavailable. `plan`, `progress`, `pending` and `batches` are null and `steps` is empty. Ordinary item data remains available and JSON still exits successfully.

### Sequence coordination

[Reviewed setup](MIGRATIONS.md#sequence-coordination) records exactly one line in the target branch's committed root `AGENTS.md`: `Sequence coordination: standalone-v1` or `Sequence coordination: managed-v1`. The reader checks the tree at `HEAD`, not working edits or earlier settings. In a subfolder it also checks that folder’s committed `AGENTS.md`: a marker there or reached through a link requires reconciliation. An unmarked, missing or outside link target changes nothing.

On an unregistered copy without local status, removing the committed marker restores ordinary rank only, not line saves or runs. If the committed mode changed from managed to standalone, that copy can be registered as standalone with approval. The reader does not discover the old mode. A leftover registration or status still blocks an unmarked copy.

From the independently approved main root, before selection, a run or a write and again before saving, run the installed sibling check:

```sh
python3 -I "<bc-setup-project-dir>/sequence_policy.py" "$PWD"
```

Read `allowed`, not exit status. `read` means inspection only; report source, commit `revision` (null before the first commit) and age if known. `rank` preserves ordinary local ranking under existing checks. `line` allows a local line save subject to the v1 checks below. `run` still needs explicit continuation and independent authorization for each effect. A missing or unreadable answer stops affected work: install the current `bc-setup-project` pack. `remedy` can be shown; keep local routes, settings and diagnostics private.

| `decision` | Meaning |
| --- | --- |
| `setup` | Unmarked, no contrary evidence. Keep rank; enroll before line work. |
| `local` | Verified standalone. All four operations, never a shared writer. |
| `identity`, `upgrade` | Verify checkout and target, or upgrade. Only keep ordinary rank if listed, for example on an unregistered standalone copy. |
| `managed:press`, `replica:press` | Target is `press`; the second result means this is another machine. Route there after verification, never fail over. Apply [Managed checkout](#managed-checkout) before any operation, even without a line. |
| `restore`, `invalid`, `mapping` | Restore the binding or settings, correct invalid values or reconcile aliases. No fallback. |
| `reconcile` | Conflicting, malformed or unreadable evidence: instructions that are not UTF-8, a missing Git object, or a marker read through a link. This includes a registration that disagrees with the committed mode or managed status on a standalone copy. Preserve the evidence and resolve the conflict before retrying. |

Local registration at `<git-common-dir>/bc-drain/checkout.json` binds the enrollment commit (`project`, reported as `enrollment`), canonical main and target. Example produced by setup, not a template to copy:

```json
{"version":1,"project":"1111111111111111111111111111111111111111","main":"/sample/book","branch":"main","policy":"managed-v1","copiesAgree":true}
```

Standalone omits `copiesAgree` and needs no private configuration. The registered commit must still be an ancestor with the same setting. Shallow checkouts can keep ordinary rank but never authorize a line save or run. `indexRevision` is the SHA-256 of the installed sibling `work_index.py`, not the project copy; use the same trusted installation throughout. The policy check doesn't replace history, ownership, reader compatibility or safe-save checks.

Managed only: `${XDG_CONFIG_HOME:-~/.config}/agent-concepts/sequence-binding.json` is private to this machine, for example `{"version":1,"settings":"/sample/shared.json","default":"press"}`. Shared settings might be `{"sequenceMachine":"press","machineNames":{"Ink.lab":"press"}}`. Only omission of `sequenceMachine` in valid settings uses the agreed default. Match the actual hostname exactly, then case-insensitively by full name or its first label; conflicting targets stop. An unmapped hostname stays unchanged. Transfer requires the same all-copy reconciliation as enrollment. Keep mixed installations disabled. Reserve `<git-common-dir>/bc-drain/write-status.json` and the checkout lock for managed coordination; registration creates neither.

**Saving without a run.** Before you save an idea, finding, report, work item or approved change in a managed main checkout, read [saving.md](saving.md) and follow it.

### Managed checkout

A policy decision of `managed:<target>` is permission to **check**, not to write. This interlock applies even without a line. `replica:<target>` never grants line or drain rights; independent local rank still needs separate authorization and this local interlock. Stop on contradictory evidence, mixed client versions, a missing helper or unverifiable routing. Do not enable a shared deployment until every writer agrees.

**Local files.** Use the independently verified real Git common directory's `bc-drain/` on a local filesystem. Only authorized setup creates `write.lock` (mode 0600, persistent, empty) and then, under that lock, `write.identity` (ASCII decimal device, colon, inode, LF; written like status, never over an existing one). An empty lock without identity or status is a setup that died: repeat `init`. Never unlink, replace or write to a lock. Nonempty means damaged: stop. Reject redirection, links, nonregular files, multiple hardlinks or identity drift. Open without following links and close on exec; never pass the descriptor to a child. Take exclusive **nonblocking** `flock(2)` (Python `fcntl.flock`, Bun libc `flock`, flags `2 | 4`), compare descriptor and pathname by device and inode, and the pinned identity by inode only, under lock and before publishing. Why: some filesystems, such as btrfs, can number their devices differently after a reboot, so an unchanged lock would look replaced; the pinned device is only a record. Release by closing. No queuing: a busy lock means another short write is in progress, not lost state. Say so and let the user try again. Neither this nor a sibling lock spans a job, gate, publication or drain.

**Status.** Read `write-status.json` beside the lock as strict UTF-8 JSON with unique keys, exactly `{"phase":"idle"}` or these seven fields:

```json
{"phase":"safe","run":"sample","manifest":"/sample/run/manifest.md","branch":"main","expectedTip":"1111111111111111111111111111111111111111","updated":1800000000,"nextCheck":1800003600}
```

Nonempty strings: run ID, canonical absolute regular manifest path, short target branch, full lowercase commit ID. `updated` and `nextCheck` are integer Unix seconds; require `0 < updated <= now <= nextCheck`. Never infer liveness from age. In the existing manifest start at the last `Checkout owner: ` JSON line. Require `root` (real project path) and `run` to match throughout. Each following `Checkout successor: ` JSON line replaces only the process identity. Verify the **latest** driver’s `pid` and `birth` (`ps -p PID -o stat= -o lstart=` with `LC_ALL=C` and `TZ=UTC`, reject exited/zombie, discard state, join remaining words with spaces). Read `Checkout result: ` JSON lines after the original owner line, including those before succession: the first must be `start`, all with full `tip` IDs. The last must agree on `phase`, `updated`, `nextCheck` and, outside safe, `tip` equal to `expectedTip`. The driver records the scheduled check-in including a verified long wait, not an arbitrary expiration. Use a stable process ID across calls; if the harness cannot prove the live driver, stop. A missed window, lost owner, completed wait without renewal or conflicting evidence stops writes, never releases protection.

| Phase | Peer decision |
| --- | --- |
| `idle` | No run. Take fresh clean branch HEAD even after outside commits; leave status alone. |
| `safe` | Live run between changes. Require exact expected HEAD. A verified commit advances only `expectedTip`. |
| `mutation`, `landing` | Target bookkeeping or landing through exact proof. Refuse. |
| `early`, `final` | Gate, including fixes and rechecks. Refuse. |
| `closeout`, `publication` | Records, local finish, publishing or release. Refuse. |
| Missing, unknown, malformed or unreadable | Refuse. Never default to idle. |

**One writer transaction.** Under the outer lock repeat policy, current registration, route where applicable, owner, phase, branch, HEAD, clean index and worktree including untracked files. Compare the original whole draft base again. A leftover `work/sequence.md.lock` requires investigation, not deletion. For one line operation only take that sibling lock **inside** the checkout lock and follow [Coordinated edits](#coordinated-edits-v1), including continuity. Repeat the checks immediately before mutation, excluding only your own temporary files. Apply the **Progress exception** below at each check, in every phase. For rank or explicit line Save, verify the resulting single commit has the exact previous HEAD as sole parent and changes only `work/order.md` or only `work/sequence.md` respectively. A rank commit may also carry the regenerated `work/README.md`: after writing the order, run the installed sibling `work_index.py` on `work`, never the project's copy, and commit both files unedited. The driver regenerates that index from the committed tree and refuses any other text. Compare authorized bytes with both blob and readback, verify clean index and worktree, repeat policy, ownership, prior status (same file identity and contents) and lock identities. In safe publish the new expected tip under the same lock. A peer cannot advance driver time, release or reopen. An unknown writer or operation has no authority. Never leave a window between commit and status update for a cooperating writer.

**Progress exception.** Disable fsmonitor (`git -c core.fsmonitor=false`) for `ls-files -v -z` and status. Refuse lowercase tags (assume-unchanged) and `S`/`s` (skip-worktree). Restore a full checkout if sparse; otherwise name the path and `git update-index --no-assume-unchanged` or `--no-skip-worktree`. Require an empty `git status --porcelain -z --untracked-files=all --ignore-submodules=none` or just an unstaged modification of `work/sequence.md`. Never allow staged progress.

- Check the line **even when Git reports clean**: filters can hide changes. Require absence on both sides or a tracked regular single-link file (at most 2 MiB), unchanged executable bit. Exact HEAD blob bytes always pass. Otherwise require `progress.json` beside status, same identity and strict JSON rules. Exactly four keys: `root` (real checkout path), `base`, `prior`, `after` (lowercase hex SHA-256 of the entire HEAD line blob, pre-checkpoint file and proposed file respectively). Require matching root and base, and file hash equal to prior **or** after. Otherwise stop and reconcile those bytes.
- Only the continuation helper checkpoints, under both locks in idle or verified live safe at the expected tip. It syncs the line directory, publishes the receipt with the atomic writes and readback below, rechecks, replaces the line atomically, verifies readback and syncs its directory. HEAD and status stay unchanged. This check grants no authority to act in another run: the continuation must separately match the run and manifest before calling the helper. If receipt publication fails, stop before replacing the line. After writer exit reconcile any sibling lock and retain drafts as below. Either side of the rename is valid without confirmation or rollback: holding the outer lock excludes a live writer. Reread before an explicit retry. Never edit the receipt.
- Rank and driver writes leave the line and receipt alone. Explicit line Save uses the whole **working** revision, preserving progress. Retain the authorized draft and parent through verification. Leave the receipt in place: committed bytes match HEAD and the next checkpoint replaces it. If interrupted before commit, reconcile retained drafts, files and staging against the exact prior bytes before retrying. After commit prove the intended bytes and parent; in safe use the interrupted peer proof below if status lags.

**Publish status.** Write all bytes to an exclusive sibling temporary file, reject short writes, flush and fsync, verify temporary bytes, file identity, prior status and lock, atomically replace, fsync the directory and verify identity and contents by readback. If a step fails after the replacement, report it and change nothing else: disk holds the whole old or the whole new status, and the run's results decide between them at the next call. Change nothing in Git until a later call succeeds. Drop the inner lock first, only if still yours. A crash frees the OS lock, not the phase or sibling lock. Preserve the entire draft, files, index and history on refusal. Report phase, age (unknown if unavailable), reason and who can act: the named run's driver, authorized setup if no status ever existed, or the user for a wrong request while idle. A clean HEAD ahead of status after an interrupted commit is **not** permission to adopt it. Dirty or local-only saves can block the drain from finishing. No automatic retry, commit, stash, reset or setup. Only the owner or explicitly authorized maintainer may manually remove a confirmed abandoned sibling after identifying the writer, verifying inactivity against process and run evidence and reconciling bytes and staging.

**Setup and driver.** From the verified root, `python3 -I "<bc-setup-project-dir>/checkout_status.py" "$PWD" inspect` checks and prints status, never grants a later write. For a transition replace `inspect` with `ACTION /absolute/path/to/manifest.md`. Use each run’s existing private manifest, never a parallel ledger. For first setup use its reviewed evidence file. For `restore` use the original manifest and a live authorized process, as for driver calls. Append one `Checkout: ` line followed by a single JSON object with `action`, `root`, `tip` (exact current HEAD), and for driver calls `run`, `pid` (the long-lived driver, an ancestor of the command), `nextCheck`. Never accept these facts from a saved plan. The helper checks the whole request, then appends each driver transition result (`action`, `tip`, `phase`, `updated`, `nextCheck`), at `start` together with the owner line, just before publishing. A rejected validation appends no result. A `start` interrupted before status publication is repeated with `start`, not `recover`, after proving idle and absence again. A disagreement requires recovery. Additional evidence:

- `init` (authorized first setup only) and `start` (idle only): `"absent":["runs","claims","worktrees","landings"]` only after independently proving no outstanding run, claim, related worktree or unpublished landing. Check manifests, processes, worktrees, refs and publication evidence, not just session presence. Never use initialization to repair a lost file. `start` enters safe; `renew` updates only the owner's check-in window.
- `protect`: `phase` names the protected interval. From safe, supply `intervening` (ordered full rank/line commit IDs since `start`, `reopen` or the last verified safe `recover`, default empty; `renew` does not reset that baseline) after reviewing every save, including on early end. `record`: exact `parent`, `tip` and `tree` of a protected commit.
- `replay` in `mutation` or `final`: full new target commit `onto` (also written in the result) and ordered `pairs` of `[old,new]` IDs. The helper computes the unique merge base of the recorded tip, excluding trailing closeout records, and `onto`. Cover every commit from that base through the pre-closeout tip, with single parents on both sides through HEAD. Empty only if that tip is already in `onto` and HEAD equals `onto`. Require the tree Git computes (`git merge-tree`, Git 2.40 or newer); only the installed reader's regenerated work index may differ. An original that edits the index may have a stale table. Require one ordered pair of work-index markers in both it and its parent, with identical bytes outside them after reading CRLF as LF. Replay changes the expected tip, not the phase.
- `reopen` after verified mutation, landing or early pass: `"proof":"exact","pending":false`. For early pass (whether reopening or continuing to final) or `protect` into closeout from final require `"gate":"passed"`, exact `command` and `tree`. For a gate immediately after mutation or landing, and for publication, require `"proof":"exact"`. Never reopen from final, closeout or publication.
- `release`: `"claims":"released"` and `disposition` of `no-landings` from safe (same intervening list), `local` from closeout or `published` from publication, only after all applicable obligations have been verified. The only exempt claims are unchanged holder lines at the same path on the latest recorded `onto` that no recorded commit of this run added. This is the only normal return to idle.
- `recover`: use the original manifest, run, branch and actual HEAD. The same driver may resume. A successor must confirm exit: the recorded PID is gone, its start time differs, or `ps` shows it exited but not yet reaped (state `Z` or `X`), even under another user. If identity is uncertain, stop. The last durable result fixes the phase and tip, even if several calls died before publishing status. Never infer a gate pass. Owner, successor and result lines alone are the history: older requests are never reread, and a line cut short by a crash is ignored, also inside a character. An owner line without any result is a start that never ran. A readable status must match one of those results; if it matches none, the manifest is missing newer ones: find the complete manifest, never edit either file. If status still names the run after its `release` or `restore` result, `recover` just finishes that publication, at any clean HEAD that contains the result's tip. Preserve exempt holders and retained worktrees.
- Otherwise supply `jobs:"settled"` after accounting for processes and waits, `proof:"exact"` after checking reviews and landed copies, `worktrees` as `git worktree list --porcelain` without trailing newlines, `claims` as sorted `[path, full holder line]` pairs under `work/2-active`, and `records` as every `record` result's tip in order. Verify remote claims and gate logs separately. Set `gate` to `pending`, `failed` or `passed` in early/final, `passed` in closeout/publication, otherwise `none`.
- In safe include every verified `intervening` save since the last verified baseline. HEAD must still contain every save the status or a renewal recorded; if one is missing, someone moved the branch back: stop. For a peer commit not reflected in status, supply `saved` with `kind` (`rank` or `line`) and `blob` (`git hash-object --stdin` on **the retained authorized draft**, not the checkout). Without that draft stop. If Git finished a protected operation without a result, supply `interrupted:"record"` or `interrupted:"replay"` and the ordinary evidence above, even if the driver died before requesting it. Use the original reviews, not guesses from HEAD. Once the result exists, omit `interrupted` and resume at that result.
- `restore` is authorized setup only. Supply `authorized:true` and the full `absent` list. With intact active status only a dead driver's abandoned safe/mutation history with no recorded commits qualifies; also supply the reconciliation evidence above, with one worktree, no outstanding local claims and the exact tip.

**Missing or invalid status.** Stop all writes. Never repeat `init`. Require intact lock and pin, the original manifest and independent authorization. For an unfinished run, only `recover` with the evidence above plus `authorized:true` and `absent:["runs"]` after proving **no other run** owns the checkout. After a terminal result or before the first result (including interrupted setup), only `restore` using that manifest. It asks for what first setup asks for, `authorized:true`, the full `absent` list and no local claims, at any clean HEAD: commits made in idle don't matter. A valid status naming another run always wins. Without status nothing on disk shows which run was current: a false absence statement can select the wrong run. Missing manifest, damaged lock or pin, or inconclusive evidence: stop for independent reconciliation; neither call bypasses them.

### Coordinated edits (v1)

Older item readers can ignore `sequence`. An editor needs a supporting reader and a known valid base. A missing key, unknown version, unreadable file or invalid/conflicting state is **not** absence. Do not repair by overwriting, stripping progress or silently converting versions.

1. Save the whole `revision` you read, or explicit absence for creation. Exclusively create the sibling `sequence.md.lock` (create-if-absent, no following links); keep its identity. Record the writer and process ID inside it (the checkpoint writes `checkpoint pid=<pid>`). For a leftover lock, match the writer against the run log, process start and open files; a missing label or reused PID proves nothing. Any existing lock, even apparently stale, means stop. Never auto-break it.
2. Under that lock reread the source as a regular file without following symlinks. Check the exact whole hash or continued absence. On any uncertainty or mismatch stop, reload and reconcile. Only an author creates a missing plan. Hold the lock for a single save, never across work.
3. Validate the candidate against the schema, fresh work data **and prior bytes**. Preserve prose and the other fence byte for byte. Authors edit only the unassigned suffix and unused definitions. Preserve all pinned and completed steps, definitions, membership, bindings and evidence. Continuation changes only progress: pin the next assignment, freeze any live names and acknowledge the validated plan together before acting. Record a verified outcome and clear current together. Keep the old `seen` when checkpointing against a newly edited suffix until it has been reviewed. Never transfer acceptance to changed findings, recycle consumed IDs, discard a result or replay an action to retry a save.
4. Write all bytes to an exclusively created same-directory temporary file, flush and sync it. Recheck lock identity and source type and whole revision (or absence) immediately before atomic replacement. Verify readback against the intended bytes. On failure report uncertain effects separately and reload, never blindly retry. On every exit remove only your own temporary file and your own still-matching lock.

This serializes cooperating local writers, not distributed copies. A plain editor can race even the final check and rename. Coordinate exclusive access before raw edits. Compare version history and execution evidence to reconcile divergent copies explicitly: a self-consistent rewrite of both snapshots and plan may pass the reader. A saved file proves neither effects nor authority.

### Replayable Sequence examples

The client vectors (`concepts/bc-setup-project/tests/sequence-v1.json` in the agent-concepts repository) pair literal UTF-8 `markdown` strings (write without adding a newline) with the full expected `sequence` objects in either JSON mode. For `batch`, index exactly one local item named `025-dashboard-data` and one named `001-base`; current folders and ranks do not matter. Use `sequence.revision` in each named vector as the writer token, not `planRevision`.

| Starting point and order | Expected outcome |
| --- | --- |
| Two creates against absence | First installs `before`; second reloads, never replaces. Continuation cannot create. |
| Author first | On `before`, replace only the plan body with that of `edit`. A pin prepared on `before` is stale. Reload and pin `read` against the new plan hash. Likewise re-preview live batches before pinning. |
| Pin first | `before` → `pin` changes only progress. Reject an author using the `before` revision even though the plan hash matches. Reload, reapply just the suffix → `edit`. A protected text edit is refused; a raw one gives `drift`. |
| Edit during work | Completion based on `pin` now fails. Reread `edit`, verify the same assignment, save `done` without losing the suffix. An author still using `edit` must reload again. |
| Later checkpoints | `decision` retains current until review; `act` binds the reviewed result. `batch` retains frozen names and advice through a break. A stale author must preserve these records on reload. |
| Busy, stale or replaced lock | Reads still work. Do not write or remove another lock. If identity changes, abort and coordinate recovery. |
| Short write, raw change before replace or failed verification | Discard incomplete temporary output; abort on changed source. After failed readback do not assume either version won. Inspect disk and history before proceeding. |
| Partial file or merged histories | Broken fences are invalid; contradictory snapshots conflict. Even a valid-looking merge needs prior versions to detect lost progress; reconcile before either writer resumes. |

## Ideas (`ideas`)

| Field | Source | Reliability |
|---|---|---|
| `count` | number of lines starting with `- ` | stable |
| `items` | text after each `- `, trimmed, in file order; preserves duplicates | stable |
| `last_reviewed` | date from `bc-work-sync`'s `Last reviewed: YYYY-MM-DD (N ideas)` line, or `null` if absent or invalid | stable |
| `review_due` | false with no ideas; otherwise true with no recorded review, after 30 days with a higher count, or after 90 days regardless of count change | stable |

The generated work index shows the count and last review only; the passing of time cannot make it stale.
`--ideas-reminder [work-dir]` separately prints one line, at most once in seven days when a review is due.
It records the day in the project's ignored `.ideas-review-reminder` and does not affect `--check`.

## Per item

| Field | Source | Reliability |
|---|---|---|
| `number` | the numeric prefix of the item name as written (`025`, `1000`), always three or more digits | stable |
| `slug` | the item name after the number (`dashboard-data`) | stable |
| `name` | the full item name (`025-dashboard-data`) | stable |
| `folder` | the lifecycle folder: `shelved`, `draft`, `ready`, `active`, `done`, `dropped` or legacy `planned` | stable |
| `path` | the item file relative to `work/` (`2-active/025-dashboard-data/plan.md`) | stable |
| `title` | the first `# ` heading | best-effort |
| `header` | the header lines below (an object) | stable keys for the layout, best-effort values |
| `steps` | the `- [ ]` / `- [x]` lines under `## Steps` (a list) | stable keys, best-effort values |
| `outcome` | the text under `## Outcome`, trimmed; `null` when the section is missing or empty (may still be the template placeholder) | best-effort |
| `history` | creation, lifecycle moves and step ticks, oldest first; Git source and limits below | best-effort |
| `state` | current disposition, using the precedence below; unlike `folder`, it includes markers and unresolved blockers | stable |
| `external_dependencies` | qualified waits on open items, when present (below) | stable |
| `external_dependencies_complete` | with those records: false for missing, ambiguous, unavailable or truncated evidence | stable |
| `waits_on` | direct `Blocked by:` names of open local items, deduplicated in header order | best-effort |
| `blockers` | all open local items this item waits on directly or transitively, sorted by name and excluding itself | best-effort |
| `unblocks` | direct open local dependents, sorted by name and excluding the item itself | best-effort |
| `order` | 1-based position among recognized open names in `work/order.md`, or `null` if unlisted, shelved or closed; not the literal list numeral | best-effort |
| `rank` | 1-based row number in the generated work table, calculated from the working tree; `null` for shelved and closed items, or for all items when the table cannot be calculated (see `warnings`) | best-effort |
| `progress` | object with `done` (checked) and `total` (all) top-level checkboxes under `## Steps`, as in the table; both `0` with no steps | stable |
| `created` | committer date of the first history event, or `null` when unknown or skipped | best-effort |
| `started` | committer date of the first move into active, or `null` if not recorded or skipped | best-effort |
| `finished` | committer date of the last move into done or dropped, or `null` if not recorded or skipped | best-effort |
| `changed` | committer date of the most recent commit touching the item's files (including files alongside `plan.md` for a folder item), even without a history event; `null` when unknown or skipped | best-effort |
| `held_by` | the `Held by:` line parsed (below); `null` when the item has none | best-effort |
| `replanning` | the `Replanning:` line parsed (below); `null` when the item has none | best-effort |
| `rounds` | the `Rounds:` line parsed (below); `null` when the item has none | best-effort |
| `spent` | the `Spent:` line in the Outcome, parsed (below); `null` when the Outcome has none | best-effort |

For `state`, closed items are `done` or `dropped`. A `1-shelved/` item always reports `folder: "shelved"`, `state: "shelved"`, `rank: null` and `order: null`. Keep it in the dependency graph: it does not satisfy a blocker. Its headers, including holds, remain visible. Show Ideas → Shelved → Drafts → Ready → Active explicitly, not in array order. Count each shelved identity only there, never in the draft or wait totals. The generated README lists a nonempty shelf separately below Ideas. `--place` never inserts it; a stale order entry is an error.

For other open items, including restored drafts, the first match wins:

1. A `Waiting on owner:` line, even with no value → `waiting-on-owner`.
2. A `Replanning:` line, even with no value → `replanning`.
3. An active item → `held` if it has a `Held by:` line, otherwise `active`.
4. A ready or draft item with any unresolved blocker (including a missing or empty `Blocked by:` line) → `waits-on`.
5. A ready item → `ready`; otherwise → `draft`.

The graph fields are empty for closed items. `state: "waits-on"` can occur with an empty `waits_on`: dropped and unknown names are visible in `header.blocked_by` but not in the graph, and a missing or empty `Blocked by:` line gives `header.blocked_by: null`. `state: "ready"` describes candidacy in the new layout, not whether the item is next to claim; use `rank` for table order.

## External dependencies

Local queues need no registry. To look up another project's work, manually create `$XDG_STATE_HOME/agent-concepts/projects.json` (default `$HOME/.local/state/agent-concepts/projects.json`) outside the repositories. Replace these examples with absolute checkout roots, not their `work/` directories:

```json
{"version":1,"projects":{"client":"/projects/client","schema":"/projects/schema"}}
```

Register each canonical directory once. Keys are lowercase ASCII letters and digits with single internal hyphens. Duplicate keys, aliases and unsupported versions invalidate the registry. The reader neither creates it nor consults repository overrides. It matches the consuming directory, not the `project` display name. A linked checkout can use its registered main checkout's identity after Git verification, but reads its own local queue. With `--no-history`, an unregistered checkout cannot borrow an identity.

For example, write `Blocked by: 012-local, schema:1000-api` in `client` and run `python3 .bc-agent/scripts/work_index.py --json` there. Use exact full names (three or more digits, a hyphen and a slug), not paths or numbers alone. `nothing` stands alone. Both JSON modes preserve the declaration and return distinct qualified references in first-seen order on the open item, for example:

```json
{"external_dependencies":[{"target":"schema:1000-api","direct":true,"status":"open","path":["client:030-ui","schema:1000-api"],"reason":"Item still open"}]}
```

`path` starts at the source when its identity is known, otherwise only the target is shown. Display `reason`; branch on `status`. Only `done` (one exact, readable completed item) clears this wait. `open`, `dropped`, `missing`, `ambiguous`, `unavailable` and `cycle` (including a qualified self-reference) do not. An unresolved reference changes ready or draft to `waits-on` even with empty local arrays; higher-priority states remain visible. Static checking validates syntax offline. Table order, placement and local graph fields ignore external edges.

Read again after upstream changes: reopening, renaming or deleting the item can restore the wait without a local edit. Treat a qualified header without matching records as unknown, **not** satisfied: older readers of versions 1–3 may lack this additive field. Versions 1–3 can carry the graph extension. Require the completeness flag for graph support; an absent or false flag cannot prove clearance for a qualified wait. The reader uses lifecycle data, not foreign Git history, configuration or scripts, and grants no permission to run work. Unsafe or unsupported layouts and exceeded read limits (50,000 entries, 1 MiB per plan, 16 MiB per project) report `unavailable`.

A registered project needs at least one known stage. Other numbered folders under `work/` (such as `0-brainstorming/`) contribute no records. The reader checks their names and all descendants, including hidden entries, against the same 50,000-entry project limit. It accepts only real directories and regular files and never opens those files. A link, special file, incomplete scan or name starting with three or more digits and a hyphen makes the whole project `unavailable`. This includes `2026-12-26-idea.md` and `2026-12/`: either could be an item name.

Follow open blockers, including local steps on either side of a project boundary. Records are breadth first in declaration order, one per distinct target. `direct` means the queried item itself names that qualified target. `path` gives a shortest witness except for cycles: a back edge repeats its ancestor at the end, even if a shorter route also exists. A shared descendant alone is not a cycle. Closed, missing, ambiguous and unavailable items stop that branch. No registry identity means no invented source or intermediate keys.

Each query has a 32 MiB witness allowance, shared across all local consumers in forward mode or both groups in reverse mode. Charge 256 bytes per record plus 24 bytes and the JSON-escaped name length per path entry, including repeated cycle entries. This bounds expansion, not total process memory or response size. On exhaustion, lists may be partial or empty. Affected items have `external_dependencies_complete: false` and cannot become ready; reverse reports `complete: false` even if no project is offline.

### Reverse impact

`python3 .bc-agent/scripts/work_index.py --reverse schema:1000-api [--no-history] [work-dir]` prints JSON only. This query alone scans all registered roots. `status` describes the target. `direct` and `indirect` list distinct open dependants (including held and shelved), not items guaranteed to become ready. Paths run from dependant to target, never through a closed intermediate. Direct wins; the target is excluded. Read `complete` before interpreting an empty list. Offline or unreadable roots appear in `unavailable_projects`; ambiguous records, an invalid registry or a target other than open or done also prevent complete coverage. Coverage is relative to registered projects only.

### Client fixtures

Replay these item projections for `client:030-waiting` with a foreign-only wait. Move the producer to done, then reopen it (expect `before` again). For `cycle` it waits on the client; for `partial` it waits on an offline project. `impact` is the reverse response then. `legacy` is unknown, despite its apparent state.

```json
{
  "before": {"state":"waits-on","waits_on":[],"blockers":[],"external_dependencies_complete":true,"external_dependencies":[
    {"target":"schema:1000-api","direct":true,"status":"open","path":["client:030-waiting","schema:1000-api"],"reason":"Item still open"}]},
  "after": {"state":"ready","external_dependencies_complete":true,"external_dependencies":[
    {"target":"schema:1000-api","direct":true,"status":"done","path":["client:030-waiting","schema:1000-api"],"reason":"Unique completed item"}]},
  "cycle": {"state":"waits-on","external_dependencies":[
    {"target":"schema:1000-api","direct":true,"status":"open","path":["client:030-waiting","schema:1000-api"],"reason":"Item still open"},
    {"target":"client:030-waiting","direct":false,"status":"cycle","path":["client:030-waiting","schema:1000-api","client:030-waiting"],"reason":"Dependency cycle"}]},
  "partial": {"state":"waits-on","external_dependencies_complete":false,"external_dependencies":[
    {"target":"schema:1000-api","direct":true,"status":"open","path":["client:030-waiting","schema:1000-api"],"reason":"Item still open"},
    {"target":"offline:010-base","direct":false,"status":"unavailable","path":["client:030-waiting","schema:1000-api","offline:010-base"],"reason":"Cannot verify registered project or work data"}]},
  "impact": {"target":"schema:1000-api","status":"open","direct":[{"item":"client:030-waiting","path":["client:030-waiting","schema:1000-api"]}],"indirect":[],"complete":false,"unavailable_projects":["offline"]},
  "legacy": {"state":"ready","header":{"blocked_by":"schema:1000-api, schema:1000-api"},"waits_on":[]}
}
```

### Adoption checklist

- Match registered canonical roots, not directory names. Keep visibility preferences separate: hide `schema` and verify `before` still shows a qualified wait without a link. Link only accessible projects, never filesystem paths.
- At the API boundary validate versions, qualified identities, booleans, status enum, witness endpoints and reason strings. Require matching direct records for qualified declarations. Show unavailable reasons, cycles and incomplete reverse impact; never infer readiness from local array lengths.
- Refresh the live read on upstream changes even with a cached local queue. Replay the fixtures including reopening and legacy fallback before switching readers. Keep the editor prerequisite until verified adoption. Neither direction authorizes upstream writes.

## Header lines (`header`)

Except for `extra`, each value is the text after the label on its line, trimmed, or `null` when the line is absent or empty. Values stay raw even when diagnostics report an error. For the five attribution lines, only the first value before the first `## ` heading supplies the field. An empty line is malformed even though its value is `null`.

| Field | Line | Reliability |
|---|---|---|
| `why` | `Why:` | best-effort |
| `done_when` | `Done when:` | best-effort |
| `stage` | `Stage:` | stable for open items (the script rejects unknown stages); best-effort otherwise |
| `blocked_by` | `Blocked by:` (comma-separated item names or `nothing`) | stable for open items; best-effort otherwise |
| `kind` | `Kind:` | best-effort |
| `needs_owner` | `Needs owner:` (what the owner must decide or do, and when) | best-effort |
| `changes_ui` | `Changes UI:` (what the user will see change) | best-effort |
| `source` | `Source:` | best-effort |
| `planned` | `Planned:` | best-effort |
| `ready_for_agent` | `Ready for agent:` (legacy only; omit in the new layout unless the item is in `1-planned/`) | best-effort |
| `waiting_on_owner` | `Waiting on owner:` (the owner question) | best-effort |
| `replanning` | `Replanning:` (the raw line; parsed in the item's `replanning` field) | best-effort |
| `rounds` | `Rounds:` (the raw line; parsed in the item's `rounds` field) | best-effort |
| `held_by` | `Held by:` (the raw line; parsed in the item's `held_by` field) | best-effort |
| `plan_driver` | `Plan driver:` (run or `self` with `Planned by:`) | best-effort |
| `planned_by` | `Planned by:` (run) | best-effort |
| `build_driver` | `Build driver:` (run or `self` with `Built by:`) | best-effort |
| `built_by` | `Built by:` (run) | best-effort |
| `reviewed_by` | `Reviewed by:` (run) | best-effort |
| `issue` | `Issue:` in the header block, as written (for example `#123`) | best-effort |
| `extra` | object of unrecognized `Label: value` lines between the title and first `## ` heading; labels as written, first trimmed value per label, `{}` if none; excludes known header labels such as `Issue:` and `Dependencies:` | best-effort |

## Held by (`held_by`)

`Held by: <tool> <session> since <YYYY-MM-DD HH:MM> <UTC or +HH:MM>` names the agent working on the item: its tool (`pi`, `claude-code`, `codex`, ...), its session name or id (no spaces), and when it started, in UTC or local time with its offset (`Held by: pi swift-otter since 2026-11-25 14:05 +01:00`). The agent writes it when it starts or resumes the item and removes it when it stops or the item closes, so a crashed agent leaves a stale line; judge staleness from the age.

| Field | Source | Reliability |
|---|---|---|
| `tool`, `session`, `since` | the parts of the line; all `null` when the line does not match the format (`--check` warns) | best-effort |
| `committed` | committer date (ISO 8601) of the commit that added the current `Held by:` line; `null` when the addition is unknown or skipped | best-effort |
| `author` | author name (not email) from that same commit, or `null` if unavailable or skipped | best-effort |
| `age_seconds` | seconds from `committed` to now; `null` with it | best-effort |

## Replanning and Rounds (`replanning`, `rounds`)

`Replanning: <reason> — decides: owner|agent` marks an item whose plan is being redone; ready items move to drafts, while active items stay active, and the non-JSON run rejects this line in `1-ready/`. `Rounds: <n> blocking reviews, <m> replans` counts the item's blocking reviews and replans, cumulative across replans (singular counts also parse; an omitted replan count means zero, and a trailing period or note in parentheses or square brackets is accepted). `--check` and `--json` check `Rounds:`, `Plan driver:`, `Planned by:`, `Build driver:`, `Built by:`, and `Reviewed by:` in open items and both archives for the current month. Each attribution line names one run (`[<harness> · ]<model>[:<effort>]`); `self` means direct work, not a model. Only `--check` warns about missing attribution. Regenerating the index alone does not validate attribution. The project's `.bc-agent/AGENTS.md` work-item rules say who writes them and when.

| Field | Source | Reliability |
|---|---|---|
| `replanning.reason`, `replanning.decider` | the text before ` — decides:` and `owner` or `agent`; both `null` when the line does not match the format | best-effort |
| `rounds.blocking_reviews`, `rounds.replans` | the two counts as integers; both `null` when the line does not match the format | best-effort |
| `review[].base`, `commit` | the endpoints of a Review range, present only when parsed | best-effort |
| `gate[].tree` | the tree SHA, present only when parsed | best-effort |
| `base[].commit` | the short or full SHA on a `Base:` line; `null` on a malformed line (`--check` warns) | best-effort |
| `text` (all) | the line after its label, trimmed | best-effort |

## History events (`history[]`)

One Git log over `work/` supplies the item events, dates and holder attribution. It follows renames within that directory and pairs ticks within each item's own file changes. Uncommitted changes do not appear in history. Squashes, shallow or rewritten history, and edits below Git's rename similarity threshold can shorten the trail. Without usable Git history the list is empty.

| Common field | Source | Reliability |
|---|---|---|
| `event` | event kind, listed below | stable |
| `date` | committer date (ISO 8601) | best-effort |
| `commit` | full Git commit SHA | stable |
| `author` | Git commit author name (not email), or `null` if unavailable | best-effort |

| `event` | Extra fields | Meaning |
|---|---|---|
| `created` | `folder` | the first recorded commit in the item file’s trail |
| `moved` | `from`, `to` (lifecycle folders) | a commit that moved the item to another lifecycle folder (a move between month folders is not an event) |
| `ticked` | `step` (the first line of the step, without inline Notes) | a commit that turned `- [ ]` into `- [x]` for that step; ticks already present when the file was added are not events |

## Steps (`steps[]`)

| Field | Source | Reliability |
|---|---|---|
| `text` | the step line and its indented continuation lines (joined with newlines), without the `Notes:` part | best-effort |
| `checked` | `[x]` or `[X]` is `true`, `[ ]` is `false` | stable |
| `notes` | the text after `Notes:`, inline in the step or on an indented line below it; `null` when there is none | best-effort |
| `review` | the `Review:` lines in the Notes, parsed (below); `[]` when there are none | stable keys, best-effort values |
| `gate` | the `Gate:` lines in the Notes, parsed (below); `[]` when there are none | stable keys, best-effort values |
| `base` | the `Base:` lines in the Notes, parsed (below); absent unless `[closeout]` is configured and at least one such line exists | best-effort |

## Review, Gate and Base (`steps[].review[]`, `steps[].gate[]`, `steps[].base[]`)

Each result is one line in the step's Notes, starting its own line (an indented line under the step, or right after `Notes:`), oldest first; a later round adds a line rather than replacing one.

- `Review: <approved | changes requested> by <reviewer> <YYYY-MM-DD>`: a review verdict and who gave it (a reviewer agent or role, or `owner`), for example `Review: approved by reviewer 2026-11-25`.
- `Review: findings fixed by <builder> at <base>..<commit> <YYYY-MM-DD>`: the fixes after a `changes requested` verdict in the same step landed without another review. `reviewer` then holds the builder.
- `Gate: <pass | fail> <command> at <commit> <YYYY-MM-DD>`: one run of the project's check command as run, and the short or full SHA the checked tree was built on, for example `Gate: pass make check at 3f2a9c1 2026-11-25`.

A Review may include `at <base>..<commit>` before the date, and a Gate may include
`(tree <tree>)` after its commit. With `[closeout]` in the [work index config](MIGRATIONS.md#drafts-and-ready-work-folders),
`Base: <commit>` can record a docs-only closeout base, and all three labels may start with `- ` inside the Notes.

With `[closeout]`, an empty or prose-only diff from the latest Review base (or `Base:`)
can still require a ranged approval and a passing full gate. `--check` also looks for code
linked to this item by:

- A committed step tick. The same first line under `## Steps`, ignoring inline Notes,
  changed from `[ ]` to `[x]` or `[X]` under the same full item name, even across a move.
  A step added checked or ticked only in the working copy does not count. A merged tick
  links its original commit; a tick made in the merge links the diff from its first parent.
- Any earlier ranged Review in this item's current step Notes, including a blocking verdict.
  Latest means date, then line order across steps. Both commits must resolve and the base
  must lead to the end and then to the closeout. Earlier ranges attribute code, not approval.

Each link counts its whole net code diff, including unrelated changes in that landing, but
not adjacent commits. A path restored at closeout to its earliest linked start drops out;
if starts are incomparable, it must match them all. An earlier close exempts history only
through the last move into done on that lineage ancestral to both rollout and closeout.
A review spanning that move starts there for attribution and restoration. A month move or
post-rollout close never resets the search.

Pending moves use working Notes and HEAD. Archived moves use committed Notes and the original
closeout commit. A late approval still covers only its own range. The gate must be current
across all code, subject to the configured release exceptions. Neither check can establish
ownership of unlinked changes or recover overwritten review records.

| Field | Source | Reliability |
|---|---|---|
| `review[].result`, `reviewer`, `date` | the parts of a `Review:` line; all `null` when it does not match the format (`--check` warns) | best-effort |
| `gate[].result`, `command`, `commit`, `date` | the parts of a `Gate:` line; all `null` when it does not match the format (`--check` warns) | best-effort |
| `review[].base`, `commit` | the endpoints of a Review range, present only when parsed | best-effort |
| `gate[].tree` | the tree SHA, present only when parsed | best-effort |
| `base[].commit` | the short or full SHA on a `Base:` line; `null` on a malformed line (`--check` warns) | best-effort |
| `text` (all) | the line after its label, trimmed | best-effort |

## Spent (`spent`)

`Spent: <active time> active, <tokens> tokens, <cost> (estimated; <sources>)` is the optional last line of a finished item's `## Outcome`, for example `Spent: 2h 10m active, 3.4M tokens, $5.20 (estimated; pi 3 sessions, claude-code no files, codex 0 sessions; other tools not counted)`. If the script is present, the agent that finishes the item runs `python3 .bc-agent/scripts/work_spent.py <item-name>` and pastes a measured line unchanged (`--json` lists the counted sessions). If the script is absent or prints `Spent: not measured (no agent session for this item was found)`, omit the line; never guess. `spent` is `null` when the Outcome has no line. A project may choose to record `not measured` instead: its parsed `spent` measurement fields are `null`, with the line in `text`, and `--check` accepts it.

The script takes the item's active period from its history (first move into `2-active/` to its move out, or now) and counts every session with an entry in that period whose working folder is the project or one of its git worktrees and whose file mentions the item name. Active time sums the gaps between a session's entries in the period, each capped at 15 minutes, so parallel sessions add up. Tokens include cache reads and writes. It reads Pi (`~/.pi/agent/sessions`, with cost), Claude Code (`~/.claude/projects`, tokens only) and Codex (`~/.codex/sessions`, tokens only); `<sources>` gives each tool's session count, or `no files` when its folder is missing, and other tools are not counted. A session that mentions the item only in passing is counted; a worktree removed before the item closes is not matched, but a Pi child (subagent) session, kept under its parent's folder (`<parent-id>/.../*.jsonl` beside `<parent-id>.jsonl`), counts when its parent counts, whatever its folder and whether or not it names the item, as long as it has an entry in the period; a child that matches on its own is counted once, and `--json` gives each session's `via` (`match` or `child of <parent file>`). `WORK_SPENT_PI_SESSIONS`, `WORK_SPENT_CLAUDE_SESSIONS` and `WORK_SPENT_CODEX_SESSIONS` override the folders.

Read the estimate as a rough size, not a bill. Its known limits:

- **Parallel sessions add up.** Two sessions working at the same time count twice, so active time can be longer than the time that passed.
- **Child sessions count whole.** A child (subagent) session of a counted session is counted for its time in the period, even if that child worked on a different item.
- **Some sessions are missed or counted wrongly.** A session that only mentions the item in passing is counted; a session in a git worktree that was removed before the item closed is not found (unless it is a child of a counted session); Claude Code and Codex give no cost; other tools are not read at all.

| Field | Source | Reliability |
|---|---|---|
| `active`, `tokens`, `cost`, `sources` | the parts of the line as written (`1h 5m`, `2.5M`, `$3.10` or `cost unknown`, the text after `estimated; `); all `null` when it does not match the format (`--check` warns) | best-effort |
| `text` | the line after its label, trimmed | best-effort |

Why the records live in work-item lines and git history rather than in a separate store: the agent-concepts repository's decision record `docs/decisions/0003-work-data-lives-in-work-item-lines.md`.
