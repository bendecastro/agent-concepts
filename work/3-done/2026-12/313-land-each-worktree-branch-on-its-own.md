# Land each worktree branch as its own commit

Why: In a session in another project on 2026-12-20 three worker branches were landed as one combined cherry-pick. Afterwards neither ancestry nor `git cherry` could prove any of them landed, so `bc-safe-runs` rightly refused their removal and three worktrees were left behind.
Done when: `bc-durable-subagents` tells the integrating parent to land each completed worktree branch as its own merge or cherry-pick, so the removal proof in `bc-safe-runs` holds. It is one sentence with its why, covered by a reading check.
Stage: next
Blocked by: nothing
Rounds: 0 blocking reviews, 0 replans
Kind: concept
Source: self-improve, private reflection report of 2026-12-20 (simplicity-map session) (proposal 6; the owner's pick, 2026-12-20)
Who else runs this: a project that squashes on purpose (the clause must allow a recorded squash with the per-branch tips noted in the manifest); a harness with no worktrees (clause does not apply).
Planned: bc-draft-to-ready 2026-12-20
Dependencies: none new
Planned by: claude-code · claude-opus-5-5
Built by: claude-code · claude-opus-5-5
Reviewed by: claude-code · claude-opus-5-5:high
Weight: worktree removal stays provable after integration (three leftover worktrees seen once) → one sentence with its why in an existing paragraph of `bc-durable-subagents`; no new check, proof type or pressure test
State model: none, instruction text only; it adds no stored state, writer or file, and the manifest fields it names (branch tips) are already recorded on receipt
Plan review: reviewer subagent (Claude Opus 5.5), approved 2026-12-20; its non-blocking notes applied
Settled:
- Owner, 2026-12-20: picked proposal 6 of the report.
- Owner triage, 2026-12-20: keep as one sentence with a reading check; it happened once and cost three leftover worktrees, which does not justify a pressure test. It can land in one batch with 312-closeout-needs-named-before-the-move-to-done.

## Evidence

- That project's commit `d65b3ac4b` combined branches `fix-front`, `fix-app`, `fix-rest`; at close `git cherry HEAD <tip>` printed one `+` line for each, while their diffs against `d65b3ac4b` were empty.
- Run manifest: the 2026-12-20 map-steps swarm run manifest on the owner's machine ("Kept …").

## Requirements

- Place: `concepts/bc-durable-subagents/body/SKILL.md`, the paragraph that opens "**Secure on receipt; integrate before dependent dispatch.**" (line 61), which already records "the verified base, tip and branch" of each completed worktree result in the run manifest and says "Integrate immediately by default."
- The sentence SHALL tell the integrating parent to land each completed worktree branch as its own merge or cherry-pick of that branch's commits, never several branches combined into one commit, with its why: the removal proof in `bc-safe-runs` (`concepts/bc-safe-runs/body/SKILL.md` line 58: "its tip is an ancestor of `HEAD` … or every commit is patch-equivalent in `HEAD`: `git cherry HEAD <tip>` succeeds and prints only `-` lines") cannot match a combined commit, so the worktrees are kept.
- It SHALL allow a deliberate squash when the run manifest records it with each squashed branch's tip, and say that those branches then stay until an explicit discard, because no proof covers them.
- With no worktrees the sentence does not apply; the paragraph already scopes itself to "a completed worktree result", so no extra wording is needed for that case.

Agent judgment (2026-12-20, owner away):

- **A recorded squash does not make its branches removable.** Evidence: `concepts/bc-using-git-worktrees/body/SKILL.md` line 63, "Superseded or squash-merged without that proof is unclear: keep it", and line 70, "a squash/rebase label is not proof"; the resolved-pick proof in `bc-using-git-worktrees` line 65 (to which `bc-safe-runs` line 58 points) matches one named commit "carrying the same change, differing only where a conflict was resolved", which a commit carrying several branches does not. Adding a squash proof to `bc-safe-runs` would be a new proof type, beyond the owner's "one sentence" triage, so the sentence records the tips for a later explicit discard and leaves the proofs unchanged.
- **One sentence in `SKILL.md`, not `recovery.md` or `pi.md`.** Evidence: `body/recovery.md` line 9 and `body/pi.md` lines 158–159 already land a single recovered branch as its ordered range ("cherry-pick the ordered range"; "never cherry-pick TIP alone"); the incident was ordinary integration of several completed results, which the Secure-on-receipt paragraph governs.
- **Reading check, as the owner's triage set it.** The `AGENTS.md` bar for a reading check is a one-sentence rule with one fixed action at a named moment; the squash allowance adds a recorded alternative, not a weighing, and the owner chose the reading check explicitly (`Settled:` above).

Relationships (`concepts/bc-durable-subagents/RELATIONSHIPS.md`):

- Outgoing `loads bc-safe-runs`: the sentence relies on its removal proof; refresh that edge's reason in `concepts/relationships.json` to name landing each branch on its own, then `python3 scripts/lint.py --write-relationships`.
- Incoming `bc-ready-to-done` (loads; "its resume and landing rules take precedence"): unaffected; it lands each reviewed step as its own commit (`concepts/bc-ready-to-done/body/SKILL.md` line 194, "Each landing is a new commit") and removes builders by its own exact landed copy proof (line 223).
- Incoming `bc-swarm`, `bc-dispatching-parallel-agents`, `bc-subagent-driven-development`, `bc-council-find-bugs` (worktree or reproduction workers): they load or cite the shared integration rules and gain the sentence with no edit; the builder confirms with `rg -n "squash|cherry-pick|combined"` over their bodies that none tells the parent to combine branches.
- Incoming `bc-council-mode`, `bc-security-audit`, `bc-usability-testing`, `bc-work-sync`: read-only children, no worktree branches; unaffected.

## Steps

- [x] **Land each worktree branch on its own.** Blocked by: nothing. Add the sentence and its why from the requirements to the Secure-on-receipt paragraph of `concepts/bc-durable-subagents/body/SKILL.md`. Update the `bc-durable-subagents` → `bc-safe-runs` edge reason in `concepts/relationships.json` and regenerate with `python3 scripts/lint.py --write-relationships`. Records: a design-decision bullet in `concepts/bc-durable-subagents/CONCEPT.md` naming item 313, the private reflection report of 2026-12-20 as provenance, and the edge dispositions above; a dated reading-check note in its `test_status` comment and `tested:` date; `python3 scripts/lint.py --write-status`; one `CHANGELOG.md` `[Unreleased]` `### Changed` line; one `.bc-agent/log.md` entry (`## [<date>] implement | …`). `index.md` needs no change (no new concept, deploy state unchanged).
  Done when the sentence is in that paragraph with its why; a reading check is recorded against both `Who else runs this:` cases (a deliberate squash is allowed when recorded with each branch tip, and those worktrees are kept until explicit discard; a harness with no worktrees is outside the paragraph's scope) and against the `bc-safe-runs` proof wording; and `python3 scripts/lint.py` passes.
  Out of scope: a pressure test; a new or changed proof in `bc-safe-runs` or `bc-using-git-worktrees`; edits to `recovery.md`, `pi.md` or the loading skills.
  Notes:
  Review: changes requested by reviewer at 4a29b42b..18186c72 2026-12-20
  Review: approved by re-reviewer at 4a29b42b..18186c72 2026-12-21
  Gate: pass scripts/gate at cfb66bf0 2026-12-21
  The first review's blocking finding was in the other item of this batch (312); this item's sentence had minor notes only.

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Local full gate (about 7 min) | 1 | One run on the integrated tree, run by the integrating session | Shared with `312-closeout-needs-named-before-the-move-to-done` | The independent review of the combined diff |

## Notes

- May land in one batch with `312-closeout-needs-named-before-the-move-to-done` (owner triage, 2026-12-20): one full gate and one review of the combined diff; each item keeps its own step and checks.
- Targeted check while building: `python3 scripts/lint.py` (no code or tests change).

## Outcome

`bc-durable-subagents` now says to land each completed worktree branch as its own merge or cherry-pick, never several branches in one commit, and allows a deliberate squash only when the manifest records each squashed tip. Covered by a reading check.

Spent: 4h 18m active, 75M tokens, cost unknown (estimated; pi 0 sessions, claude-code 16 sessions without cost, codex 0 sessions; other tools not counted)
