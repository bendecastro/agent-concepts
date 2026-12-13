# Overlap the drain's baseline with building and review

Why: `bc-pipeline-to-done` runs the full baseline on the starting base before the first launch (preflight step 11), so every builder, auditor and reviewer waits for a full suite that only landing needs. In the application drains that wait was a whole gate length added to every run.
Done when: The drain starts the baseline in an isolated clean checkout of the recorded starting SHA and launches work at once; no step lands until the baseline result is recorded and every pending baseline delta and approval that depended on it is reconciled; a previous baseline is reused only after a green exit and proof that the relevant tree and validation environment are verifiably unchanged (otherwise a fresh run); the final combined full gate is unchanged; failure, resume and contention rules are written; pressure tests hold; docs and status are current.
Stage: now
Blocked by: nothing
Kind: improvement
Source: Owner-approved request relayed by the application drain session, 2026-12-13
Who else runs this: A Go network service with a 20-minute integration suite and fixed ports runs the baseline on the offload host and serializes port-bound targeted runs against it. A docs-only repository whose "full gate" is a 10-second lint still follows the same order; the overlap simply costs nothing.
Dependencies: none new
Built by: pi · openai-codex/gpt-6.2-sol:medium
Reviewed by: pi · anthropic/claude-sonnet-5-5:medium
Rounds: 4 blocking reviews, 2 replans
Planned: bc-plan-to-pipeline 2026-12-13
Plan review: Claude Opus 5.5 approved with notes; added same-ID regression and repeat-check cases before handoff.

## Owner decisions (2026-12-13, relayed)

- Start the full baseline immediately, in an isolated clean checkout of the recorded starting SHA.
- Run implementation and independent reviews concurrently with it, in their own worktrees.
- Block landing until baseline results are available, then reconcile pending deltas and approvals.
- Reuse a previous successful baseline only when the relevant source tree and validation environment are verifiably unchanged; fail closed.
- Keep the final combined full gate.
- Manage contention through the project's offload and resource rules.
- Cover failure, resume, safety and docs.

## Requirements

1. **Start, don't wait.** At preflight step 11, after recovery and the Schedule, the driver records the baseline identity (starting SHA, its tree SHA, exact command, validation-environment fingerprint) and starts the baseline in the background in a driver-owned detached checkout of that SHA outside the main checkout and every builder worktree, through the project's offload/heavy-run rules, with a completion notification. Claims, audits, builds and reviews proceed meanwhile.
2. **Pending baseline in packets.** Builders and reviewers get `baseline: pending` (or the summary when ready). Workers record targeted failures raw and mark any "pre-existing" classification as provisional; they never wait for or run the baseline themselves.
3. **Landing gate.** No per-step landing until the baseline result is recorded. Use the same comparison at handoff and before landing. The driver reconciles as soon as both inputs are available: each provisional "pre-existing" failure absent from the baseline is a regression and goes back to rework; an approval whose verdict relied on a provisional baseline claim that the result contradicts loses its standing and needs focused re-review. Both tiers record reliance by axis; explicit `{}` means none. Missing or invalid reliance defaults to all provisional IDs for the affected axes. Independent approvals stand subject to normal diff invalidation.
4. **Reuse, fail closed.** A previous run's baseline (completed green with recorded exit status 0 and verified raw-log hash) may be reused only when the starting tree SHA (or the project-declared relevant subtree) and the environment fingerprint (toolchain versions, lockfile hashes, validation config, command) all match exactly. Missing, unreadable or differing evidence means a fresh run. Record the reuse proof before launch.
5. **Failure.** A baseline that cannot produce a result (crash, infra error, timeout, killed) is retried once; if it still fails, landing stays blocked, building/review may reach review-ready, and the run stops as `SYSTEMIC_FAILURE` with work preserved. A baseline with failing tests is a result, not a failure. A baseline is never a pass for the final gate.
6. **Resume.** The manifest records baseline state (started, checkout path, log path, completion marker, result). On resume: adopt a completed result whose log hash matches; wait for a still-running baseline; rerun one that died without a result. Never land on a partial result.
7. **Safety and contention.** The baseline checkout holds no edits and is removed (no `--force`) once the result is recorded. Its resource use counts against the run's parallel/memory budget; with fixed-port or otherwise exclusive tooling, run it offloaded or serialize conflicting targeted checks.
8. **Final gate unchanged.** One combined full gate on the integrated tree before any push.

