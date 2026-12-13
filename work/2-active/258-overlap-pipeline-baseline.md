# Overlap the drain's baseline with building and review

Why: `bc-pipeline-to-done` runs the full baseline on the starting base before the first launch (preflight step 11), so every builder, auditor and reviewer waits for a full suite that only landing needs. In the application drains that wait was a whole gate length added to every run.
Done when: The drain starts the baseline in an isolated clean checkout of the recorded starting SHA and launches work at once; no step lands until the baseline result is recorded and every pending baseline delta and approval that depended on it is reconciled; a previous baseline is reused only when the relevant tree and validation environment are verifiably unchanged (otherwise a fresh run); the final combined full gate is unchanged; failure, resume and contention rules are written; pressure tests hold; docs and status are current.
Stage: now
Blocked by: nothing
Kind: improvement
Source: Owner-approved request relayed by the application drain session, 2026-12-13
Who else runs this: A Go network service with a 20-minute integration suite and fixed ports runs the baseline on the offload host and serializes port-bound targeted runs against it. A docs-only repository whose "full gate" is a 10-second lint still follows the same order; the overlap simply costs nothing.
Dependencies: none new
Held by: pi 01a26cd0 since 2026-12-13 00:34 UTC
Rounds: 2 blocking reviews, 0 replans
Replanning: Baseline arrival order and provisional approval evidence need a decision — decides: owner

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
3. **Landing gate.** No per-step landing until the baseline result is recorded. Then the driver reconciles: each provisional "pre-existing" failure absent from the baseline is a regression and goes back to rework; an approval whose verdict relied on a provisional baseline claim that the result contradicts loses its standing and needs focused re-review. Approvals not relying on baseline claims stand.
4. **Reuse, fail closed.** A previous baseline (completed with a recorded result and intact raw-log hash) may be reused only when the starting tree SHA (or the project-declared relevant subtree) and the environment fingerprint (toolchain versions, lockfile hashes, validation config, command) all match exactly. Missing, unreadable or differing evidence means a fresh run. Record the reuse proof.
5. **Failure.** A baseline that cannot produce a result (crash, infra error, timeout, killed) is retried once; if it still fails, landing stays blocked, building/review may reach review-ready, and the run stops as `SYSTEMIC_FAILURE` with work preserved. A baseline with failing tests is a result, not a failure. A baseline is never a pass for the final gate.
6. **Resume.** The manifest records baseline state (started, checkout path, log path, completion marker, result). On resume: adopt a completed result whose log hash matches; wait for a still-running baseline; rerun one that died without a result. Never land on a partial result.
7. **Safety and contention.** The baseline checkout holds no edits and is removed (no `--force`) once the result is recorded. Its resource use counts against the run's parallel/memory budget; with fixed-port or otherwise exclusive tooling, run it offloaded or serialize conflicting targeted checks.
8. **Final gate unchanged.** One combined full gate on the integrated tree before any push.

## Steps

- [ ] **Write the overlapped-baseline rule.** Change `concepts/bc-pipeline-to-done/body/SKILL.md` (preflight step 11, landing, report), `resume.md`, `execute-issue.md`, `review-contract.md`, `agents/` prompts as needed, `CONCEPT.md` (decision + provenance), `RELATIONSHIPS.md`/`relationships.json` if an edge changes, `index.md`, `.bc-agent/log.md`, `CHANGELOG.md` `[Unreleased]`.
- [ ] **Pressure-test it.** Dry-run scenarios (plan.md, no launches) per `docs/guides/pressure-test-harness.md`, with and without the change: land-before-baseline pressure; reuse after a lockfile/toolchain change; resume with a dead baseline; provisional "pre-existing" failure contradicted by the baseline; one away fixture (fixed-port service or no-wait docs repo). Record results under `concepts/bc-pipeline-to-done/tests/` and update status frontmatter.
- [ ] **Review, integrate, release.** Independent review of the combined diff; land on master after the session holding master confirms its release commit; full gate; release per `docs/guides/releasing.md`.

## Replan notes

### 2026-12-13

First review: missing reviewer reliance data could preserve a contradicted approval. The candidate now assumes reliance on all provisional failures when evidence is missing. Re-review confirmed the fix but found a second ordering: the result may arrive before the builder hands off. A confirmed existing failure must not trigger rework or tier escalation; a contradiction must not pass. Owner choice: pending. Expect to cover result arrival before handoff, during review and before landing. Implementation and paired tests are preserved on `item/258-overlap-pipeline-baseline`; integration and release remain blocked.

## Outcome
