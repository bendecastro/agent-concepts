# Keep responsibility for ready work through one bounded replan

Why: A driver can run out of eligible work while items from the requested queue sit back in planning. A change to the route that an agent can resolve should not require another owner instruction to continue the same task.
Done when: A public work-item drain can replan each eligible return once, independently verify readiness, resume approved work and account for every in-scope item across restarts without overriding decisions, stop rules, claims or publication policy.
Stage: next
Blocked by: nothing
Kind: improvement
Source: Owner request for the public drain contract, 2026-12-13.
Planned: bc-plan-to-pipeline 2026-12-13
Plan review: approved for handoff by Claude Sonnet 5.5 after independent review and scoped verification, 2026-12-13
Built by: antigravity · inherit
Reviewed by: antigravity · inherit
Rounds: 5 blocking reviews, 0 replans
Dependencies: none new
Who else runs this: A local library with no remote resumes reviewed progress without remote writes. A service team with shared claims and a release gate continues independent work while a dependency plan is checked.

## Requirements

1. Track the original requested ready set, including blocked members. Bound the policy to that work-item scope, not unrelated drafts, new requests or issue queues. Preserve named limits, iteration and parallel caps. Re-evaluate newly eligible in-scope work at the existing authorized boundaries, without treating an unclosed blocker as done.
2. A concrete return for agent-resolvable planning with settled intent and authority gets one automatic planning attempt per item across the request. Start alongside compatible independent work. Only a return from this drain marked `Replanning: <reason> — decides: agent` under an existing rule qualifies (for example a pressure failure requiring a plan change). Never write that marker to bypass a failed gate or review. Ordinary rework, review-only blocks, review-loop stops, `decides: owner` and `Waiting on owner:` are excluded. Keep the existing review-loop stops, owner decisions, claim ownership, recovery and release boundaries intact.
3. Require an independent check of the revised plan before resuming the first unfinished step. Preserve landed commits, ticks, evidence and valid review scope. On failure, ambiguity, renewed return or exhaustion, preserve the reason and next action; other independent items continue. Account for all outstanding work in the final report.

4. A request spans the initiating instruction and all its continuations. Persist its identity, original set and attempts in the initial manifest and carry them forward. Before dispatch record the automatic attempt and request ID in the item’s `## Replan notes`; reconcile both records before retrying anything. A partial record is not a free retry. Keep lifetime `Rounds:` separate. A later fresh drain starts from its own ready set: it cannot retry a stranded draft or active hold. Only a fresh return of work independently restored to ready can qualify again.
5. Amend `bc-pipeline-to-done`’s opening replanning qualification, queue-empty stop and clean continuation conditions 4–5 together. Keep the run open for pending bounded planning even when no builder is eligible. A resolved return is not a park; a safely recorded bounded hold alone must not prevent unrelated continuation. Never treat an outstanding claim as released. A newly ready, independently approved return can qualify alongside newly unblocked items. Preserve other clean-closeout conditions, caps and preflights. Resume eligible work in the same run when possible, including when nothing has landed yet; at a hard limit record outstanding work rather than starting another run to evade it.
6. Hand off only the replanning procedure in `bc-plan-to-pipeline` to a separate planning child under absent-owner rules. The driver neither rewrites nor approves its own plan. The planner ends at handoff; the driver obtains a separate `bc-code-review` independent plan check on the actual revision (no skip), applies the planner’s readiness bar and resumes via normal claim checks. Keep active work in place and verify its original claim before resuming; promote eligible drafts through the normal order rules. Neither reassignment nor interruption clears owner stops.

### State model

| Event | Same request | Interruption or new run within request |
| --- | --- | --- |
| First eligible return | Record attempt before dispatch; keep other lanes moving | Recover attempt, claim and artifacts before deciding next action; no duplicate |
| Plan independently approved | Recheck eligibility, then resume unfinished work | Verify approval and identity; do not rebuild landed steps |
| Owner decision, hard stop, failed plan check or repeated return | Hold and explain, no further automatic replan | Preserve stop and budget, never infer authority |
| Blocker finishes | Reconsider affected original items only | Recover closure and scope first; no renewal of authorization |

## Steps

