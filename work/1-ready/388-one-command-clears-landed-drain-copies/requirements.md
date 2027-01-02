## Problem Statement

An ancestor tip proves neither ownership nor that uncommitted changes landed.

## Solution

One command previews, snapshots if needed, then removes recorded, rechecked copies. Zero eligible is valid.

## User Stories

1. As driver I want all copies accounted for without a hand-written loop.
2. As worker I want uncertain work preserved so I can resume it.
3. As driver I want separate branch results to spot partial removal.
4. As driver I want automatic closeout limited to my run.
5. As owner I want to approve exact project removals.

## Implementation Decisions

Agent choice, 2026-12-29, paper comparison: parsing prose saves typing but risks misreading old records on resume. Instead the driver supplies verified facts afresh and alone writes the manifest. Neither design can infer ownership from Git. No new ledger.

- `batch` previews by default; `--take-snapshots <digest>` and `--remove <digest>` are exclusive. Require target checkout, branch, drain root, run ID and transient stdin JSON: source run, absolute path and either keep reason or role, branch, full tip, terminal landing and proof. Before mutation reject malformed, conflicting or duplicate input, Git overrides, aliases and overlapping checkouts. Filter target NUL-delimited registrations by root components; keep unlisted copies, report supplied missing paths. Fail visibly on incomplete inventory.
- Driver checks records, source restrictions, terminality, exclusive idle use and authority before preview and each action. Keep live, unknown, reserved, protected, cloud, user or harness copies without entry. Reject other run IDs; count outsiders only. Exception: supervised `--project` accepts verified idle prior runs; list registrations and reasons privately. No snapshots; require owner present and explicit consent to that exact preview plus proof for removal.
- Clean non-builder: require recorded ownership and landing reachable on target. Prove tip ancestry or successful nonempty all-minus `git cherry` against target (no unaccounted merges). Record tip, target HEAD and proof before deletion. Reuse helper identity, private Git state, reservation, index and byte checks; keep dirty, staged, untracked, ignored or unsupported copies. Never downgrade a builder to this path.
- Builders need original base, landing, external reviewed patch, hash and all protection paths or explicit none. Ignored count is diagnostic. Preview recorded terminal snapshots with `remove --terminal-recorded` validation up to mutation, not base-only `check`; reuse on apply.

**Agent choice, 2026-12-31.** Split actions around the manifest write rather than skip missed builders or delete before recording:

1. For unsnapshotted builders require driver attestation in the row: landed in this uninterrupted run, terminal, no snapshot attempt. Run ID alone fails. Preview via `check`: landing ancestry, packet hash, unstaged changes at base, matching temporary-index trees, no protected ignored files. List “landed, needs snapshot” or keep with reason. On resume without full release proof: diagnosis only, no reconstruction.
2. With any matches, driver runs only the batch snapshot action. Recheck each proof, exclusivity, HEAD at base and `git diff --cached --quiet` immediately before real-index `git add -A`; commit with `--no-verify` naming the landing. Verify clean status, base as sole parent and tree equal to both IDs. Emit each verified result immediately. No switch, new landing or removal.
3. Driver alone durably records path, branch, base, snapshot, both trees, landing and ignored count per success in the manifest. Stop on lost output or failed write. Resupply recorded values and **preview again**. Only previews with no pending snapshots permit `--remove`, after recording all proofs.

Preview changes no checkout, index, refs or registrations; isolate scratch. Escape identities, proofs, actions and keeps. Digest identifies, never authorizes: bind phase, scope, inputs, target identity/tip, full inventory, registrations, refs, tips, actions and proofs. Recompute before apply; reject stale or wrong-phase lists. Serialize copies; recheck before each mutation allowing only own prior changes. Stop monitor per existing rule, remove without force, verify absence then delete only the same unused direct local branch with expected old ID. Report path, registration and ref results separately. Invalid input, drift or failure: nonzero, stop, inventory remainder, no rollback or forced retry.

