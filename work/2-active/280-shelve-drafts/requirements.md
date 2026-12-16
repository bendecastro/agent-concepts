# Shelve drafts without losing the decision

## Problem Statement

New drafts bury work the owner wants to keep but not plan. Sorting those items last still includes them in “plan all drafts”. Treating them as ideas loses the decision to do them. A wait implies someone owes an answer.

## Solution

Give Shelved its own folder and display it between Ideas and Drafts. Shelving moves work back from Drafts, not forward toward Ready. It is optional, not a waypoint every idea passes through.

## User Stories

1. As an owner I can shelve one draft or an explicit set, then ask for all drafts to be planned without exceptions in my prompt.
2. As an owner I can list or discuss saved work without restarting it, restore it as a draft, or request planning directly.
3. As a planner I can separate useful work from a blocked draft without reopening its shelved prerequisite.
4. As a dashboard reader I see Ideas, Shelved, Drafts, Ready, Active in that order, with accurate separate counts and no dashboard shelving controls.
5. As a project maintainer I can adopt the same rules in new and existing projects without moving any current drafts automatically.

## Requirements

Owner decisions, 2026-12-16: only an owner instruction can shelve drafts. No Ready or Active moves. Agents may suggest, never infer from age, stage, blockers, deferral prose or owner waits. No automatic return, even on an empty queue. Keep identifiers, contents and history. Discussion and references are not requests to plan. A clear request to plan the specific item suffices; no special verb required.

Agent decisions, 2026-12-16: use a work-shelved role, default work/1-shelved/, not a second status field. Index as known but outside runnable and ranked work. The index uses open folders for discovery and validates blocker names; filtering before discovery would lose dependencies. Remove only the moved entry from owner order, use normal placement on return, preserve other ranks. Display sequence is explicit, never filesystem sorting. Retain the current layout when no shelf exists.

DECISION: agent choice — Emit `folder: shelved`, `state: shelved` and `rank: null` before testing owner waits, replanning or blockers. The draft fallback in `local_state()` and subsequent `waits-on` override would miscount saved work. Keep headers and dependency edges intact; on restore apply ordinary draft precedence (owner wait, replanning, unresolved blocker, draft), 2026-12-16.

DECISION: agent choice — Treat the new stable enum values as breaking: `work-data.md` permits unknown keys, not unknown values. Emit `format_version: 3` exactly when current folder/state or emitted history (`folder`, `from`, `to`) contains `shelved`; otherwise keep the existing layout-based version 1 or 2. This protects strict readers without changing unaffected payloads, 2026-12-16.

DECISION: agent choice — Recognize the shelf in lifecycle matching and folder labels on both sides of Git renames. Otherwise `work_index.py` treats restoration as creation and stops tracing the original item. Keep existing best-effort Git limits; `--no-history` remains a Git-free snapshot with empty histories, not a rollback strategy, 2026-12-16.

DECISION: agent choice — Before each shelve, including first use, the moving agent checks only the committed `.bc-agent/shelf-readers.md` at HEAD for reader compatibility. Require `Shelf readers verified: v3`, a verification date and either deployed reader versions with fixture evidence for legacy, populated and restored-history payloads or an explicit inventory finding no readers. Refuse without writes if the record is absent or stale: a required field is missing or empty, or the verified version differs from the `format_version` the index would emit after shelving (3). The adopting project maintainer invalidates the record when readers change and recommits verification only after checking all readers or confirming none; the moving agent never queries deployments, 2026-12-16.

DECISION: agent choice — Unclaimed means no outstanding `refs/heads/bc-drain-claims/item-<slug>` where remote claims apply, no planning worktree or live session for the item and no `Held by:` line. If the harness cannot list sessions, substitute the clean Git evidence from `source-work-items.md` (no competing worktree, branch or activation commit) for that check alone. A parked draft can retain a claim through batch push without a header. Stop and report even apparently stale or uncertain ownership until the responsible driver confirms release and the checks pass; shelving never clears claims, 2026-12-16.

### State model

The item path in the current checkout wins over a cached index or dashboard. Agents recheck identity, scope, blockers and ownership before writing; publish move, live links, order and regenerated index together. No automatic merging of conflicting copies.

| State | Owner action first, then batch planning | Batch first, then owner action | Concurrent, stale or mixed versions |
| --- | --- | --- | --- |
| Ordinary draft | After reader and unclaimed checks, shelve file or whole folder; batch skips it | Shelve only if still a draft and unclaimed; refuse after promotion | Recheck path and ownership before each move and every promotion (including replan and resume); only the verified holder may continue its own promotion |
| Shelved | Restore to Drafts; a named plan request also plans under normal gates | Batch, listing, discussion and drain leave it alone; named request still restores | Repeated restore never clones or bypasses a gate; stale reader must refresh before acting |
| Shelved with waits, replanning or blockers | Count only as shelved; retain all holds | Batch cannot act on retained markers | Restore recomputes state; a plan request cannot override a hold |
| Committed draft → shelf → draft | Record one `moved` per transition, preserving creation and prior ticks | After last restore no current shelf entry; historical moves still require v3 | For rollback stop new shelving, restore only as authorized and retain compatible tools/readers while shelf data survives; never rewrite history or downgrade on an empty snapshot |
| Draft depends on shelved work | If prerequisite restored, still respect unfinished dependency | Extract only independently useful, testable scope as a linked new item; leave blocked remainder in original draft, report why | Recheck links before splitting; reuse existing split on retry, never duplicate scope or release blockers early |
| Ready, active, terminal or idea | Decline shelving, keep state | Normal rules apply, no implied permission to shelve | Stale draft reference cannot move these items |
| Legacy or absent shelf | Upgrade setup and verify reader record before first move; existing files stay put | Old projects keep normal planning | New reader accepts old data; refuse shelving if the committed record is absent, incomplete or mismatched against the post-move format (v3); never map shelved to draft |
| Partial move, duplicate identity or stale order | Reconcile against verified path and history before proceeding; stop on ambiguity | Exclude disputed item and report conflict | On offline return refresh first; no silent overwrite, deletion or renumbering |

The blocked remainder stays out of Ready. If no useful split exists, report the blocker without creating a placeholder. Never extract from the shelf itself. A new item goes through ordinary planning, dependency and review checks; keep real blockers and links in both directions. Preserve any unrelated holds on return.

## Testing Decisions

Use existing runners. L1: file and folder round trips, legacy upgrade, generated index, real dashboard fixture and planning transcripts. L2: enumerate status × request × dependency cases, including no independent scope, retries and stale order. Assert conservation of identities and scope, disjoint counts, stable unrelated order, no implied promotion. Simulated races do not prove cross-machine consistency. L3: exercise conflicting moves and lost blocker checks with targeted mutations on disposable fixtures; never mutate live work. Use paired pressure runs for rule changes, not script tests alone.

## Out of Scope

No timers, reminder queue, automatic classification, manual dashboard transitions, renaming existing statuses, or permission to build a restored item. Do not change unrelated projects from this checkout.

## Further Notes

The downstream dashboard and first adopter are separate delivery boundaries. Carry the display order and fixture contract into their own projects; verify the reader before first use. Completion of shared tooling alone does not mean adoption is live.
