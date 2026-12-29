# Closing an item cannot skip the gate with a review range that starts too late

Why: Starting review after code lands can hide a missing full gate.
Done when: With `[closeout]`, late or empty ranges cannot excuse a missing or invalid full gate for retained, linked code. Docs-only items still close.
Stage: next
Blocked by: nothing
Kind: bug
Source: self-improve
Who else runs this: a service needs gate evidence per code item; a manual can close alongside unrelated commits.
Planned: bc-draft-to-ready 2026-12-29
Dependencies: none new
Plan driver: pi · openai-codex/gpt-6.3-astra
Planned by: pi · openai-codex/gpt-6.3-astra:high
Weight: Close a demonstrated gate bypass → check existing evidence only when the ordinary code diff is empty.
Plan review: pending
Rounds: 1 blocking reviews, 0 replans

## Requirements

### Problem and solution

Owner (2026-12-29): “Require the gate for code linked to this item by its step tick or earlier review. Leave unlinked commits to the author.” A blanket ban on empty ranges misses late nonempty ones; scanning all intervening code charges unrelated work to docs.

1. As a driver I want the gate enforced after a prose review so earlier code cannot slip through.
2. As an author I want corrections judged at the original close so later work cannot change the verdict.

### Implementation decisions — agent, 2026-12-29

Keep prechecks and nonempty code diffs intact. Before either no-code exit, including in batches, look for this item's links:

- A committed tick: compare the same full item name (file or folder plan, across stage moves) in parent and commit, through the proof endpoint, back to creation or the preceding closed period. Match `[ ]` → `[x]` or `[X]` under `## Steps` by first line excluding inline Notes. Ignore added checked lines, moves alone, Notes edits and working ticks. Follow merged ticks to their originating commits, not the merge's aggregate diff; for a tick first made in a merge compare with its first parent. Count code in that landing, not adjacent commits. Use item-path history, not a repository-wide walk per item; a failed history/diff read is an error, not empty proof.
- Every ranged `Review:` except the latest (date then line) across all steps in the authoritative Notes, even superseded or blocking: attribution, **not** approval. Require resolved base ancestor of end ancestor of final (equality allowed). Unranged, unresolved, reversed, unlanded or later ranges add nothing; keep malformed-record errors. Do not recover overwritten Notes or use sibling ranges.

Take only paths in each link's net diff under the existing code filter (including tested Markdown and exclusions). For each such path compare final with its earliest linked start by ancestry (tick parent or review base; if incomparable, any differing earliest start counts). This drops full reversions, even across multiple ticks, without counting unrelated paths. Attribution is per path, not per hunk: mixed landings link all their code. No inferred ownership by timing.

Use retained paths as `changed`, including for a late Base alone. Run the existing code checks, not just a Gate presence test: own ranged accepted latest review, conflicts and freshness; own latest Gate (date then line), exact passing command, reachable commit, matching optional tree, no conflicting fail and fresh over **all** code with existing release exceptions. Keep review freshness scoped to the actual latest range; don't invent a wider approval or require a new review solely for a late start. Preserve findings-fixed eligibility, sibling review credit only and original batch revert checks.

### State model

| Evidence after ordinary prechecks | Pending move: working Notes, HEAD | Archived: committed Notes, original close | Correction after archive |
| --- | --- | --- | --- |
| Ordinary or linked code retained | Require both checks; dirty code rejected | Require both checks | Ignore working edits; on commit recompute against original close |
| Neither (docs, unlinked, restored) | Existing single/batch exits | Same, remember original batch | Reclassify on commit, not on month move or later code alone |

Reclosing resets the endpoint. Cold and warm verdicts must agree: cache successful committed groups only; preserve script/config, membership and evidence invalidation and retry on snapshot drift. Preserve pre-rollout exemptions, missing-history warnings, `--no-history`, no-policy and JSON behavior. No stored format, writer, workflow or other checkout changes.

## Steps

- [ ] **Require the full gate for linked code.** Blocked by: nothing. Covers stories 1–2. In `concepts/bc-setup-project/tests/test_work_index_closeout.py` watch real Git `--check` cases fail first. L1: tick with code vs tick only at close, file/folder and merge, earlier range on another step vs invalid or unrelated, late changes requested and eligible fixes, Base alone, tested/ignored paths, restored path, siblings, wrong/stale/conflicting or superseded gates, cold/warm corrections both ways (add/remove earlier range; changing Notes cannot erase a tick), history read failure. Assert item, path and gate diagnostic where missing; valid approval plus current full gate clears it. L2: exhaust tick link × earlier review link × empty/nonempty late approval × absent/valid gate × pending/committed on retained code; reject iff linked and ungated. This finite table doesn't cover arbitrary Git graphs. Fix the canonical checker, sync `.bc-agent/scripts/work_index.py` byte for byte, describe the limit in `work-data.md` and record rationale in `CONCEPT.md`. Done when table, controls, existing closeout and mirror tests and lint pass. Out of scope: broader review coverage checks, new evidence or pressure rules.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Review round (1–3 min each) | 1 | one diff; recheck fixes if blocked | both copies and tests | prepare gate inputs |
| Local full gate (about 7 min) | 2 | baseline and integrated tree | compatible landings | build during baseline; prepare closeout notes |

## Notes

Checked: `concepts/bc-setup-project/body/work_index.py` “changed = code(git.changed(base, final))” precedes “if changed and gate is None:”. Driver probe at `451bbdff`: approved `ff450543..451bbdff` without gate fails; end..end passes. No tick there: without another link it stays a control. `concepts/bc-setup-project/body/work-data.md` “ticks already present when the file was added are not events”; `docs/decisions/0003-work-data-lives-in-work-item-lines.md` “agents write no history lines.”

One checker used at closeout; no migration. Use the project's test runner for the closeout tests and adjacent `test_work_index_ideas.py` (“assert REPO_SCRIPT.read_bytes() == SCRIPT.read_bytes()”). No agent instruction change or pressure test; L3 off.

Independent plan review, 2026-12-29 — changes requested. The proposed tick search stops at a preceding close. The checker only inspects the latest move into done, so reopening and reclosing a rejected item without changing Notes could hide a retained code tick. Before promotion, reconcile both link types across closes and the rollout boundary. Test a rejected close followed by an unchanged reclose and an exempt pre-rollout close. Clarify that the nonempty late range in the table is prose-only; account for older archives, map ticks and upgrade guidance.

## Outcome