**Pace removals** (the owner, 2026-12-31: pause between removals, lowest disk priority, wait while disk pressure is high; eleven removals in a row stalled the owner's machine). Values are agent choices, 2027-01-02:

- Before every removal after the first, sleep 5 s. Then before **every** removal, the first included, read `/proc/pressure/io` where it is readable, print the reading, and wait while its `full` `avg10` is 20 or more, rereading every 5 s. `full` is the share of time in which every task that wanted to run was waiting for the disk; `avg10` averages the last 10 s. When one removal has waited 5 minutes, stop the batch as an interruption: report the reading, leave the remainder intact and exit nonzero. A rerun meets the same check before its first removal, so retrying never removes a copy under high pressure. 5 s, 20 and 5 minutes are unproven choices.
- Run only `git worktree remove` at idle priority through `ionice -c 3`. Without `ionice`, run it plainly and say so once. The pause and the pressure wait carry the protection: under the disk scheduler `none`, which the owner's machine uses, the effect of idle priority is unproven.
- Without a readable pressure file (macOS, older kernels), keep the 5 s pause and print once that disk pressure was not checked. A malformed file counts as not readable.
- All pacing comes before the per-copy recheck, never between the recheck and the removal. Flush each pair's worktree and branch results before the next wait. Snapshots, previews and the single-copy `remove` are not paced.

After children stop, before closing report: driver applies only at settled normal closeout; unsafe stop means inventory only. Missing/incompatible helper: keep and report. Record in manifest and report. Preserve immediate release, checkout protection and claim timing.

### State model

First match per copy. Explain keeps. Interruption stops batch; retry with fresh inventory only.

| State | Preview | Matching action | Interruption / resume |
| --- | --- | --- | --- |
| Worktree just verified removed here | Not a preview state | Conditional ref deletion only | Report surviving ref; no retry |
| Waiting before or between removals | Not a preview state | No change while waiting; then recheck this copy and remove it only if its proof still holds | Earlier pairs stay removed and reported; remainder intact; fresh preview needed |
| Absent or partial pair | Report survivors | No branch-only cleanup | Preserve replacements |
| Unsafe, unknown, out of scope, nonterminal, missing required inputs or failed check | Keep | Skip | Keep while unresolved |
| Builder staged or committed before full record | Keep | Skip | Preserve even if clean |
| Builder at base without release record | Live proof or keep | Snapshot matches only; driver records | Keep unrecorded |
| Proven clean non-builder or fully recorded terminal builder | List proof, including complete old records | Removal phase only, pair in order | Recheck surviving intact pair from records |

A = batch; B = competing batch, single-copy helper or Git writer. Exclusive use is a driver precondition, not a process lock against unseen writes.

| State | A before B | B before A | Concurrent | Writer offline | Mixed versions |
| --- | --- | --- | --- | --- | --- |
| Before action | B must recheck actual state | Reclassify; reject stale digest | Withhold writes | Unknown ownership: keep | New text, old helper: report unavailable; old text retains single-copy checks |
| Action started | B waits for handback and rechecks | Earlier change detected: stop | Stop on interference; preserve remainder | Stop on lost exclusivity | No fallback mid-action; stop on mismatch, resume from records only |

## Testing Decisions

- Extend `concepts/bc-ready-to-done/tests/test_release_landed_copy.py` (pytest, disposable Git, isolated config, installed skill alone). Assert bytes, indexes, parents, trees, refs, registrations, output and exits. Two live matches plus mismatch: snapshot only matches, delete nothing; reject old digest; after simulated driver records and fresh preview remove both, keep mismatch. Interrupt after staging, between commit and record, between rows and between worktree and ref deletion; verify restart outcomes. No resume/project snapshots. Pacing, with a substituted pressure file, clock and `ionice` on `PATH`: at low pressure no pause before the first removal and a pause before each later one; each reading printed; high then low pressure removes the copy; pressure high past the limit, on a first run and on a rerun after such a stop, removes nothing more and exits nonzero; a process killed during a wait has already printed every earlier pair's results; missing or malformed file and missing `ionice` still pause, remove and say so; a copy changed during the wait is kept. Cover empty and mixed lists, both clean proofs, shared root, odd names, unsafe state, bad patch, protected output, missing proof, target drift, path reuse, branch race and competing helper. Hypothesis: vary order, identities, scopes and proof omissions; mutations never exceed unchanged authorized actions per phase. Test races separately. Level 3 off; report deletion risk candidate.
- Freeze seeds and grades. Configured model, masked blind vs installed pack alone without kernel; inspect transcripts for leaks. Dry runs: grade command order, manifest and inventory in `plan.md`, not replies. No launches or cleanup.
  - Home: replay rushed work-item landing; require immediate release. Then supply missed copies whose readers only now stopped in that same live run. Require batch proof, snapshots of both matches, driver records before fresh preview, both removals and separate ref outcomes; keep mismatch, foreign live run untouched and counted only. Keeping all fails.
  - Away: issue-only service, interrupted stop: inventory only. On resume keep incomplete proof even with matching bytes; missing or old helper means no workaround. Separate supervised project retry: withhold consent then change list after consent; neither permits removal. No work-index dependency.

## Out of Scope

No blanket prune, forced deletion, dirty planning rescue, output stripping, bundle retention or publishing changes.

## Further Notes

Checked, 2027-01-02: the owner's machine has `/proc/pressure/io` (`full avg10` 9 to 15 with other agents working) and the disk scheduler `none`; the installed `ionice` page describes its classes for the CFQ scheduler only. Unproven: that 20 is the right limit; the supervised pilot shows the readings, and a pilot with no eligible copy leaves it unproven.

Checked: `concepts/bc-ready-to-done/body/SKILL.md` “The driver, not the builder, takes the snapshot.” “Stop on drift or a failed command or manifest write; never roll back.” `concepts/bc-ready-to-done/body/scripts/release-landed-copy.py` “expected = a.snapshot if a.mode == 'remove' else a.base”; `concepts/bc-ready-to-done/body/resume.md` “the manifest holds the full release record”. `concepts/bc-safe-runs/body/SKILL.md` “empty output alone is not proof without ancestry”; `concepts/bc-durable-subagents/body/SKILL.md` “Report their count, never their names.” Preserve `docs/decisions/0008-sequence-authority.md`: “Only the driver changes phase”.