- [x] **Define and exercise the bounded path.** Covers 1–6. Trace current contracts, freeze paired pressure cases before edits, then update the public driver, work-item source, recovery rules and separate planner-to-independent-review handoff. Freeze a restart between the two pre-dispatch writes: only one attempt record exists and no child launched. Require reconciliation before any dispatch, without granting a second automatic attempt. Test first and repeated returns, missing authority, review-loop stop, rejected plan, surviving and lost jobs, blocked dependents, unrelated drafts, caps, local-only and shared claims. Include an away fixture. Done when dry-run actions demonstrate one attempt, independent readiness and bounded continuation with no scope or authority expansion. Out of scope: live drains, release, private configuration, unrelated review changes.

  Notes: Pressure runs on `openai-codex/gpt-6.1-terra` (low) passed 6/6 candidate vs 0/6 current and 0/6 blind (`concepts/bc-pipeline-to-done/tests/pressure-bounded-replanning-results-2026-12-13.md`).

  Review: approved by bc-drain-reviewer-spec 2026-12-13
  Review: changes requested by bc-drain-reviewer-standards 2026-12-13
  Review: approved by bc-drain-reviewer-spec 2026-12-13
  Review: changes requested by bc-drain-reviewer-standards 2026-12-13
  Review: approved by bc-drain-reviewer-standards 2026-12-13
  Review: changes requested by bc-drain-reviewer-spec 2026-12-13
  Review: approved by bc-drain-reviewer-standards 2026-12-13
  Review: approved by bc-drain-reviewer-spec 2026-12-13
  Gate: pass targeted checks (lint, work_index, portability, pytest) at 25c9f56c 2026-12-13
- [x] **Verify and integrate.** Blocked by: Define and exercise the bounded path. Done when independent review, the new driver-to-planner `hands_off` edge, regenerated relationship views, consumer and documentation checks and the combined full gate pass. Out of scope: publication of a package or implementation of any queued items.

  Notes: Verified all incoming and outgoing edges in `concepts/relationships.json`, regenerated `RELATIONSHIPS.md` views, updated `.bc-agent/log.md`, `index.md`, and `docs/guides/pipeline.md`, and passed lint, portability, work-index, and 19 targeted test files (`497 passed, 5 skipped, 16 subtests passed`).

  Review: approved by bc-drain-reviewer-spec 2026-12-13
  Review: approved by bc-drain-reviewer-standards 2026-12-13
  Gate: pass targeted checks (lint, portability, work_index, pytest) at b1e0adc2 2026-12-13
  Gate: pass scripts/gate at c4806f9f (tree b31fcb57) 2026-12-13

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Frozen dry plans | Blind, current and candidate per fixture | Compare progress and stops against the same cases | Group compatible cases per arm | Trace planner, reviewer, claim and recovery contracts |
| Integrated gate | Once per integrated tree | Verify the combined changes | All affected consumers | Check artifacts against the frozen criteria |

## Outcome

Implemented and integrated one-attempt bounded replanning for eligible work-item returns across `bc-pipeline-to-done` (`SKILL.md`, `source-work-items.md`, `resume.md`, `roles.md`, `review-contract.md`, `agents/bc-drain-planner.md`), `bc-plan-to-pipeline` (`SKILL.md`, `replanning.md`, `absent-owner.md`), owning docs (`docs/guides/harnesses.md`, `docs/guides/pipeline.md`), and `concepts/relationships.json` (new `bc-pipeline-to-done` -> `bc-plan-to-pipeline` `hands_off` edge with regenerated `RELATIONSHIPS.md` views, `docs/status.md`, `index.md`, and `.bc-agent/log.md`).

- Step 1 landed locally at `b1e0adc2` after Tier 2 `Spec` and `Standards` approvals; headless Pi dry runs (`openai-codex/gpt-6.1-terra`, low) passed 6/6 candidate vs 0/6 current and 0/6 blind (`concepts/bc-pipeline-to-done/tests/pressure-bounded-replanning-results-2026-12-13.md`).
- Step 2 landed locally at `f1fbc3ca` after Tier 2 `Spec` and `Standards` approvals (`497 passed, 5 skipped, 16 subtests passed`, `lint.py` 0 errors, `portability-check.py` PASS); pre-existing `run-pressure.py` line 726 drift recorded in `work/0-ideas.md` (`c4806f9f`).
- Combined `scripts/gate` on `c4806f9f` (tree `b31fcb57`) passed `lint.py`, `portability-check.py`, and `1102 passed, 5 skipped, 88 subtests passed`, with one unrelated Hypothesis 200ms deadline flake in `concepts/bc-setup-project/tests/test_work_index_ideas.py::test_ideas_review_due_stays_due_after_the_first_eligible_day` (303.47ms vs 200ms under host load 12.56, 48.79ms on Hypothesis retry) that passed in isolation (`1 passed, 15 deselected in 1.69s`) on the same tree per `.bc-agent/conventions/validation.md`.
- Package release and live drains remain out of scope.

Spent: not measured (no agent session for this item was found)