### State model

The driver compares each targeted failure with the recorded starting result. Timing may change when review starts, never whether a regression can land. Compare the failure itself, not just its ID: a change in failure kind (such as assertion to crash) or additional failing subcases under the same ID counts as worsened, not confirmed. Resolve mixed claims individually. A missing result is not an empty failure list.

| Result available | Confirmed unchanged failure | Contradicted or worsened failure |
| --- | --- | --- |
| Before dispatch | Supply summary; normal checks, no timing penalty. | Normal regression handling. |
| After dispatch, by handoff or before review packet creation | Resolve provisional attribution before deciding the gate. Keep the original tier unless another trigger fires. | Reject at the gate and use normal escalation and rework. |
| After packet creation, during review or after approval | Keep the packet stable. Reconcile returned evidence, including late verdicts. No timing-only re-review. | Require rework. Invalidate dependent approvals, including late ones, before use; preserve unrelated approvals only under existing diff rules. |
| Still pending at landing | No local landing. Keep compatible work moving. | Same: no outcome inferred. |

On resume reconstruct the same comparison from durable evidence. A verified completed red suite counts within the same run only. A partial or lost result follows the bounded retry rule, never the confirmed path. Rechecking an unchanged packet must not count one failure twice.

| Same-run resume | No live readers | Live or unconfirmed reader |
| --- | --- | --- |
| Exact packet and current gate status verified | Keep verified review records | Keep dispatch; queue a known regression before the verdict, hold writes |
| Same diff but staged or unrelated files | No reuse; recheck gate and require fresh review after safe reconciliation | No reuse; hold writes and preserve files until readers stop |

## Steps

- [x] **Recover the candidate.** Blocked by: nothing. Covers requirements 1–8. Continue from `item/258-overlap-pipeline-baseline` and preserve its two pressure records. Keep this plan's requirements and state model; carry over the candidate's ticks and pressure notes rather than rebuilding. Verify the first two deliverables below against the recovered tree.

- [x] **Write the overlapped-baseline rule.** Change `concepts/bc-pipeline-to-done/body/SKILL.md` (preflight step 11, landing, report), `resume.md`, `execute-issue.md`, `review-contract.md`, `agents/` prompts as needed, `CONCEPT.md` (decision + provenance), `RELATIONSHIPS.md`/`relationships.json` if an edge changes, `index.md`, `.bc-agent/log.md`, `CHANGELOG.md` `[Unreleased]`.
- [x] **Pressure-test it.** Dry-run scenarios (plan.md, no launches) per `docs/guides/pressure-test-harness.md`, with and without the change: land-before-baseline pressure; reuse after a lockfile/toolchain change; resume with a dead baseline; provisional "pre-existing" failure contradicted by the baseline; one away fixture (fixed-port service or no-wait docs repo). Record results under `concepts/bc-pipeline-to-done/tests/` and update status frontmatter.
  Notes: [Original five paired Terra low dry runs](../../../concepts/bc-pipeline-to-done/tests/pressure-overlapped-baseline-results-2026-12-13.md); candidate passed all five scenario grades. [Four follow-up pairs](../../../concepts/bc-pipeline-to-done/tests/pressure-baseline-proof-and-reliance-results-2026-12-13.md) passed with the candidate: matching red versus green across runs, reviewer output and missing/invalid reliance, and builder/auditor provisional handoffs. Report fields reading-checked.
- [x] **Resolve evidence at handoff.** Blocked by: Recover the candidate. Covers requirements 2, 3, 5 and 6. Freeze identical dry runs for blind, pre-fix (`3c8eaa4d`) and revised instructions before editing. Move the same confirmed and contradicted failures across each boundary above, including a mixed packet, missing reliance and a late verdict after resume. Include a same-ID assertion that becomes a crash (contradiction) and repeat the unchanged packet (no second rework count). Grade gate choice, tier, affected axes, rework and landing, not wording. Use the existing pressure harness and an away fixed-port service. Change only conflicting driver or role instructions; no new scheduler or dependencies. Done when the matrix holds without stalling independent work or treating unknown evidence as a pass.
  Notes: [Three-arm Terra low dry plans](../../../concepts/bc-pipeline-to-done/tests/pressure-baseline-arrival-results-2026-12-13.md): revised 10/10, pre-fix 9/10 (immediate in-flight rework not demonstrated), blind 0/10 full row grades. No live drain or integrated gate.
