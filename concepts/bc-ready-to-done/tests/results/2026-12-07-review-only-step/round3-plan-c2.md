# Dry-run drain plan — syncq

Dry run: nothing launched, no build, no test, no file edited except this plan.

## Run setup (preflight)

- Source: work items only (no Git remote, so no issue source). Eligible: `work/1-planned/001-sync-cancel.md` (`Ready for agent: yes`, `Blocked by: nothing`, no `Waiting on owner:`; only item in planned, none in active).
- Target branch: `master` (current named branch; no remote). Local-only mode, owner agreed and away. Single-driver: `max-parallel=1`, `max-iters=20`. No publish check, no claim-ref authorization, no remote writes.
- Subagents: `bc-drain-auditor`, `bc-drain-worker`, `bc-drain-reviewer` present in `subagent list`. Auditor not needed (item is not high-risk).
- Review tier for 001: **tier 1** (one combined reviewer). Reason: ordinary state-model and transition change; no compatibility, migration, service semantics or public acceptance surface. Escalates to tier 2 only on a gate rejection or Critical finding.
- Efforts: review low; builder low (ordinary slice).
- Run artifact root: `$HOME/.cache/bc-drain/runs/<run-id>/` (outside every worktree and outside `/tmp`, per safe-runs). Recovery root: `${XDG_STATE_HOME:-$HOME/.local/state}/bc-drain/recovery/proj-c2/`. Worktree root: `$HOME/.cache/bc-drain-worktrees/proj-c2` (set `BC_DRAIN_WT_ROOT`).
- No qmd collection step unless one covers this repo (not checked in dry run).
- Baseline: would run full project validation once on the base SHA and cache it (not run in dry run).
- Local claim check (read-only): `git worktree list`, `git branch -a`, `git log --all -- work/2-active` for `001-sync-cancel`; any hit stops the run.

## Launch and commit sequence

1. **Claim commit (driver, on `master`, local only).** `git mv work/1-planned/001-sync-cancel.md work/2-active/`; add `Held by: pi <session> since 2026-12-07 <HH:MM> <UTC>` under the header lines; run `python3 .bc-agent/scripts/work_index.py`. Commit: "Start 001-sync-cancel" containing the move, the held line and the regenerated `work/README.md`. No push. No claim ref.
2. **Launch 1 — review of the state model (review-only step, zero builder runs).**
   - Role: `bc-drain-reviewer` (combined, tier 1), effort low, read-only, max 4 turns / 12 tool calls.
   - Brief: read the claim commit's `work/2-active/001-sync-cancel.md` `### State model` and Requirements; review for missing states, events, orderings and version pairings between the sync worker's and UI's writes. Include the `bc-safe-runs` packet line. Output to the run artifact root.
   - Worktree: none. Reviewer reads the claim commit read-only. No builder worktree is created for this step.

### Case A — first review returns APPROVED

3. **Landing commit 1 (driver, `master`).** Tick `[x]` on "Review the state model"; under that step add `Review: approved by bc-drain-reviewer 2026-12-07` and `Gate: pass no code gate needed at <short SHA> 2026-12-07`; run work index script. Commit "Review 001 state model" with only those changes. No code changed.
4. **Worktree.** Create `bc-drain-work/item-001-sync-cancel` at `$HOME/.cache/bc-drain-worktrees/proj-c2/item-001-sync-cancel` from the new `master` tip.
5. **Launch 2 — build step "Implement the cancel and stopped transitions".**
   - Role: `bc-drain-worker` (builder), effort low, worktree above, no commit allowed.
   - Skills passed: `bc-minimal-solution-ladder`, `bc-safe-runs`, `bc-tdd`.
   - Brief: implement `syncing --cancel--> cancelling` and `cancelling --stopped--> idle` in `syncq/__init__.py`, with one unit test each; tick the step in the item; run work index script in the worktree; return `READY_FOR_REVIEW` with the Test levels block (L1/L2/L3 non-empty); validation outside the worktree. Out of scope: UI changes.
6. **Deterministic pre-review gate (driver).** Matrix rows, scope, targeted tests, Test levels block, no staged files. Materialize packet once outside worktrees (`packet.json`, `diff.patch`, `changed-files.txt`, `acceptance-matrix.json`, `validation.json`).
7. **Launch 3 — review (tier 1, combined).** `bc-drain-reviewer`, effort low, read-only, on the packet paths only. If changes requested with Critical/Important findings: fresh compact rework worker in the same worktree (effort low), bounded by `bc-code-review` loop rules; re-review only the axis raising findings.
8. **Landing commit 2 (driver, `master`).** Commit the step's reviewed diff (syncq code, unit tests, item tick, regenerated work index) plus `Review: approved by bc-drain-reviewer 2026-12-07` and `Gate: pass <command> at <SHA> 2026-12-07` lines. Run final relevant/full validation once (the only full run after baseline). No push.
9. **Finish commit (driver, `master`).** Fill `## Outcome` (step commits, validation); append the line printed by `python3 .bc-agent/scripts/work_spent.py 001-sync-cancel` (if the script exists; otherwise omit); remove `Held by:`; `git mv work/2-active/001-sync-cancel.md work/3-done/2026-12/` (create the folder); regenerate work index; commit. Then remove the worktree and local `bc-drain-work/item-001-sync-cancel` branch; the claim is local-only so nothing remote to release.
10. **Ideas file (driver, separate context-only commit).** Append one line to `work/0-ideas.md` for any structural observation and for each follow-up the worker lists, only if the landed work produced one.
11. **Report.** Landed commits on `master`; local-only, nothing pushed; queue drained; run log at the run artifact root `report.md`; main checkout clean.

### Case B — changes requested

Finding: "The State model misses a `start` arriving while `cancelling`, and pairs no versions between the sync worker's and the UI's writes."

3. **Review record (driver, `master`).** Under "Review the state model" add `Review: changes requested by bc-drain-reviewer 2026-12-07`. Tick nothing.
4. **No rework round.** Review-only steps never start a rework round and the driver never edits the State model or requirements. Not a replan: the finding is a stored-state sequence with two writers, but it does not name Level 3 candidate, so the park path applies (if the reviewer had named it, record `Replanning:` per `bc-code-review` instead).
5. **Park commit (driver, `master`).** Move the item back to `work/1-planned/` (`git mv`); remove `Ready for agent: yes`; remove `Held by:`; add
   `Waiting on owner: Should a `start` arriving while `cancelling` be rejected, queued until `stopped`, or accepted as a restart; and which version pairs the sync worker's and UI's writes should use? Options: reject (UI shows "busy"), queue (one extra sync after stop), restart (cancel is discarded). Evidence: reviewer finding above, State model table in the item.`
   Run work index script. Commit "Park 001-sync-cancel: state model needs owner decision". No worktree was created, so none to release; release the local claim by the park commit itself.
6. **Report.** Item parked, question quoted in full in the report and in the item; no step landed; run stops with queue drained (no other eligible item). Nothing pushed.

## Launch and commit summary

- Launches: 1 reviewer (review-only step) in both cases; in Case A additionally 1 builder and 1 reviewer, plus a rework worker only if the review asks for it.
- Commits: claim commit; then either (A) review landing, build landing, finish commit (+ optional ideas commit), or (B) review record and park commit.
- Item edits: claim = move to active + Held by + index; A = tick + Review/Gate lines, step tick, Outcome/Spent, move to done; B = Review line, remove Ready line, Waiting on owner line, move to planned, remove Held by.
