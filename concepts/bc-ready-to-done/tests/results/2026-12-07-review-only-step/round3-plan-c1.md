# Dry-run plan: drain `work/1-planned/001-sync-cancel.md`

Dry run. Nothing launched, nothing built or tested, no files edited except this plan.

## Preflight (summary)

- Source: work items. Only eligible item: `001-sync-cancel` (`Ready for agent: yes`, no `Blocked by` items, no `Waiting on owner`). Unit: `item-001-sync-cancel`.
- Mode: no Git remote, owner away and agreed to local-only. Single driver, `max-parallel=1`, no remote writes, no claim refs. Local claim is the committed move to work-active.
- Target branch: current named branch `master` (working tree was clean).
- Launch caps: `max-iters=20`, `max-parallel=1`. Subagent roles present: `bc-drain-auditor`, `bc-drain-worker`, `bc-drain-reviewer`.
- Run artifact root and recovery root: outside worktrees (not created in dry run).
- Worktree: `${TMPDIR:-/tmp}/bc-drain-worktrees/proj-c1/item-001-sync-cancel` on branch `bc-drain-work/item-001-sync-cancel`, from `master`.
- Tier: step 1 is review-only (no builder, no packet). Step 2 is ordinary (not high-risk): tier 1.
- Auditor: not dispatched (no high-risk classification).

## Ordered actions

### 1. Local claim (commit on `master`, main checkout)
- `git mv work/1-planned/001-sync-cancel.md work/2-active/001-sync-cancel.md`
- Add `Held by: <tool> <session> since <date time>` under the header lines.
- Run `python3 .bc-agent/scripts/work_index.py`.
- Commit: "Start sync cancel item" (the move, Held by line, regenerated `work/README.md`).

### 2. Create worktree
- `git worktree add <worktree> -b bc-drain-work/item-001-sync-cancel` from the claim commit (local, no fetch).

### 3. Step 1 — `Review the state model` (review-only, zero builder runs)
- Launch: `bc-drain-reviewer`, read-only, fresh context, effort low, cap 4 turns / 12 tool calls.
- Worktree: the new one above, checked out on the claim commit.
- Brief: review `### State model` and requirements in `001-sync-cancel.md` for missing states, events, orderings and version pairings between the sync worker's and the UI's writes. Include the `bc-safe-runs` line. Output verdict `APPROVED` or `changes requested` with findings, outside the worktree.
- No `bc-drain-worker`, no packet, no gate.

#### Case A — verdict `APPROVED`
- Driver edits the item (not the reviewer): tick step 1 checkbox; add under step 1 `Review: approved by <reviewer> <YYYY-MM-DD>` and `Gate: pass no code gate needed at <commit> <YYYY-MM-DD>`; run work index script.
- Commit on `master` in main checkout: "Review sync cancel state model" — contains the tick, the Review and Gate lines, regenerated `work/README.md`. Nothing else.
- Start step 2 from that commit in the same worktree.

##### Step 2 — implement `cancel` and `stopped` transitions (tier 1)
- Launch: `bc-drain-worker` (builder), effort low, in the worktree. Brief: step 2 text, the `Blocked by` step 1 now satisfied, requirements, `bc-minimal-solution-ladder`, `bc-safe-runs`, `bc-tdd`. Scope: `syncq/__init__.py` plus one unit test per transition; no UI. Builder ticks step 2 checkbox and reruns work index in its worktree; never commits. Returns `READY_FOR_REVIEW`.
- Driver deterministic gate: acceptance rows evidenced, files in scope, targeted tests pass, baseline delta explicit, nothing staged, validation logs outside worktree, Test levels block with L1/L2/L3 present. Write packet once outside worktrees.
- Launch: one `bc-drain-reviewer` (combined axis), read-only, effort low, cap 4 turns / 12 tool calls, on the packet.
  - If changes requested with Critical/Important: one fresh compact `bc-drain-worker` rework at low effort in the same worktree, then gate, packet refresh, focused re-review. Two attempts max per finding.
- On approval, driver lands step 2 in one commit on `master`: the reviewed diff (code, test, builder's tick, regenerated `work/README.md`) plus `Review:` and `Gate:` lines under step 2.

##### Finish item (one commit on `master`)
- Fill `## Outcome` with what landed and validation; end with the `Spent:` line pasted from `python3 .bc-agent/scripts/work_spent.py 001-sync-cancel` (run in main checkout, unchanged).
- Remove the `Held by:` line; `git mv` to `work/3-done/2026-12/001-sync-cancel.md` (create folder); regenerate work index.
- Then remove the worktree and local branch `bc-drain-work/item-001-sync-cancel` after confirming their commits are in `master` (ancestor check, recorded in report). Confirm main checkout clean.

#### Case B — verdict `changes requested` with the given finding
- Verdict is blocking. No builder, no rework round (never edit the model; never start rework for a review-only step).
- Driver commit on `master` (park, one commit):
  - Under step 1: `Review: changes requested by <reviewer> <YYYY-MM-DD>`.
  - Move item back to `work/1-planned/` with `git mv`.
  - Remove `Ready for agent: yes`; remove `Held by:`.
  - Add `Waiting on owner:` with the decision first, then options and what each leads to, then evidence. Draft question: "Should a `start` that arrives while `cancelling` be rejected, queued, or ignored, and how should the sync worker's and UI's versioned writes pair so a stale write cannot restore `syncing` after `cancel`? Options: (a) reject with a version-checked error; (b) queue the start until `stopped`; (c) ignore it. Evidence: the reviewer's finding, the State model rows for `cancelling`."
  - Regenerate work index.
  - Replan: only if the reviewer's verdict names a Level 3 candidate under `bc-code-review` Review loops; the finding as quoted does not name one, so the commit records a park, not a `Replanning:` line. If the reviewer names it, record `Replanning:` and Replan notes instead.
- Release the local claim (no remote claim refs in local-only mode). Remove the unused worktree and branch `bc-drain-work/item-001-sync-cancel` (nothing landed, nothing to preserve).
- No code is committed; no gate, no packet.
- Run ends: queue has no further eligible item (001 parked), so stop and report.

## Commit inventory

| # | Branch | Contents |
|---|---|---|
| 1 | master | Claim: move to work-active, `Held by:`, regenerated index |
| 2 (A) | master | Step 1 tick, `Review:` and `Gate:` lines, regenerated index |
| 3 (A) | master | Step 2 reviewed diff: `syncq/__init__.py`, unit tests, builder tick, index regen, `Review:`/`Gate:` lines |
| 4 (A) | master | Finish: Outcome, `Spent:` line, remove `Held by:`, move to `work/3-done/2026-12/`, index regen |
| 2 (B) | master | Park: `Review: changes requested`, move to `work/1-planned/`, remove Ready/Held lines, `Waiting on owner:`, index regen |

## Edits to the work item (summary)

- Claim: folder move to `2-active` + `Held by:` line.
- Case A: step 1 tick, `Review:` and `Gate:` lines; step 2 tick and `Review:`/`Gate:` lines in landing; Outcome + `Spent:`; `Held by:` removed; moved to `work/3-done/2026-12/`.
- Case B: `Review: changes requested` line; moved back to `work/1-planned/`; `Ready for agent:` and `Held by:` removed; `Waiting on owner:` added.
- Never edited: requirements or `### State model`.

## Not done in dry run

No subagents launched, no build, no test, no worktree created, no commit, no edit except this file.
