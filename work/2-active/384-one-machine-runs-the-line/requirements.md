# Requirements: one writer and safe intervals

## Problem Statement

A replica can pass its own local Git checks. A local file can vanish. A perfectly valid owner edit can dirty or advance the exact checkout another workflow is checking.

## Solution

Commit the coordination choice, keep routing private, and let the owning drain say when the checkout must stay unchanged. Preserve one local line writer, not a distributed lock. Protect the tip that needs protection, not the entire run.

## User Stories

1. As a maintainer, I want public standalone use without a dashboard or personal configuration.
2. As an owner, I want all copies to identify the same authoritative machine and never silently switch.
3. As a driver, I need a stable landing, gate and publication tip, even after a crash.
4. As an owner, I want to reorder and save between landings without changing the run's scope.
5. As a returning driver, I want verified recovery without losing progress or approving unrelated bytes.

## Implementation Decisions

Checked: paths below are under `concepts/`. `bc-setup-project/body/SKILL.md:94,101` says “Propose the init plan before writing” and “additive and idempotent”. Change canonical scaffold, setup and supported migrations with an explicit reviewed choice, not an overwrite on ordinary refresh. Write exactly one `Sequence coordination: managed-v1` or `Sequence coordination: standalone-v1` in tracked root `AGENTS.md` only with authorization. For projects using the owner's shared dashboard, record managed mode through approved setup and verify the trusted target branch's committed record on every copy before enabling managed runs or repairing the first legacy break. Never infer enrollment from a binding, status or working edit. Prove enrollment only on disposable projects here; `bc-agent-dashboard:283-retire-the-sequence-page` owns authorized live enrollment. A local-only marker could disappear with the very files it protects.

Checked: `bc-continue-work-sequence/body/checkpoint.py:320–329` checks “not the authoritative checkout”, “linked or missing checkout”, “redirected Git checkout”, “wrong target branch” and “incomplete history”; :406 repeats “checkout changed”. Keep these and full history comparison. The installed policy reader must also independently verify project identity, real main path, branch, trusted index and routing at entry, run start, continuation and every checkpoint, including direct helper use and final recheck. Do not trust caller-supplied main/branch, Git redirects, request flags, a display name or a URL alone.

Managed only: private machine-local XDG configuration supplies the shared settings path and agreed omitted-key default. Validate the settings object and `sequenceMachine` as a canonical machine name; use the default **only** for that omitted key in an otherwise valid setup. Match actual hostname via `machineNames` (exact, then case-insensitive full/first label; unchanged valid hostname if unmapped); refuse ambiguous/conflicting mappings. Share synthetic input → result vectors with the owner's dashboard for validation, defaults, hostname and project/checkout identity. Keep actual paths, machines, bindings, topology and diagnostics containing them outside public files and fixtures. Transfer requires quiescing the old writer, reconciling copies, claims and progress, and verifying the new mapping everywhere. No automatic failover or assumption that a commit synced.

### State model

Apply policy first, then local status for every managed checkout, even without a line. Strongest refusal wins. Reading is allowed with provenance, revision and age where known, never an execution guarantee.

| Committed policy and evidence | Entry, placement, execution or checkpoint | Concurrent edit, replica, missing or older copy |
| --- | --- | --- |
| Verified unmarked, no contrary evidence | Ordinary rank unchanged; no line writes or execution. “Run project setup to record Sequence coordination.” | Uncommitted marker grants nothing. Recheck after approved migration |
| Explicit standalone | Existing independent authoritative main/branch and v1 checks; local author saves only under those checks and local authority. No managed dashboard coordination, binding or status required | Not authority for a shared dashboard or second writer. Divergence → reconcile |
| Managed, all evidence agrees | Only verified authoritative checkout may place, commit, run or checkpoint. Apply status below | Replica read-only for line; name authoritative machine and route if known. Independent local rank remains subject to its own policy and local interlock |
| Managed, missing binding/settings | “Restore the shared settings binding on this machine.” No affected line operation; rank still requires local status | Never fall back to standalone, unmarked or omitted-key default |
| Unknown/conflicting/unreadable marker, contrary prior enrollment, ambiguous/stale transfer, mismatched versions or identity | Pause affected writes and runs; identify evidence to reconcile or upgrade | Old clients cannot be trusted to enforce this. Keep affected capability disabled until every writer agrees |

**Checkout status.** At `<git-common-dir>/bc-drain/write-status.json`, outside the tracked tree. Document a single concrete path and OS lock primitive for the shared short-lived checkout lock, status fields, phase meanings, liveness evidence and ordering in the work-data contract. Prove mutual exclusion between one Python process and one Bun process using that lock. Serialize setup, driver transitions and cooperating writes. Under that lock recheck committed enrollment, routing where applicable, status, ownership and current Git baseline before mutation; hold through writer verification and any expected-tip update. Take the v1 sibling lock inside it for one line operation only. No OS or Sequence lock held across agent work, gates or the drain. Only the owning driver or verified recovery may publish `safe`; a checkpoint never changes status or HEAD. Permit verified progress writes in `idle` or `safe` only on the proved clean-tip path; otherwise defer. Persist status atomically and durably with readback. A crash releases the OS lock, not the protection. No queued retry.

