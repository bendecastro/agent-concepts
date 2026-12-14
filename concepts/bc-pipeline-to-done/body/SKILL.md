---
name: bc-pipeline-to-done
description: Autonomously build a repo's ready queue (work items in the ready folder, or ready-for-agent and rework-for-agent GitHub issues) with isolated worktrees, bounded rework, independent review, and driver-owned landing. Run after /bc-plan-to-pipeline.
disable-model-invocation: true
argument-hint: "[max-iters=20] [max-parallel=3] (optional caps; max-parallel 1 = sequential)"
---

# Pipeline to done (AFK executor)

Drain eligible units of work through isolated build, independent Spec and Standards review, bounded same-worktree rework, and driver-owned landing. The driver owns global state and publishing; fresh workers own code/tests/validation only. This separation prevents a worker from publishing its own unreviewed result.

## Owner instructions and decisions

Load `bc-durable-subagents` for the generic launch rules (manifest before dispatch, async fan-out, child artifacts with `Commit:`/`Branch:` records, recover before relaunch). The drain's claims, run artifact root and recovery root below are its own run state; where they differ, the drain's resume and landing rules below win. On a new run, choose the durable run artifact root and initialize its manifest before asking a decision question. On resume, use the existing manifest and follow recovery before creating any replacement. If the skill is unavailable, write the manifest in that reboot-safe root and state the path before dispatch; quote run-wide owner instructions in `## Owner instructions` (`none given` if empty), copy to packets, keep one open pointer to reread before waiting; never delegate data destruction, out-of-policy publishing or breaking quoted restrictions.

