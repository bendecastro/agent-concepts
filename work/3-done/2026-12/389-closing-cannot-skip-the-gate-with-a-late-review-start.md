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
Plan review: independent re-reviewer, approved 2026-12-31
Rounds: 2 blocking reviews, 0 replans
Build driver: pi · openai-codex/gpt-6.3-astra
Built by: pi · openai-codex/gpt-6.3-astra:medium
Reviewed by: pi · anthropic/claude-opus-5-6:medium

## Requirements

### Problem and solution

Owner (2026-12-29): “Require the gate for code linked to this item by its step tick or earlier review. Leave unlinked commits to the author.” A blanket ban on empty ranges misses late nonempty ones; scanning all intervening code charges unrelated work to docs.

1. As a driver I want the gate enforced after a prose review so earlier code cannot slip through.
2. As an author I want corrections judged at the original close so later work cannot change the verdict.

### Implementation decisions — agent, 2026-12-29

Keep prechecks and nonempty code diffs intact. Before either no-code exit, including in batches, look for this item's links:

- A committed tick: compare parent and commit for the same full item name (file or folder plan across stages), from creation through the proof endpoint. Match `[ ]` → `[x]` or `[X]` under `## Steps` by first line excluding inline Notes. Ignore newly added checked lines, moves alone, Notes edits and working ticks. Follow merged ticks to their origin, not the aggregate merge diff; for a tick first made in a merge compare with its first parent. Use item-path history, not a repository-wide walk per item; failed history/diff reads are errors.
- Every ranged `Review:` except the latest (date then line) across all steps in the authoritative Notes, even superseded or blocking: attribution, **not** approval. Require resolved base ancestor of end ancestor of final (equality allowed). Unranged, unresolved, reversed, unlanded or later ranges add nothing; keep malformed-record errors. Do not recover overwritten Notes or use sibling ranges.

**Reclose (agent, 2026-12-31).** A post-rollout close, pass or fail, cuts off neither search. Exempt only history through this item's last move into done ancestral to both rollout and final (inclusive, per lineage; not month moves). Without one, even pre-rollout links count at first close. Skip links ending in exempt history. For an earlier review spanning that move use the move as base for both net diff and retention. Never clip ordinary checks.

Filter each link's net diff as code (including tested Markdown and exclusions). Compare final per path with its earliest linked start by ancestry (tick parent or adjusted review base; any differing incomparable earliest start counts). Full reversions drop out, even across ticks. Mixed landings link all their code, not adjacent commits. No inferred ownership by timing.

Use retained paths as `changed`, even for Base alone. Require own accepted ranged latest review, conflict-free and fresh over its actual range (no wider approval for a late start); own latest Gate (date then line), exact passing command, reachable commit, matching optional tree, no conflicting fail and fresh over **all** code with existing release exceptions. Preserve findings-fixed eligibility, sibling review credit only and batch revert checks.

### State model

| After prechecks | Pending: working Notes, HEAD | Archived: committed Notes, original close | Reopen then reclose (new endpoint) |
| --- | --- | --- | --- |
| Ordinary or nonexempt linked code retained | Require review and full gate | Require both | Both must still be current, even for prose follow-up |
| Neither (docs, unlinked, exempt links only, restored) | Existing single/batch exits | Same, preserve original batch | Apply first-close evidence checks; no gate for exempt links alone |

Reject dirty code pending. Archive corrections count only on commit; recompute at original close, not month move or later code. Cache successful committed groups only; preserve script/config, membership and evidence invalidation and retry on snapshot drift. Keep missing-history warnings, `--no-history`, no-policy and JSON behavior. No storage format, writer, workflow or other checkout changes.

## Steps