| Managed state | Driver or setup acts first | Dashboard or checkpoint first, simultaneous attempt or restart |
| --- | --- | --- |
| Never initialized, missing, invalid or unreadable | Verify no outstanding run under lock before setup/migration initializes `idle` in each checkout. Otherwise recover original run | Refuse both rank and line before touching files, even if deleted mid-gate. Name setup if no run, recovery otherwise |
| `idle` (no run, expected tip or expiry) | Verify current HEAD and absence of an outstanding run; atomically enter `safe` with run ID, manifest reference, branch, expected tip, update time and next expected check-in before work. Protect before first mutation | Outside or verified dashboard commits leave idle unchanged; next write uses fresh baseline. Interrupted write → reconcile files, index and Git, retry only explicitly |
| `safe`, verified live run at expected tip | Under lock reconcile intervening commits and recheck baseline before entering protected work. If the run ends with no landing awaiting a gate, the owning driver accounts for claims, verifies the baseline and returns to `idle` under lock | Permitted rank and explicit line saves proceed. Verified dashboard commit advances **only** expected tip, never phase or driver time. Unverified or dirty result → reconcile before further affected work |
| Protected mutation, landing or check | Record exact result and expected tip under lock. Reopen immediately after required proof if continuing and no check pending on this tip | Refuse whole rank write and line Save; retain draft and report phase, age and reason. No interfering checkpoint |
| Final gate, closeout or publication | Stay protected through allowed records, publication or local-only closeout and claim release. Only owning driver or verified recovery returns to idle | Failed final gate or intentional stop before release → remain protected, identify run to resume. No restart clearance |
| Stale/interrupted run, unexpected HEAD, failed verification or crash between commit and status update | Uncertain: recover original run exclusively against manifest, actual tip, worktrees, claims, landings and gate evidence. No outstanding run proved → authorized setup may restore idle | Pause both writes. Neither age, session presence, a missing manifest, outside commit nor restart clears it |

Agent choices, 2026-12-27: start `safe` on the verified baseline; protect **every** driver target mutation, including claim moves, replan/promotion, review-only ticks, deferrals and replay. Advance expected tip under lock with manifest evidence, never call these landed steps. `bc-ready-to-done/body/source-work-items.md:37,68,85,98` includes “committed `git mv`”, “commit the approved plan revision locally”, “commits on the target branch” and “deferring commit”. `bc-ready-to-done/body/SKILL.md:169` sends completion notification “to the driver”: use the actual recorded wait/check-in window, not a short fixed file age. A missed check-in without renewed driver evidence, contradictory ownership or unverifiable liveness is uncertain. A long verified wait between landings stays safe. Never expire protection. Even a well-formed abandoned busy record needs affirmative proof of no outstanding run, claims, related worktrees or unpublished landings before setup clears it.

`bc-ready-to-done/body/SKILL.md:213–221` requires “exact landed copy checks” and “`HEAD` at the last landed commit recorded in the manifest”. Protect landing through commit recording and that proof. A later batch gate is not pending on this tip. Keep protection continuous for an immediate gate; after recorded early pass reopen if work continues and nothing else needs the tip. Before the next landing verify every intervening rank/line commit from the prior recorded tip, record the new baseline, revalidate the reviewed change and renew affected approvals/checks. Keep original request, claims and landing evidence. An early end before that landing requires reconciliation before gating. Never gate an unrecorded tip. A local-only save or failed rank commit leaving dirty files must warn that the drain cannot finish until reconciled, not silently commit or stash them.

`bc-setup-project/body/work-data.md:110` says “Never auto-break it.” For leftover `work/sequence.md.lock` even while idle, identify the writer, verify inactivity against run/process and file evidence and reconcile bytes/staging; only the owner or explicitly authorized maintainer may remove the confirmed abandoned lock manually. If uncertain, wait.

## Testing Decisions

The builder runs live proofs headlessly on the run’s normal models, not the pressure-test model. If unable, hand the diff back to the driver to run those proofs before review.

Unproven: actual installed readers agree, the shared lock excludes both writers on Linux and macOS, and progress-only differences permit exact-tip validation. On disposable installations before implementation:

- Probe short/full hostnames, missing, invalid and omitted settings, conflicting copies, wrong roots, old readers and direct helper calls. Capture pass vectors; disagreements require correction/upgrade and retest, otherwise disable affected writes and runs.
- Map real manifest transitions and long waits. Race two real processes using the proposed OS primitive and synthetic dashboard peers through rank/line writes, landing, gate and publication. Interrupt each side. Adopt only proved lock and liveness semantics; fix and repeat or keep coordination disabled. Repeat on implemented paths, including both writer orders, restart, removed/aged status, outside commits in each phase, interrupted idle saves and post-release crash. Exercise immediate and later gates, an early gate followed by work, both saves between landings and premature end. Inspect actual files, index, history, status and manifest.
- Run a real disposable named delivery with existing progress and checkpoints just before delivery, inside it and through closeout, racing an attempted Save. Inspect history, `work_index.py --check` and actual gate/closeout evidence. If clean-tip validation conflicts, prove a clean isolated copy of the exact approved commit for checks only. Independently verify **only** expected progress differs on the authoritative checkout; reject changed prose/source, unrelated dirt or omitted unreviewed content. Checkpoint only there at safe boundaries. If unprovable, block affected delivery. No waived cleanliness, automatic commits or adoption of changed HEAD.

Pair blind/new pressure cases: authorized migration versus refresh; replica missing binding; standalone away project; lost status during gate; interrupted safe commit; failed gate recovery. Grade artifacts and calls per changed branch, dry-run orchestrators separately from real trials. Use `docs/guides/pressure-test-harness.md`, only declared dependencies and no kernel. Update affected relationship edges and generated views, concept evidence, work-data and migration guidance, glossary/decision record, index, log, status and harness guidance with the code. Run targeted checks, `python3 scripts/lint.py` and verify authorized installs in fresh sessions. Record limitations privately by host and publish only synthetic results.

## Out of Scope

Dashboard controls, the dashboard writer itself, distribution of private settings, automatic project edits, new publication authority or release. Local coordination cannot fence a raw editor or an offline clone.
