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

## Implementation Decisions

Owner decisions, 2026-12-16: only an owner instruction can shelve drafts. No Ready or Active moves. Agents may suggest, never infer from age, stage, blockers, deferral prose or owner waits. No automatic return, even on an empty queue. Keep identifiers, contents and history. Discussion and references are not requests to plan. A clear request to plan the specific item suffices; no special verb required.

Agent decisions, 2026-12-16: use a work-shelved role, default work/1-shelved/, not a second status field. Index as known but outside runnable and ranked work. The index uses open folders for discovery and validates blocker names; filtering before discovery would lose dependencies. Remove only the moved entry from owner order, use normal placement on return, preserve other ranks. Display sequence is explicit, never filesystem sorting. Introduce reader support before emitting a new folder value to strict consumers. Retain the current layout when no shelf exists.

### State model

The item path in the current checkout wins over a cached index or dashboard. Agents recheck identity, scope, blockers and ownership before writing; publish move, live links, order and regenerated index together. No automatic merging of conflicting copies.

| State | Owner action first, then batch planning | Batch first, then owner action | Concurrent, stale or mixed versions |
| --- | --- | --- | --- |
| Ordinary draft | Shelve file or whole folder; batch skips it | Shelve only if still a draft and unclaimed; refuse after promotion | Recheck before promotion or move; conflict stops the affected change, never duplicate |
| Shelved | Restore to Drafts; a named plan request also plans under normal gates | Batch, listing, discussion and drain leave it alone; named request still restores | Repeated restore never clones or bypasses a gate; stale reader must refresh before acting |
| Draft depends on shelved work | If prerequisite restored, still respect unfinished dependency | Extract only independently useful, testable scope as a linked new item; leave blocked remainder in original draft, report why | Recheck links before splitting; reuse existing split on retry, never duplicate scope or release blockers early |
| Ready, active, terminal or idea | Decline shelving, keep state | Normal rules apply, no implied permission to shelve | Stale draft reference cannot move these items |
| Legacy or absent shelf | Upgrade reader and setup before first move; existing files stay put | Old projects keep normal planning | New reader accepts old data; hold first use on old consumers, never map shelved to draft |
| Partial move, duplicate identity or stale order | Reconcile against verified path and history before proceeding; stop on ambiguity | Exclude disputed item and report conflict | On offline return refresh first; no silent overwrite, deletion or renumbering |

The blocked remainder stays out of Ready. If no useful split exists, report the blocker without creating a placeholder. Never extract from the shelf itself. A new item goes through ordinary planning, dependency and review checks; keep real blockers and links in both directions. Preserve any unrelated holds on return.

## Testing Decisions

Use existing runners. L1: file and folder round trips, legacy upgrade, generated index, real dashboard fixture and planning transcripts. L2: enumerate status × request × dependency cases, including no independent scope, retries and stale order. Assert conservation of identities and scope, disjoint counts, stable unrelated order, no implied promotion. Simulated races do not prove cross-machine consistency. L3: exercise conflicting moves and lost blocker checks with targeted mutations on disposable fixtures; never mutate live work. Use paired pressure runs for rule changes, not script tests alone.

## Out of Scope

No timers, reminder queue, automatic classification, manual dashboard transitions, renaming existing statuses, or permission to build a restored item. Do not change unrelated projects from this checkout.

## Further Notes

The downstream dashboard and first adopter are separate delivery boundaries. Carry the display order and fixture contract into their own projects; verify the reader before first use. Completion of shared tooling alone does not mean adoption is live.