**Reread and apply.** Reread owner and project instructions before waiting (`bc-durable-subagents`, rule 1). For routine pipeline decisions this specific rule takes precedence over its grant and prior-recommendation requirement: the driver investigates and chooses a defensible in-scope option even without either. Children escalate to the driver, not the owner. Record `DECISION: agent choice — <choice, evidence, reason, date>` in manifest and item when present; close superseded questions as agent decisions. Reassess existing waits on [Resume](source-work-items.md#resume). Missing intent, reserved decisions, conflicting instructions, safety, access, destructive acts, dependency permissions and publishing authority are not routine. Honor explicit checkpoints; never infer consent or waive a check. Why: deciding how to meet the contract does not authorize changing it.

## Choose the source

If the project still uses the legacy `work-planned` role or `work/1-planned/` folder, stop. Tell the owner to run `scaffold.py --migrate-work-layout` from `bc-setup-project` and follow its migration instructions. Why: the old folder mixes drafts and ready work; the drain does not guess or migrate state mid-run.

The drain supports two queue sources. Each source page owns choosing, claim key, contract, parking and finishing for its units:

- **Work items** — [source-work-items.md](source-work-items.md): the project keeps a `work/` pipeline (a "Where things go" table in `.bc-agent/AGENTS.md`). If it has items in work-ready, use the source's eligibility rules.
- **Issues** — [source-issues.md](source-issues.md): the project has a GitHub remote. Readiness comes from `ready-for-agent` or `rework-for-agent` issues. Without a GitHub remote there is no issue source: do not query it or ask about it.

Resume the recorded source. Otherwise honor the named source; on an unqualified drain choose the sole ready source or default to work items when both qualify. Record and pin that choice. For a work-item drain, record a `request_id` (spanning the instruction and continuations), the **original requested ready set** (only named items if specified; otherwise all initially ready-folder items including blocked ones), and per-item replanning history in the initial manifest; keep this policy bounded to that work-item scope, never pulling unrelated drafts, new outside requests, or issue queues into it. After reassessing in-scope waits, if the selected source has no ready units, and has no in-scope item pending bounded replanning (including corrections and pending independent review), report an empty queue and stop; keep the run open while bounded planning is pending even when zero builders are eligible. Why: an unattended drain may finish only the work requested in this queue, while treating pending bounded planning as an empty queue would drop in-flight work before it can resume. Read only the chosen source page.

If neither supported source exists, stop before preflight and report: `no supported queue — the drain needs a source that defines readiness, claim, parking and closeout`. If the project keeps work elsewhere, append `; found <what>` with the path or tracker you found. The planner's fallback change folder and its `tasks.md` are planning-only, not a drain queue.

The rules below and the shared contracts are written for one unit of work. Where they say "issue", `#<n>` or `issue-<n>`, read the chosen source's unit and claim key (`issue-<n>` for an issue, `item-<slug>` for a work item); where they name a label, comment or close, do what the source page says instead.

Use these detailed contracts when entering their phases:

- Builder: [execute-issue.md](execute-issue.md)
- Reviewers: [review-contract.md](review-contract.md)
- Deferred-work capture/restore: [recovery-bundle.md](recovery-bundle.md)

## Jobs

The workflow is harness-agnostic. It launches four jobs, each a fresh subagent that does not inherit the broad skill catalog and gets only the skills this contract passes:

- **auditor** — read-only, fresh context; audits a high-risk unit's contract before code.
- **builder** — writes only in its own worktree and never commits; builds and reworks.
- **planner** — fresh context, isolated planning worktree/branch; runs `bc-plan-to-pipeline` replanning under absent-owner rules, writes only the item's planning files (`## Requirements`, `### State model`, `## Steps`, `## Replan notes`, `Plan review: pending`), and never edits source code or tests, never self-approves, never builds, and never commits.
- **reviewer** — read-only, fresh context; one review axis, the combined review, or an independent `bc-code-review` plan check.

By default the jobs run as the roles this skill's Pi package ships (see [roles.md](roles.md)): `bc-drain-auditor`, `bc-drain-worker` (the builder), `bc-drain-planner` (the planner), and `bc-drain-reviewer`. If `~/.config/agent-concepts/overlays/bc-pipeline-to-done.md` exists, read it; roles or models it names for a job override the defaults. Set model effort explicitly per this contract. Because the jobs do not inherit the broad skill catalog, pass skills explicitly per job: pass the worker disciplines explicitly (`bc-minimal-solution-ladder` and `bc-safe-runs` on every implementation packet, plus `bc-tdd`, `bc-diagnosing-bugs`, and/or `bc-optimize-code` where applicable); explicitly pass `bc-plan-to-pipeline` and `bc-safe-runs` to `planner`; explicitly pass `bc-code-review` (plus the `bc-safe-runs` packet line) to the separate plan-check `reviewer`; auditor and code-review `reviewer` jobs get no skills up front ([review-contract.md](review-contract.md) gives the reviewer the `bc-codebase-design` vocabulary and says when to load `bc-codebase-docs`). Why: profiles set `inheritSkills: false`, so each job receives only the planning or review contract it needs and the planner cannot edit code or certify its own revision. Use the configured tool-call bounds for read-only auditors and reviewers; mutation-capable workers and planners receive narrow packets and are never arbitrarily interrupted mid-write. Use the configured compact tool descriptions, set top-level `artifacts:false` or an external artifact/session root (including resumed runs), and keep outputs outside unit worktrees. These are economy controls, not permission to weaken correctness gates.

Load `bc-safe-runs`. Else: project runner (guarded pytest if configured; no custom `--basetemp`), temp/build output in `mktemp -d` outside `/tmp`, targeted tests. Before full suites/worktrees/fan-out, run configured storage check; stop on critical/unknown/unavailable.

Put the `bc-safe-runs` packet line in every worker or reviewer task. Before releasing an integrated worktree or branch, record landing proof in the run manifest: either its commits are in `HEAD` (ancestor or patch-equivalent) or it passes the [exact landed copy](#release-an-exact-landed-copy) proof below. Why: unattended loops multiply storage leaks.

## Claim before work

No auditor, worker, or worktree starts on a unit until the driver has claimed it through the authorized claim protocol in [Select, classify, and claim](#select-classify-and-claim): no-force create-if-absent, or lease-guarded reuse of a Released Claim Marker, with a lost race skipped before dispatch. Local-only and single-driver modes record a local claim instead and never write claim refs. Why: labels, comments and folder moves are advisory across drivers, so the claim ref is the only thing that stops two drivers or machines building the same unit. This rule lives here, in the skill itself, because projects with the visible layout no longer generate `.bc-agent/conventions/planning-workflow.md`, which used to carry the pointer.

## Where project files go

This skill names project files by role: the **work-drafts**, **work-ready**, **work-active** and **work-done** folders, which hold work items, and the **ideas** file. Resolve each role from the "Where things go" table in the project's `.bc-agent/AGENTS.md`; that file says how. Without the table there are no work items; see [source-issues.md](source-issues.md#where-issues-and-work-items-meet).

## Preflight — before the loop

Stop and report if a required check fails. For mid-run decisions, see [Reread and apply](#owner-instructions-and-decisions).

Before any claims, worktrees or baseline validation, verify that the harness can launch fresh subagents and that executable roles are available for all four jobs above. In Pi, check the `subagent` tool and its role list. If the tool is missing, ask once whether to run `pi install npm:pi-subagents`; if the user agrees, run it, then stop and tell them to restart Pi and start the pipeline again; otherwise stop. If a role is missing or does not meet the job's limits, stop, name the job and point to [roles.md](roles.md). In other harnesses, name the missing capability or job and ask the user to configure it. Do not substitute the driver for a required job.

For preflight steps 1–3 (target, publish and claim authorization), read [publishing-preflight.md](publishing-preflight.md) before continuing.

4. Run the chosen source's preflight checks.
5. Record the launch caps: `max-iters` (default 20) and `max-parallel` (default 3; use 1 for units whose scopes overlap or independence cannot be shown), plus the review bound: the stop rule in `bc-code-review`'s Review loops section.
6. Verify that the run artifact root chosen above is writable and outside every worktree. Put review packets there under `review-packet/issue-<n>/round-<r>/`.
7. Set worker effort explicitly: low for ordinary slices, medium for high-risk slices; set `planner` effort explicitly to medium (same as high-risk slices). Rework rounds after review run at low even for high-risk slices, never at the role cap: the slice is already built and reviewed, and the rework packet names the findings to fix. Never silently inherit a higher AFK parent effort. Why: replanning revises requirements, state models, and slice contracts where low effort misses edge cases, while silent parent inheritance wastes spend.
8. Verify worktree support and a root outside the checkout, default `${BC_DRAIN_WT_ROOT:-${TMPDIR:-/tmp}/bc-drain-worktrees/$(basename "$PWD")}`. Never build in the main checkout. Fixed-port tooling may require `max-parallel=1`.
9. Choose persistent recovery root `${XDG_STATE_HOME:-$HOME/.local/state}/bc-drain/recovery/<repo-key>/` and verify it can be written safely.
10. Before baseline validation or the first launch, recover an interrupted run as below. Then record the chosen source. Load `bc-safe-runs` and use its `schedule.md` to write one `## Schedule` in the run manifest. Count the baseline if needed, one final full gate for the whole run, any justified early gates, one target-branch push if authorized, and one release only if the project's rules call for one. The Schedule names the compatible steps and independent work during the waits; it does not grant publish or release authority.

    - **Start the baseline, do not wait.** Record the starting commit and tree SHA, exact full validation command and validation-environment fingerprint (toolchain versions, lockfile hashes, validation config and command). Start it in the background with a completion notification, in a driver-owned clean detached checkout of that commit, separate from the main checkout and all builder worktrees. Follow project offload and heavy-run rules; count the baseline against the shared parallel and memory budget. Offload exclusive tooling or serialize conflicting targeted checks (such as fixed-port tests). Proceed with compatible claims, audits, builds and reviews in their own worktrees. Why: the baseline gates landing, not independent work.
    - **Reuse only with proof.** Before launching work in a new run, reuse a prior baseline only if it completed green (recorded exit status 0), its raw log matches its recorded hash, and the starting tree SHA (or the project-declared relevant subtree) and environment fingerprint, including command, match exactly. Record the proof before launch; a nonzero exit or missing, unreadable or differing evidence means start a fresh baseline. A completed red result can be evidence on [same-run resume](resume.md), not across runs. Why: equal source alone does not make validation comparable.
    - **Record attempts and results.** In the manifest record started state, attempt, checkout and log paths, completion marker and result. Keep the raw log outside the checkout; record its hash, exit status, failing test IDs and summary. A completed suite with failing tests is a result. If no result can be produced (crash, infrastructure error, timeout or kill), retry once. If it still cannot produce one, allow in-flight work to reach review-ready, preserve the work and stop as `SYSTEMIC_FAILURE` with landing blocked. Once the result is recorded, remove the clean, unedited baseline checkout without force. Why: partial output cannot certify what failed on the starting tree.

State the run artifact root and the recovery root in the run's opening report, as `bc-durable-subagents` states a run folder before launch.

## Resuming an interrupted run

If a run was interrupted, read [resume.md](resume.md) at preflight step 10, before deciding whether a baseline or more launches are needed.

## Select, classify, and claim
When inspecting existing claim tips, use the Released Claim Marker definition in [resume.md](resume.md).

Select the next eligible unit as the chosen source page says, skipping live claims (not valid marker refs) and in-flight units. Prioritize units with a valid local recovery bundle. For a pending decision, [reread and apply](#owner-instructions-and-decisions) before marking it blocked. If required intent remains missing after investigation, mark `HUMAN_BLOCKED`.

Classify risk cheaply in the driver before claim: **high-risk** means compatibility replacement/retirement, migration/cutover, systemd or external-service semantics, or a broad public acceptance surface. Also classify a unit as high-risk if it changes how work lands, or changes a contract that another unit in this run consumes or that has an incoming `depends_on_contract` edge in `relationships.json` where the project has one. Why: settling those contracts before building avoids redoing a landing or work that relies on it; ordinary edits do not need an audit. Classification may choose effort and packet shape, but no auditor/worker is dispatched before ownership is acquired.

Record a **review tier** with its classification reason at the same time. High-risk slices are tier 2 (two independent axes). Ordinary slices start at tier 1 (one combined reviewer) and escalate permanently on a pre-review gate rejection or any Critical finding; see [review-contract.md](review-contract.md). Tier is recorded before dispatch and reported per issue so the cheap path stays auditable; it never lowers mid-issue.

In local-only or single-driver mode, use one driver for claims and landings. That driver may run several builders in separate worktrees up to the recorded cap when their write scopes are known and disjoint, neither depends on the other’s landing, and their tooling can coexist. Otherwise build the overlapping or uncertain units serially to avoid rework. Land one reviewed unit or step at a time; parallel build does not waive exact-diff approval. Before the claim, check read-only for another driver: the evidence the chosen source page names, plus the live sessions in the repository and its worktrees where the harness can list them. Stop on any sign of another driver. Clean evidence rules one out: a harness that cannot list sessions (a sandbox, a headless run) is not a reason to stop. Why: a lone driver that stops whenever it cannot see every session never builds in a sandbox, while a real claim is visible in Git. Record the local claim before dispatch (for work items, follow the source's single-driver claim). Do not create, reuse, release or clean up remote claim refs in this mode. In local-only mode, make no other remote writes either.

Otherwise, atomically claim from the main checkout's tree on the recorded target branch with `git commit-tree` (the coordination ref is still separate):

- **Absent ref** — create a parentless claim commit and push it without force to `refs/heads/bc-drain-claims/issue-<n>` (unchanged create-if-absent path).
- **Valid marker tip** — create the claim commit with parent = marker, then push with `--force-with-lease=refs/heads/bc-drain-claims/issue-<n>:<marker sha>`. Keep it fast-forward; never use plain force or replace a held/malformed tip. Why: the exact lease makes marker reuse a compare-and-swap, so a concurrent claimant cannot be overwritten.

Only a push reporting an update of this exact ref to the new claim SHA **and** `git ls-remote` equality with that SHA proves ownership; a successful but up-to-date push is not ownership proof. A lease rejection is a lost race: skip without spending child tokens, as on a failed no-force creation. Without both proofs, do not dispatch. Then apply the source's authorized claim marks.

Once claimed, fetch the recorded target branch from the recorded remote when present. If its tip has advanced independently since the recorded base, use [Replay on a moved target](#replay-on-a-moved-target) before dispatching. Create `bc-drain-work/issue-<n>` in the external worktree root from the current local target tip, including earlier local landings.

For recovered work, follow [recovery-bundle.md](recovery-bundle.md) only after the claim succeeds. A matching base may restore directly; a changed base requires full diff inspection, validation, and full fresh review.

After the claim/worktree (and any restore) succeeds, a high-risk unit gets a fresh bounded read-only contract auditor before implementation with `baseline: pending` or the recorded summary. It produces:

```text
requirement -> observable test/check
existing public interface -> preservation test
external semantics -> evidence required
known baseline failure -> unchanged/regressed check
guard/rejection clause -> can-its-inputs-differ-in-production evidence
human-only verification -> explicit deferral
```

The guard row exists because an inert guard is the one defect a green suite actively hides: if both sides of a check resolve to the same value on every production path, only an injected test double can supply a differing pair, so the check passes by inspection and by coverage while protecting nothing. Trace each side to where the real caller obtains it. When the unit is *about* a guard, this row is mandatory for every guard the diff touches, keeps, or relocates — a fix that removes one inert clause while leaving its neighbour tautological has not resolved the class.

For replacement work, inventory the complete old public interface from source, tests, and help output—not merely the unit's new-command list. Map every acceptance criterion to evidence. For executable/loader replacement, include argument/environment/cwd/symlink or installed-launcher topology/path or module-resolution and privilege-boundary behavior, not output alone. When acceptance depends on an external platform's semantics (for example systemd, a database, or an API), verify the claim against available primary documentation such as installed man pages/help or an explicitly authorized authoritative source; repository prose and string-presence tests are not sufficient evidence. Record the source/version or mark verification unavailable. This audit exists because compatibility, launcher-security, and service-semantics omissions can pass narrow new-feature tests and become expensive only after landing. An unresolved product choice becomes `HUMAN_BLOCKED`; clear engineering work continues.

## Build and deterministic pre-review gate

Dispatch a fresh builder with [execute-issue.md](execute-issue.md), the unit's contract (issue/Agent Brief, or work item and step), acceptance matrix, worktree, remote identity, base SHA, and `baseline: pending` or the recorded summary. For a performance, size, memory, or structure regression, include `bc-performance-guardrails` and require the check or explanation from the builder contract. Keep validation artifacts outside the project worktree. A work item's review-only step (such as `**Review the state model**`) gets no builder: follow [source-work-items.md § Review-only steps](source-work-items.md#review-only-steps).

For a partial work-item handoff because a simultaneous step outgrew one assignment, follow [the work-item continuation rule](source-work-items.md#when-a-simultaneous-step-outgrows-one-assignment) before the gate.

When it returns `READY_FOR_REVIEW`, the driver—not a model reviewer—must deterministically verify:

- every acceptance-matrix row has evidence—on a rework round, carried-forward plus newly re-evidenced rows together, with the matrix→file map proving every row the fix touched was actually re-evidenced;
- status, changed-file list, and diff are in scope;
- targeted validation passed except for failures allowed by [baseline reconciliation](#reconcile-baseline-evidence); match claimed commands and results to execution evidence and reject an unrun check reported as run;
- no files are staged and no unrelated files are present;
- validation evidence and raw logs are outside the worktree.
- the handoff contains the Test levels record from the `bc-tdd` skill (section Test levels): accept a block with non-empty L1, L2 and L3 lines, or a `Test levels: not applicable: <reason>` line with a non-empty reason when test-first does not apply. Reject a missing or empty record. The short form does not waive applicable checks; the truth of the level or applicability claims is the Spec reviewer's audit.

A passed gate materializes the round's review packet once, outside every worktree: `packet.json` (base SHA, worktree, issue ref, round, `diff_sha256`, axis scope, acceptance-matrix→file map), `diff.patch`, `changed-files.txt`, `acceptance-matrix.json`, `validation.json`, and on re-review `findings-prior.json`. Reviewers consume these paths instead of re-deriving status and diff, and `diff_sha256` is the identity that standing approvals bind to. A gate rejection escalates the issue to tier 2 permanently.

A failed gate returns fixable engineering defects for rework. Product/contract decisions, unavailable access/resources, or irreparable unit-local environment failures requiring human repair become `HUMAN_BLOCKED`; transient/repeated tooling, base, or environment failures stay out of `needs-human` and follow rework or `SYSTEMIC_FAILURE` handling. Do not spend reviewer tokens on mechanically incomplete work.

Run a long check (such as a deterministic gate or browser run) in the background with a completion notification to the driver. Keep dispatching independent units, audits and reviews up to `max-parallel`. Why: waiting in the foreground stalls every lane.

### Reconcile baseline evidence

The driver compares targeted failures as soon as both the raw handoff and a recorded baseline result exist, regardless of which arrives first. Compare each failure, not just its ID: an absent failure, a different failure kind (such as assertion to crash), or additional failing subcases under the same ID is a regression. Record each confirmed or contradicted claim against its durable validation evidence and record any rework disposition; rechecking unchanged evidence, including on resume, does not open or count rework again.

| When the result is available | Driver action |
|---|---|
| Before dispatch | Send the summary. Use the same comparison at the gate. |
| At handoff or before packet creation | Reconcile before passing the gate or creating the packet, even if a pending gate check already passed. Confirmed failures pass this check at the existing tier; regressions reject the gate, escalate to tier 2 and go to rework, not review. |
| After packet creation | Keep the packet unchanged. Confirmed failures alone do not trigger rework, escalation or re-review. Queue regressions for bounded rework immediately and invalidate the approvals whose resolved reliance includes a contradicted claim. Apply this to verdicts already received and to late verdicts when they arrive, using their original packet. Re-review affected axes under the ordinary diff rules; independent approvals remain subject to those rules. |
| Still pending | Explicitly provisional attributions with raw evidence can pass this gate check, not landing. Do not infer confirmation or contradiction from a missing result. Keep compatible work moving. |

## Independent lean review and bounded rework

Follow [review-contract.md](review-contract.md). Dispatch fresh read-only reviewers on the round's packet, without the worker's reasoning or parent transcript: two independent axes in parallel at tier 2, one combined reviewer at tier 1. Both axes must stand approved. Minor findings do not block.

Record each approval as a standing record bound to the packet's `diff_sha256`, with per-axis provisional reliance resolved as specified in the [review contract](review-contract.md#standing-approval-and-selective-re-review). After a rework round, re-dispatch the axis that raised the findings, plus any axis whose deterministic invalidation trigger fired on the rework delta; an axis holding a standing approval over untouched scope is not asked the same question twice. An unmappable delta invalidates both axes—ambiguity costs a review, never an assumption.

Before starting queued rework, verify that every reader of that worktree has stopped. Until then, keep it unchanged: no driver writes or fixer dispatch there, even though the packet is immutable. Keep unrelated work moving. On resume, recover reader status from the manifest and harness; unknown status still holds writes.

For Critical/Important findings, retain the claim and same worktree. Launch a **fresh compact rework worker** with only the current worktree/base, the round's packet paths, unresolved findings, prior dispositions, validation evidence, and the driver-computed implicated row set (the acceptance-matrix rows those findings touch). If rework touches a regression fix covered by the guardrails rule above, include the same skill and check requirement. The packet also carries the fixer limit from `bc-code-review`'s Re-review scope and fixer limits section. It fixes and runs targeted validation, then the deterministic gate, packet refresh, and selective focused re-review repeat. Do not replay an accumulating transcript.

Load `bc-code-review` and stop the rework loop as its Review loops section says: a finding still reachable after two attempted fixes, or the cycle cap, defers the unit; two blocking reviews in a row on new sequences, or one that blocks on a new sequence in stored state with more than one writer and names it a Level 3 candidate (its rule 3), stop it for replanning, which for a work item the source page records. This progress rule prevents superficially different patches from consuming an unbounded loop while preserving useful implementation state. A review-ready result still passes the deterministic gate and receives independent review regardless of child-token volume; token counts alone neither defer an issue nor stop launches. Continue selecting eligible issues within `max-iters` and `max-parallel`.

On deferral, use [recovery-bundle.md](recovery-bundle.md), then record the deferral as the source page says (for issues, a portable `## Agent Rework Brief` comment and labels). Mark the unit ineligible for the rest of this run. Validate the bundle before releasing the worktree; keep the claim until the batch's release boundary below. If safe capture fails, retain evidence and follow the recovery contract's fail-safe handling—never silently delete useful work.

## Bounded replanning

For an original-set work item returned by this drain with `Replanning: <reason> — decides: agent`, address correctable plan defects from review-loop stops and [review-only steps](source-work-items.md#review-only-steps). Never relabel ordinary rework, failed gates, deferrals, owner stops or unresolved waits to qualify. A new request cannot revive a stranded hold: require independent restoration to ready and a fresh return.

- **Revision history:** Before each planner, plan check or step re-review, append the `request_id`, item, next dispatch ID, phase, exact input revision and proposed action to **both** the manifest and dated `## Replan notes`. Record job identity at launch and link the resulting revision, independent verdict and evidence on return. Preserve prior entries, decisions, claim and cumulative `Rounds:` (count each blocking review once). Reconcile before dispatch on [resume](resume.md).
- **Separate planning child:** Hand off only the replanning procedure in `bc-plan-to-pipeline` to a separate fresh `planner` (`bc-drain-planner` at `medium` effort, explicitly passed `bc-plan-to-pipeline` and `bc-safe-runs`) under absent-owner rules, in an isolated planning worktree/branch counted against `max-parallel` and `max-iters`. Keep compatible independent work moving. The driver neither rewrites nor approves its own plan, and the planner writes only the item's planning files and ends at handoff without editing code/tests, committing to the target branch, self-approving, or building. Why: isolating planning in a separate planner-only child counted against run caps preserves independent review, prevents self-approved scope shifts, and keeps replanning inside the run's concurrency and iteration bounds.
- **Independent plan check and resume:** Verify the planning diff changes only planning files and preserves landed commits, ticks, evidence, and valid review scope; then explicitly pass `bc-code-review` (plus the `bc-safe-runs` packet line) to a separate fresh `reviewer` (`bc-drain-reviewer`) for an independent plan check on the actual revised plan revision, with no discretionary skip (`Plan review: none:` is not allowed). Only on approval, verify the planner's readiness bar ([source-work-items.md](source-work-items.md)), record `Plan review:`, commit the approved revision locally, keep active work in `work-active` after verifying its original claim (or promote an eligible draft through normal order rules), and resume at the first unticked step in the same run when possible, including when nothing has landed yet. Why: checking the actual revised diff without discretionary skips stops unvetted or destructive plan edits from reaching a builder, while verifying the existing active claim preserves ownership and avoids rebuilding landed steps.
- **After every rejection or renewed return**, including a failed step re-review, compare independent findings across revisions by failure mechanism, not wording or location. In both records map each prior blocker to resolved, partial or still reachable with evidence; name new paths, what changed in your understanding and why to continue, switch or hold. Continue when review confirms material resolution and reveals a concrete new gap, regardless of round count. For a recurring mechanism, even among new findings, first identify a materially different approach backed by concrete evidence or a new discriminating check (for example, trace every writer against the invariant instead of adding another example). Record what it will distinguish; hold if no such switch is available. Renaming a finding or moving it to another path is not progress. If a changed strategy leaves the same blocker without new evidence or material resolution, stop rather than cycling strategies.
- **Next action:** Send a rejected plan back through the same isolated process with the exact candidate, findings, decisions and approach; correct only those findings without incrementing replans. A new return after approval starts a replan, not a fixer. Count every planner launch against the same caps. Require fresh independent checks on every revision. Hold on demonstrated stagnation (same gap with neither material advance nor a credible different test), unsafe action, missing authority, owner stop or uncertain history. Preserve evidence, claim, reason and next action; keep compatible work moving within limits. Overall resource and iteration stops override progress.


## Driver-owned landing

**Before any local landing**, require the recorded baseline result and [reconcile](#reconcile-baseline-evidence) the step's evidence and approvals. Do not land with unresolved regressions or on a contradicted approval, even with a matching diff hash.

**Per step.** Keep the deterministic pre-review gate, targeted checks and independent review. Only after verifying that **every axis holds a standing approval whose `diff_sha256` equals the final reviewed diff**, inspect status and commit only that diff on the recorded local target branch, plus the source's progress update (the tick and driver review and targeted-check records for a work item; the linked-item update in [source-issues.md](source-issues.md#landing) for an issue). Record the unit, step, reviewed diff hash and landed commit in the manifest immediately. No full gate or target-branch push here. Hold every claim taken this run, including parked and deferred units, until the batch push succeeds (or local closeout in local-only mode). Coordination refs remain separate under the existing claim authorization. A rebase that changes the reviewed diff invalidates standing approval: validate the new diff and obtain fresh focused approval on both axes before landing it.

Once the landing is recorded and no agent is running in the builder worktree, perform the [exact landed copy checks](#release-an-exact-landed-copy) before starting another step or stopping, even if the batch gate and closeout will run later. An uncommitted builder diff is the reason to check, not a reason to skip the proof.

**Per batch.** When the run ends (including an early stop that would publish), let active children reach a safe boundary. If the batch has local landings, default to one full project gate at batch end, on the combined clean local target tree after the last change and before any target-branch push. Add an earlier full gate if one run is not enough: for example, later steps build on a risky shared-code change, migration or wide refactor, or a failure would be hard to locate in a large batch. Record the extra run and its concrete reason in the Schedule before running it. When later work depends on the risky change, gate that change after its reviewed local landing and before starting the dependent work. Do not split the run into per-item publication batches. A justified early gate is not a closeout or publication boundary and never replaces the final gate for the whole run. Fewer pushes is never a reason to skip a needed gate. For every attempt, record the exact command, result and checked commit and tree SHA together in the manifest. If stopping without a passing final gate, preserve the unpushed commits and manifest for resume; do not finish the units or push them.

- **On failure:** name the step implicated by the failing test IDs, or record that it is unknown. Route a fix through normal targeted validation, independent review and local landing, then rerun the failed gate on the corrected tree. If a fix cannot safely land, stop with the batch unpushed. A cached baseline is not a pass.
- **On final-gate pass:** finish completed work items, including linked items, as the source page says. After the gate, allow only those closeout records and generated index updates, and check them with the project work-index check. Record the publication tip separately if these records advance it; any other tree change needs a new batch gate. Before any target-branch push, including a retry after replay, repeat the [preflight push-URL check](publishing-preflight.md) if the manifest records a push URL: stop and report unless the recorded remote still has exactly that one push URL. Recheck authorization for the exact recorded destination; a no-policy yes applies only to the same run and destination. Push once with `git push "$remote" "HEAD:refs/heads/$target_branch"` using the manifest values. Record the result. If a rejected push reveals an advanced target, use [Replay on a moved target](#replay-on-a-moved-target) before retrying; for any other push failure stop publication and report the failure for reconciliation. Keep the local commits, manifest and claims; do not close remote issues before a successful push. In local-only mode, skip the publish check and all remote writes, and report the named local branch. After a successful push, close authorized remote issues and release their claims as the source page says. Follow the project's own release rules once per batch where applicable; a passing gate does not grant release authority.

The driver owns commit/push/close so implementation and rework workers cannot bypass independent review or the batch gate.

### Replay on a moved target

Let active children reach a safe boundary. Preserve the local commits, manifest and claims while replaying the run's unpushed commits, including source bookkeeping, in order on the freshly fetched target. Compare every replayed reviewed diff with the recorded reviewed diff using the same review comparison. Stop on the first conflict or changed reviewed diff and report it with the preserved evidence; never resolve it under the old approval. Otherwise record the new base and landed commits, continue on the replayed tip, and run the final batch gate on the replayed tree before publication. If the push was already rejected, the old gate does not count: gate the replay, refresh any closeout records against the new commits and gate, check authorization, then retry with a normal push. Record the replay's old-to-new commit pairs in the manifest for the work-item [review-range rewrite](source-work-items.md#review-range-rewrite) before Finish checks the index; after a rejected push, rewrite ranges in the replayed closeout commit itself, not a follow-up, before rechecking the index. Never force-push. Why: teammates moving the target need not stall work whose review evidence still holds, but the batch gate must check what will actually ship.

For `HUMAN_BLOCKED`, [reread and apply](#owner-instructions-and-decisions) before parking or filing the question. If the driver settles the decision, continue without parking. Otherwise park the unit as the source page says: the owner sees the decision or missing access first, the options and what happens if they pick each, then the exact evidence. Leave SHAs, paths, and commands untouched. Do not load `bc-plain-language`. For `SYSTEMIC_FAILURE`, stop new launches, let active children reach a safe boundary, preserve/classify each unit, and report stale resources rather than guessing or destructive cleanup.

Local release remains the no-force deletion of an accounted-for claim after the terminal-state checks below. A valid marker ref may also be deleted as optional cleanup with `--force-with-lease=refs/heads/bc-drain-claims/issue-<n>:<marker sha>`. A moved tip rejects cleanup; leave it alone. Markers left in place are harmless. Why: cleanup must not delete a claim acquired since inspection.

Release terminal worktrees and branches only with landing proof (including the [exact landed copy proof](#release-an-exact-landed-copy)), a blocked unit with no useful local work, or a validated recovery bundle. Release a terminal claim only after the batch push (or local-only closeout) and its applicable source closeout, and only with the same terminal-state evidence. If publishing stops before a successful push, keep all claims taken this run. Never reset/clean the main checkout or another unit's worktree.

### Release an exact landed copy

After recording a step's landing and once no agent is running in its builder worktree, account for the builder's uncommitted copy before the next step or terminal cleanup. The driver, not the builder, takes the snapshot. Use this proof only when every check succeeds:

1. Match the SHA-256 of the packet's external `diff.patch` to the reviewed diff hash in the manifest's landing row. Verify the recorded landed commit is an ancestor of the local target tip (`git merge-base --is-ancestor`). Verify the builder branch tip is the packet's base commit and nothing is staged.
2. Compare two Git tree IDs **before changing the worktree or its real index**. In the builder, with `GIT_INDEX_FILE` set to a fresh temporary index, run `git read-tree HEAD`, `git add -A`, then `git write-tree`. In a separate temporary index, run `git read-tree <packet-base>`, `git apply --cached <absolute-path-to-diff.patch>`, then `git write-tree`. Different IDs mean the builder holds other work: stop without changing it. Check and count ignored files; if the builder handoff or packet explicitly designates an ignored path as evidence or output, keep the worktree. A path mentioned only in a recorded gate command (for example `go build -o bin/service .`) is not protected output.
3. Only on equality, use the real index in the builder: `git add -A`, then commit with `--no-verify` and a message naming the landed commit. This snapshot records the reviewed content; it is not a landing. Verify its tree equals the two computed trees. If not, keep it and report why.
4. Before branch movement or removal, record the worktree path, branch, base, snapshot commit, both tree IDs, landed commit, and ignored-file count in the manifest. If another step needs the worktree, move its clean builder branch to the landed commit with `git switch -C <branch> <landed-commit>` before starting that step. The builder is terminal as soon as its last step (including a gate fix) lands, independently of item completion. Release it at that landing boundary without waiting for the batch gate or closeout: run `git worktree remove <path>` (no `--force`), then `git branch -D <branch>`; the recorded snapshot proof permits `-D` even though the snapshot is not an ancestor of the target. Record both actions. Only ignored files not named as evidence or output may be discarded.

In all other cases, keep the worktree and name it and the reason in the closing inventory. Never clean, hard-reset or stash the builder's files to make this proof pass. This does not move the claim-release boundary.

## Recurring-defect tune

When the same failure shape appears across at least two workers/reviews, patch the **run-local dispatch packet** for later workers with additive clarification. Never edit canonical concept files during a drain, weaken gates, or hide a recurring failure. Quote the patch and trigger in the final report; promotion to canon is a later user decision.

## Optional architecture observation

After landing, read [architecture-observation.md](architecture-observation.md) when considering a structural observation or handling worker follow-ups.

## Stop and report

Stop when the eligible queue drains with no pending bounded planning, `max-iters` or a session-wide cap is reached, or systemic base/tool/environment failures recur. At a hard limit (`max-iters` or session cap), let active children reach safe boundaries, record all outstanding work (landed, pending replans, bounded holds, blocked original items, claims, worktrees) in the report, and stop rather than starting another run to evade the limit. Why: restarting to reset caps defeats the owner's spend and iteration bounds. Apply [batch landing](#driver-owned-landing) before publishing anything.

Write the full report to the run log (a `report.md` in the run artifact root) and give the user a short chat report drawn from it. The run log records: LANDED commits; HUMAN_BLOCKED reasons; REWORK_DEFERRED units and bundle/brief status; SYSTEMIC_FAILURE classifications; bounded replan attempts, independent plan-review outcomes, and held or still-blocked outstanding work with next actions; blocked/claimed units; recurring-defect packet patches; stop reason; each dispatched child as `role — launched model + thinking — list-API $` plus the child-run total (or `$unavailable` on a row or the total); review/rework rounds; repeated-finding circuit events; baseline and final full-validation counts; baseline outcome (including attempts, reuse proof if used, and pending deltas and approvals reconciled or still blocking landing); per-issue review tier with its reason and any escalation trigger; axes dispatched per round and re-reviews skipped by standing approval; any stale worktrees/claims; and what resume recovered: claims adopted, bundles restored, claims released as untouched, and claims left in place as unaccountable. Add the source page's report lines. Confirm the main checkout is clean.

The chat report is for someone who may be new to the pipeline. Lead with what landed and where (each unit, its commit, the branch it reached), then whether the checks passed and whether the reviews approved, then anything that needs the user (a blocked unit and its question, a deferred unit, a failure that stopped the run) and why the run stopped. Use plain words; leave out internal terms such as claim commit, review tier, marker or standing approval, recovery and artifact paths, and nothing-to-report lines (no stale claims, no storage check configured). Name the run log path once so the detail can be found. Why: in a stranger's test run, the chat report led with tiers, claims and `$unavailable` rows, which told a newcomer nothing they could act on.

After the run, from the main checkout run `python3 .bc-agent/scripts/work_index.py --ideas-reminder 2>/dev/null || true` and put any line it prints last in the chat report.

Show the child cost table in chat only when at least one child's cost is known; when every cost is unavailable, the table stays in the run log only. The table lists children, not tokens. A token sum is noise here: cache swamps it, and Luna tokens are not Grok tokens. The comparable unit is list-API dollars. Each row is one dispatched auditor, worker, planner, reviewer, or rework child — drain-phase role (`audit` / `build` / `plan` / `review-spec` / `review-standards` / `review-combined` / `rework`), the launched model and thinking level, and that child's list-API cost — then `List-API estimate` as their sum:

```text
## Child runs
- #17 build — GPT-5.6 Luna max — $0.27
- #17 review-combined — Grok 4.6 high — $0.17
List-API estimate: $0.44
```

Price by summing the harness per-call `cost.total` when present, otherwise the provider's published input/cached/output rates. Write `$unavailable` rather than inventing a price. These are list equivalents, not subscription debits. Never report a single turn's `totalTokens` as the run. The driver session is not a child row. Child-token totals are not a run-control or report metric.

### Continue after a clean work-item run

Start another ordinary run in this session without asking for a run count only if **all** of these hold:

1. The owner asked for a drain with remaining requested work, not a single run or expressly local-only work. Keep any owner limits, including a session-wide cap; at a hard limit record outstanding work and stop rather than starting another run to evade it. Why: starting another run past the cap would bypass the owner's spend and iteration limit. Local-only *authorization fallback* is a publishing mode, not a limit the owner requested.
2. The pinned source is work items. Newly ready issues neither change it nor block it.
3. The run stopped because the eligible queue drained, not because it hit `max-iters`, a session cap, or recurring failures. When nothing has landed yet in the current run and an in-scope item clears bounded planning, resume in the same run rather than waiting for closeout. Why: closeout gates apply to landed changes, and waiting on a nonexistent landing would stall a ready replan.
4. Closeout of landed work is complete. When any item landed, the final batch gate passed, every completed item is in work-done with its claim released, the authorized push is verified or local closeout is complete, and any required release finished. If a required release is still pending at this decision, stop and report it; do not wait just to start another run. Never treat an outstanding claim as released. A bounded hold, park or owner obligation is isolated only with recorded reason, next action, preserved work, accounted claims and proven independence from remaining work. Continue past isolated cases only. Deferrals, failed removals, unsafe active work or unclear evidence in the manifest, report or obligations still stop continuation.
5. Refresh the index. Another original-set item is now eligible in normal order, including remaining named items. Require actual work-done closure for blockers and independent approval for replan returns. Never pull in outside work.

For a work-item closeout, once the existing operations have settled, record one entry in the existing manifest pointing to the done commit, the applicable claim-release evidence, the verified push or local closeout, and the release result or why none applies. Do not write it when the done commit is first made. For a local claim, the committed move to work-done with `Held by:` removed is the release evidence; local-only mode and projects without a remote do not need a remote write to prove local closeout.

Say in one line why you continued or which condition stopped you. The next run uses the same source, carries forward the same `request_id`, original requested ready set, and full per-item revision and dispatch history, and gets a new run ID, manifest, Schedule and `max-iters` count; reread the skill files and repeat every applicable preflight check, including the base, publishing authorization and whether another driver is active. Never reuse consent from the previous run. Apply the existing authorization rules, including local-only fallback when there is no policy and the owner cannot answer.
