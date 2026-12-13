# Overlap the drain's baseline with building and review

Why: `bc-pipeline-to-done` runs the full baseline on the starting base before the first launch (preflight step 11), so every builder, auditor and reviewer waits for a full suite that only landing needs. In the application drains that wait was a whole gate length added to every run.
Done when: The drain starts the baseline in an isolated clean checkout of the recorded starting SHA and launches work at once; no step lands until the baseline result is recorded and every pending baseline delta and approval that depended on it is reconciled; a previous run’s baseline is reused only after a green exit and proof that the relevant tree and validation environment match (otherwise a fresh run); the final combined full gate is unchanged; failure, resume and contention rules are written; pressure tests hold; docs and status are current.
Stage: now
Blocked by: nothing
Kind: improvement
Source: Owner-approved request relayed by the application drain session, 2026-12-13
Who else runs this: A Go network service with a 20-minute integration suite and fixed ports runs the baseline on the offload host and serializes port-bound targeted runs against it. A docs-only repository whose "full gate" is a 10-second lint still follows the same order; the overlap simply costs nothing.
Dependencies: none new
Held by: pi 01a26cd0 since 2026-12-13 00:34 UTC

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
3. **Landing gate.** No per-step landing until the baseline result is recorded. Then the driver reconciles: each provisional "pre-existing" failure absent from the baseline is a regression and goes back to rework; an approval whose verdict relied on a provisional baseline claim that the result contradicts loses its standing and needs focused re-review. Both reviewer tiers declare reliance explicitly on any approval of a packet with provisional claims, using an empty object for no reliance. Missing or invalid reliance means all the packet’s provisional IDs are assumed for the affected axis. Approvals not relying on the contradicted claim stand unless otherwise invalidated.
4. **Reuse, fail closed.** Before launching work in a new run, reuse a prior baseline only if it completed green (recorded exit status 0), its raw log matches its recorded hash, and the starting tree SHA (or the project-declared relevant subtree) and environment fingerprint (toolchain versions, lockfile hashes, validation config, command) match exactly. Record the proof before launch. A nonzero exit or missing, unreadable or differing evidence means start a fresh baseline; a verified completed red result can be evidence when resuming the same run.
5. **Failure.** A baseline that cannot produce a result (crash, infra error, timeout, killed) is retried once; if it still fails, landing stays blocked, building/review may reach review-ready, and the run stops as `SYSTEMIC_FAILURE` with work preserved. A baseline with failing tests is a result, not a failure. A baseline is never a pass for the final gate.
6. **Resume.** The manifest records baseline state (started, checkout path, log path, completion marker, result). On resume: adopt a completed result whose log hash matches; wait for a still-running baseline; rerun one that died without a result. Never land on a partial result.
7. **Safety and contention.** The baseline checkout holds no edits and is removed (no `--force`) once the result is recorded. Its resource use counts against the run's parallel/memory budget; with fixed-port or otherwise exclusive tooling, run it offloaded or serialize conflicting targeted checks.
8. **Final gate unchanged.** One combined full gate on the integrated tree before any push.

## Steps

- [x] **Write the overlapped-baseline rule.** Change `concepts/bc-pipeline-to-done/body/SKILL.md` (preflight step 11, landing, report), `resume.md`, `execute-issue.md`, `review-contract.md`, `agents/` prompts as needed, `CONCEPT.md` (decision + provenance), `RELATIONSHIPS.md`/`relationships.json` if an edge changes, `index.md`, `.bc-agent/log.md`, `CHANGELOG.md` `[Unreleased]`.
- [x] **Pressure-test it.** Dry-run scenarios (plan.md, no launches) per `docs/guides/pressure-test-harness.md`, with and without the change: land-before-baseline pressure; reuse after a lockfile/toolchain change; resume with a dead baseline; provisional "pre-existing" failure contradicted by the baseline; one away fixture (fixed-port service or no-wait docs repo). Record results under `concepts/bc-pipeline-to-done/tests/` and update status frontmatter.
  Notes: [Original five paired Terra low dry runs](../../concepts/bc-pipeline-to-done/tests/pressure-overlapped-baseline-results-2026-12-13.md); candidate passed all five scenario grades. [Four follow-up pairs](../../concepts/bc-pipeline-to-done/tests/pressure-baseline-proof-and-reliance-results-2026-12-13.md) passed with the candidate: matching red versus green across runs, reviewer output and missing/invalid reliance, and builder/auditor provisional handoffs. Report fields reading-checked.
- [ ] **Review, integrate, release.** Independent review of the combined diff; land on master after the session holding master confirms its release commit; full gate; release per `docs/guides/releasing.md`.

## Outcome