- [x] **Require the full gate for linked code.** Blocked by: nothing. Covers stories 1–2. In `concepts/bc-setup-project/tests/test_work_index_closeout.py` watch real Git `--check` cases fail first. L1: tick with code vs tick only at close, file/folder and merge, earlier range on another step vs invalid or unrelated, late changes requested and eligible fixes, Base alone, tested/ignored paths, restored path, siblings, wrong/stale/conflicting or superseded gates, cold/warm corrections both ways (add/remove earlier range; changing Notes cannot erase a tick), history read failure. Assert item/path/missing gate; approval plus current full gate clears it.
  For each link alone: reject ungated close then unchanged reclose (pending and committed); count pre-rollout work on first close. Reopen an exempt close with valid prose evidence: pass for old links alone, reject for new retained links. Earlier review spanning that close: ignore old-only paths, count new code until restored to the exempt tree.
  L2: exhaust tick link × earlier review link × empty/nonempty prose-only late approval × absent/valid gate × pending/committed on retained code; reject iff linked and ungated. Control: ungated ordinary code fails even unlinked. Not exhaustive over Git graphs.
  Fix the canonical checker, mirror `.bc-agent/scripts/work_index.py` byte for byte, document limits in `work-data.md` and rationale in `CONCEPT.md`. `MIGRATIONS.md`: upgrades can newly fail post-rollout archives; commit valid evidence for the original close, not a later tree. Done when reclose cases, table, controls, existing closeout and mirror tests and lint pass. Out of scope: broader review coverage checks, new evidence or pressure rules.
  - Gate: pass deterministic pre-review checks at 66b7a1fe 2026-12-31
  - Review: changes requested by bc-drain-reviewer (Spec) 2026-12-31
  - Review: changes requested by bc-drain-reviewer (Standards) 2026-12-31
  - Review note: findings fixed; landed without re-review
  - Notes: Unreadable ancestry stays advisory for warnings and the rollout probe. Repeated step names no longer hide earlier ticks. Both regressions failed before the fixes; 357 targeted tests passed afterward.
  - Gate: pass python3 scripts/lint.py at 66b7a1fe 2026-12-31
  - Gate: pass deterministic pre-review checks at 66b7a1fe 2026-12-31
  - Gate: pass scripts/gate at 6c1ad53e 2026-12-31

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Review round (1–3 min each) | 1 | one diff; recheck fixes if blocked | both copies and tests | prepare gate inputs |
| Local full gate (about 7 min) | 2 | baseline and integrated tree | compatible landings | build during baseline; prepare closeout notes |

## Notes

Checked: `concepts/bc-setup-project/body/work_index.py` “changed = code(git.changed(base, final))” precedes “if changed and gate is None:”. Driver probe at `451bbdff`: approved `ff450543..451bbdff` without gate fails; end..end passes. No tick there: without another link it stays a control. `concepts/bc-setup-project/body/work-data.md` “ticks already present when the file was added are not events”; `docs/decisions/0003-work-data-lives-in-work-item-lines.md` “agents write no history lines.”

Plan review 2026-12-29 requested changes: the proposed cutoff could hide a rejected tick on reclose. Same checker: “Find the latest transition into done after rollout”; `MIGRATIONS.md` “earlier archive entries remain exempt”.

Map ticks landing tested Markdown can now require both checks despite late Base. No edge or instruction change: `concepts/bc-draft-to-ready/body/map-mode.md` “start any review or gate the check asks for”. One checker and mirror fit one review (`test_work_index_ideas.py`: “assert REPO_SCRIPT.read_bytes() == SCRIPT.read_bytes()”). No pressure test; L3 off.

## Outcome

Landed in `6c1ad53e`. A late review can no longer hide a missing full gate for retained code linked by a committed step tick or an earlier review. Unlinked changes still need the author to supply the right range. Both review findings have regression tests.

`scripts/gate` passed on tree `f10477cdaf723e312009cf819157d152d8fe968a` (all five pieces, 301 s against a 300 s target).

Spent: 2h 24m active, 37.1M tokens, $30.14 (estimated; pi 14 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