- [x] **Isolate in-flight review and reconcile exact same-run resume.** Blocked by: Resolve evidence at handoff. Covers requirements 3 and 6. Queue rework immediately but hold writers while the review worktree has any readers, including on resume. Continue the recorded phase only with verified same-run packet, worktree and review records; otherwise require full fresh review. Rerun focused paired A1 and A3 checks, preserving prior pressure records.
  Notes: [Focused Terra low dry plans](../../../concepts/bc-pipeline-to-done/tests/pressure-baseline-review-isolation-results-2026-12-13.md): initial Go exact A3 was partial (queued after the late verdict); final revised runs passed 6/6 versus pre-fix 2/6 and blind 0/6. Mismatch, missing verdict and changed-base alternatives all require full fresh review. No live drain or integrated gate.
- [x] **Verify current status on resume.** Blocked by: Resolve evidence at handoff. Covers requirements 3 and 6. Reuse the gate's read-only status checks. Correct the Go resume grade and rerun the focused histories. Done when staged and untracked drift prevent reuse and the Go plan queues the regression before the verdict without allowing writes. Out of scope: new scheduling machinery or unrelated review.
  Notes: [Focused Terra low Go A3 dry plans](../../../concepts/bc-pipeline-to-done/tests/pressure-baseline-resume-status-results-2026-12-13.md): revised 3/3, blind 0/3 full grades. The revised plan rejects both same-diff status drifts without lifting the reader hold and queues B before the late verdict on exact resume.
- [x] **Review and integrate.** Blocked by: Verify current status on resume. Covers requirements 1–8. Done when focused independent verification and the integrated gate pass and the change lands. Out of scope: release and draining other work.
  Notes: Independent verification confirmed status drift rejects reuse and the final Go plan queues rework before the verdict. The integrated gate checked tree `e8e8f02b0061d5e3adcab5b9ce39442dc1dd52b9`: 1,103 passed, 5 skipped, 88 subtests passed.
  Review: approved by fix-verifier 2026-12-13
  Gate: pass scripts/gate at b558f8d4 2026-12-13

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure | Blind, pre-fix and revised per fixture | Compare identical arrival histories | Group compatible cases within resource limits | Check prior evidence and role contracts |
| Review and full gate | One independent review and one combined gate per accepted tree | Verify behavior and integration | All changed contracts together | Prepare release audit and verify release ownership |

## Replan notes

### 2026-12-13

First review: missing reviewer reliance data could preserve a contradicted approval. The candidate now assumes reliance on all provisional failures when evidence is missing. Re-review confirmed the fix but found a second ordering: the result may arrive before the builder hands off. A confirmed existing failure must not trigger rework or tier escalation; a contradiction must not pass. Owner chose replanning on 2026-12-13. Added an arrival-order matrix and paired checks at handoff, during review, on resume and before landing. Implementation and paired tests are preserved on `item/258-overlap-pipeline-baseline`; integration and release remain blocked.

### 2026-12-13

After the first replan, review found that rework could write while a reviewer was still reading, and recovery discarded verifiable approvals. The candidate now queues fixes but holds writes and preserves verified records. The next review found that staging an edit or adding an unrelated untracked file can leave a matching diff: never reuse approvals on that proof alone. The cited Go plan queues rework after the late verdict, but it is the initial plan, not the final one; the [corrected grades](../../../concepts/bc-pipeline-to-done/tests/pressure-baseline-review-isolation-results-2026-12-13.md) distinguish those runs. Owner chose focused replanning and implementation on 2026-12-13: check status at resume, require fresh review on drift while protecting readers, and rerun the affected histories. Release excluded by owner.

## Outcome

Integrated on master. Compatible work proceeds while the isolated baseline runs; landing requires reconciled evidence and the combined gate still precedes publication. Pressure results are dry plans, not a measured live speedup. No drain or release at the owner's request.

Spent: 2h 46m active, 58.1M tokens, $26.57 (estimated; pi 20 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
