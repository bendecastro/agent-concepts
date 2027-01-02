# Work-item source

Before claim moves, promotion, ticks, parking or other target writes, apply [checkout protection](checkout-coordination.md).

The work-item source of [bc-ready-to-done](SKILL.md). The unit of work is one work item, its claim key is `item-<slug>` (the item's file or folder name without `.md`), and its contract is the item: its `plan.md` steps and `requirements.md` for a large item, its steps for a small one. Resolve the optional work-shelved, work-drafts, work-ready, work-active and work-done folders and the ideas file through the project's "Where things go" table, and follow the work-item rules in `.bc-agent/AGENTS.md`. Everything here is specific to work items; the claim protocol, packets, review, landing, recovery and safety live in [SKILL.md](SKILL.md).

## Eligibility

**Recheck before writing and again immediately before promotion**, both after replan review and on resume. Verify the unique path in the current target checkout, identity, scope, blockers and ownership under the project work-item rules. Only promote a still-current draft, unclaimed or held by this verified driver. Stop and report on drift, a competing or uncertain claim, or a move to the shelf. Why: an approved planning copy or answered wait can outlive the draft.

Exclude work-shelved before selection, wait reassessment and replanning, even for named work or an empty queue. A retained marker is not a request to return; a shelved blocker is unfinished. Never claim, edit or restore a shelved item. Why: an empty queue or an answered wait does not reverse the owner’s decision to set work aside.

An item is eligible when all three hold:

- it is in work-ready (`work/1-ready/` by default), with neither `Waiting on owner:` nor `Replanning:`;
- every local blocker is in work-done and the live check below clears every external wait;
- it is next in pipeline order: the generated table in `work/README.md` (run the project's work index script first so it is current), or the project's order rules when the project has no generated table. Take the first eligible item; never jump an item the order puts ahead of it. Why: an unattended drain has no one to say which item matters more, so the owner's order is the only priority it has.

When the user's request names an item ("build 003-whitespace", "build the item I just planned"), that naming decides ordinary rank, not a conflict with the saved line. Settle [entry](SKILL.md#before-choosing-work) first. Provided the other two conditions hold, build the named item without asking again. Skip the rank move only for a recorded explicit override naming the deferred line work. Otherwise record the change the project's way in the claim commit — for example move the item to the top of `work/order.md` — and rerun the work index script. Why: the user has already chosen; asking again whether to skip the items ahead stalls a run the user started on purpose.

Before selection reassess in-scope waits under [Resume](#resume), even with no ready units. Skip drafts until properly promoted or eligible for [bounded replanning](#bounded-replanning). A decision alone proves neither readiness nor authorization to build. A ready item blocked by a draft or by an unclosed item in work-active (even if its steps landed locally) stays waiting and is skipped until its blockers move to work-done; when a blocker moves to work-done, reconsider only affected items from the original requested ready set. Never pull unrelated drafts or issue queues into scope, and never retry a stranded draft or active hold from an earlier request in a fresh drain (only work independently restored to work-ready that freshly returns during the new drain can qualify). Why: an item still in work-active has not cleared closeout or the batch gate, and carrying old holds or outside drafts across drains would loop unfixed work or build items the owner never queued. Report any ready item with `Waiting on owner:` or `Replanning:` as misplaced; do not claim it. An eligible item whose steps still lack done-criteria or out-of-scope is parked (see [Park](#park)), not guessed.

An item already in work-active is either a live claim (see [Claim](#claim)) or interrupted work for the core's resume rules; never start a second run on it.

## Live blocker check

For named and ordinary selection, immediately before **any** claim, on active recovery or resume before further work, at safe checkpoints and at closeout, read the current target checkout again. Compare the unique item name, folder and exact `Blocked by:` declaration with the intended item and fresh `python3 .bc-agent/scripts/work_index.py --json --no-history` output. On drift reassess eligibility from source; `work-entry.md` decides whether scope needs a new answer. Local-only work retains its existing checks without a registry.

For a qualified header require `external_dependencies_complete: true`, matching direct `external_dependencies` for every qualified name and all statuses `done`. Missing support or evidence, read failure or any other status blocks even an active item. Record target, witness path, reason and next action (upgrade, restore registration, clarify identity or await completion). Skip before claim; after claim pause at the next safe checkpoint, retaining ownership and evidence for reconciliation. Continue only eligible independent local items in the original scope. Never dispatch, repair or write upstream. Why: neither a claim nor the local table freezes the producer.

## Claim

Repeat the [live blocker check](#live-blocker-check) immediately before acquiring ownership.

The claim unit is the whole item. Different items may run at the same time, with one active builder per item.

**Commit the whole claim.** `git mv` has already staged the old path. After adding `Held by:` and rebuilding the index, `git add` the new path and every other file the claim changed (the index files, and `work/order.md` if the rank changed), never the old path, and commit only if that succeeds (`&&`). Do the same for every later move. Why: `git add` stages nothing when one path no longer exists, so naming the old one commits the bare move without its holder.

**When preflight permits remote claims**, claim the item with the same no-force protocol the core uses for issues, on `refs/heads/bc-drain-claims/item-<slug>`: create-if-absent without force, ownership proven by the push update plus `git ls-remote` equality, a lost race skipped before dispatch. Released Claim Marker reuse applies only to a valid marker whose body names `item=<slug>` in place of `issue=<n>`; any other existing tip is held. Then `git mv` the item from work-ready to work-active, add the driver's `Held by:` line (below), run the work index script, and commit the move on the recorded local target branch before the builder starts. Do not push the move separately; the claim ref coordinates drivers until the batch is published.

**Without a Git remote, or when the core preflight records single-driver or local-only mode**, the committed `git mv` from work-ready to work-active is the claim. Start the builder's worktree from that local claim commit, not a fetched tip, and do not push the move before the builder starts. Only with no Git remote, skip the [core preflight's publish check and claim-ref authorization](publishing-preflight.md) (steps 2 and 3) and run every other preflight step. In local-only mode all commits stay local. Use the core single-driver scheduling rule: claim each item before dispatch, parallelize only disjoint builds, and land one step at a time. Before the claim, check read-only that no other driver holds the item:

- no worktree (`git worktree list`) and no local or remote branch named for the item, other than this run's own;
- no commit on any other branch that moves the item to work-active (`git log --all -- <work-active>/<item>`);
- the item is not already in work-active (an item there is a live claim or interrupted work; see [Eligibility](#eligibility));
- the owner's answer to the push question is recorded, or local-only mode was agreed;
- where the harness can list live sessions, none is working on the item.

Stop and report if any of these shows another driver. When all are clean, claim the item and start its builder, even when the harness cannot list sessions. Why: a local commit is not atomic across drivers, so a second driver could build the same item; but another driver leaves a worktree, branch or claim commit in Git, so clean Git evidence is the proof a lone driver has.

## Held by line

The driver holds the item, not its builder: in the commit that moves the item to work-active, or the first commit when it resumes an item already there, it writes `Held by: <tool> <session> since <YYYY-MM-DD HH:MM> <UTC or +HH:MM>` under the item's header lines (its agent tool, its session name or id without spaces, the time it started), replacing any line a stopped driver left. It removes the line in the commit that parks, defers or finishes the item, and before ending a run that leaves the item in work-active. The builder in its worktree never writes it. Why: your dashboard shows who holds each active item and since when, and a line left behind looks like a live run.

## Build

Build the item's steps in order in one worktree, with the item and step as the builder's contract in place of an issue and Agent Brief. A review-only step gets no builder; see [Review-only steps](#review-only-steps). At each builder launch, record your own current run (harness, model and effort) alongside that builder in the manifest. For each build step:

1. the builder implements the step as the core's build contract says, ticks the step's checkbox in the item and reruns the project's work index script in its worktree, so the reviewer sees the tick and the regenerated index in the step's diff, and returns `READY_FOR_REVIEW` for that step;
2. the driver runs the deterministic pre-review gate and full review on the step's diff, with rework under the [code-round rule](SKILL.md#independent-lean-review-and-bounded-rework);
3. after approval or completion of that rework the driver lands the step (core landing). The work folder is the folder holding the work-* folders of the project's Where things go table. First it checks that the diff changes nothing there or in the work index file except this step's tick and the regenerated index, and stops otherwise. It applies every file of the final gated `diff.patch`, new files included, except the work folder and index (for example `git apply --3way --exclude='<work folder>/**' <diff.patch>`); a file untracked in the builder worktree but present in `diff.patch` is part of the final diff. Then, on the target branch's copy of the item, it ticks the step itself, records the step's `Review:` and `Gate:` lines and any `Rounds: <n> blocking reviews, <m> replans` change, updates the [build credits](#build-credits), reruns the work index script, and commits all of it as one commit. The `diff_sha256` still covers the whole final diff, and the exact landed copy proof in step 4 compares the builder copy with the packet base plus `diff.patch`, not the landed tree; neither is ever a reason to leave a file of the diff out. Why: the driver edits the same item on the target branch while the builder works, so applying the builder's copy of the item conflicted in two of three landings on 2026-12-18;
4. for the next step, use the [exact landed copy proof](SKILL.md#release-an-exact-landed-copy) to move the clean builder branch in that worktree to the landed commit before starting from it; if the proof fails, keep and report the worktree rather than moving the branch on that proof.

A step whose `Blocked by:` names an earlier unfinished step waits for it; the order of the steps is the build order. A step deferred under the core's rework rules defers the whole item: record the Agent Rework Brief in the item under the step, remove its `Held by:` line, and keep the item in work-active. Validate the bundle before releasing the worktree; keep the claim until the batch push succeeds (or local closeout in local-only mode). For a `bc-code-review` loop stop, preserve the unlanded diff and review evidence in a validated bundle and record the trigger, `Replanning:`, dated notes and `Rounds:`. A simultaneous deferral wins. Otherwise keep the active claim and route an agent decision through bounded replanning; file only a genuine owner question. Never land the rejected diff as part of a plan change.

### Bounded replanning

Apply the [core progress and stop rules](SKILL.md#bounded-replanning) to each in-scope `Replanning: <reason> — decides: agent` return.

1. **Pre-dispatch write:** Record each dispatch in both places as the core specifies. Keep lifetime `Rounds: <n> blocking reviews, <m> replans` separate from dispatch IDs.
2. **Planning handoff:** Run only `bc-draft-to-ready`'s replanning procedure in an isolated planning worktree/branch under absent-owner rules, preserving landed commits, step ticks (marking invalidated landed steps `Superseded`, never unticking), `Review:`/`Gate:` lines, and valid review scope; the planner edits only planning files and ends at handoff with `Plan review: pending` without editing code/tests, committing to the target, or building. Why: preserving landed ticks and review lines keeps verified code intact while isolating plan edits from execution.
3. **Independent plan check and resume:** Explicitly pass `bc-code-review` (plus the `bc-safe-runs` packet line) to a separate `reviewer` (`bc-drain-reviewer`) for an independent plan check on the actual revised plan diff/commit (never skip), verify the planner's readiness bar, and commit the approved plan revision locally. Why: skipping plan review lets unvetted plan changes enter execution, and verifying ownership below prevents duplicate claims or redoing landed work:
   - **Active item:** keep it in work-active, verify its original claim (`Held by:` and `refs/heads/bc-drain-claims/item-<slug>`, or single-driver local claim checks), and resume at its first unticked step without rebuilding landed steps.
   - **Draft item:** promote via `git mv` from work-drafts to work-ready (removing its old draft-tier line from `work/order.md` before `work_index.py --place`), refresh the index, and claim/resume normally when eligible.
4. **Hold:** When the core requires a hold, keep the claim until batch/local closeout (never treat an outstanding claim as released), remove `Held by:` before ending a run that leaves the item active, preserve the reason and next action in `## Replan notes` and the item, and continue compatible independent items within caps. A draft or hold is not completion.

### When a simultaneous step outgrows one assignment

On a partial builder handoff, check the diff and verification evidence and confirm the writer has stopped. If the acceptance is unchanged and the combined diff is reviewable, keep the claim, worktree, original base and verified work. Divide the remainder into sequential worker-sized assignments. Give each fresh builder the existing diff and evidence, the unchanged step contract, and only its part and focused checks. Keep the step unticked until the whole step is ready; gate, review and land the combined diff against the original base as one step. If the combined change cannot be reviewed and repaired safely, stop before dispatch, preserve the verified work and defer for re-slicing; reviewing just the last part is not enough. If acceptance must change, use the existing park or replan rules instead.

In the landing or deferring commit, the driver writes a short note under the original step: why it split, the assignments and their outcomes (including anything still unfinished). The run log alone is not the item record. A continuation is not a blocking review or replan and does not increment `Rounds:`. Unsplit steps need no such note.

### Review-only steps

A review-only step asks for an independent review of what the item already states and changes no code or artifact: `**Review the state model**`, or any step whose contract is to review the item's existing requirements or model. It has nothing to build, so:

1. never dispatch the builder for it and never create a builder change for it; zero builder runs;
2. dispatch the reviewer (`bc-drain-reviewer`) directly on the claimed branch against the item's `### State model` and requirements, using [packet scope](review-contract.md#scope-for-every-packet) to check missing states, events, orderings and version pairings affecting the requested operation;
3. on `APPROVED` the driver ticks the step's checkbox itself, records `Review: approved by <reviewer> <YYYY-MM-DD>` and `Gate: pass no code gate needed at <commit> <YYYY-MM-DD>` under the step ([Review and Gate lines](#review-and-gate-lines)), reruns the work index script, commits on the target branch, and starts the first build step from that commit;
4. on `changes requested`, record `Review: changes requested by <reviewer> <YYYY-MM-DD>` and update `Rounds:`. Leave the step unticked. Never edit the requirements or model yourself or send a fixer.
   - Check blockers against [packet scope](review-contract.md#scope-for-every-packet) before routing. Apply `bc-code-review` loop bookkeeping and defer/cap stops first. For a correctable plan or model defect, [resolve decisions](SKILL.md#owner-instructions-and-decisions), record `Replanning: <findings> — decides: agent` and send findings and decisions through [bounded replanning](#bounded-replanning). Park genuine owner blocks; hold other unresolved failures.
   - Preserve the unticked step. After independent plan approval and local commit, dispatch a fresh reviewer on the revised model or requirements for this step. Use the repeat packet above; require dispositions for prior findings and evidence for any new in-scope paths. Only its `APPROVED` unlocks point 3. Why: accepting a plan does not verify its model.
   - On another `changes requested`, repeat point 4 under the core progress rule with the full finding history. A failed step stays unticked and blocks execution even when replanning continues.

## Review and Gate lines

Every review verdict and gate run on a step is one line in that step's Notes, each on its own indented line under the step, oldest first, kept when a later round passes:

- `Review: <approved | changes requested> by <reviewer> <YYYY-MM-DD>`, one per reviewer verdict, where `<reviewer>` names who reviewed (the reviewer role or agent, `tier-1`, or `owner`);
- `Gate: <pass | fail> <command> at <commit> <YYYY-MM-DD>`, one per run of the deterministic pre-review gate or the project's check command, where `<commit>` is the short SHA the checked tree was built on (`HEAD` when the gate ran).

When landing after a blocking review without another round, keep `Review: changes requested` for each blocking verdict and add `Review note: findings fixed; landed without re-review` under the step. If `.bc-agent/work-index.toml` sets `accept_fixed_findings = true` under `[closeout]`, the driver writes `Review: findings fixed by <builder> at <base>..<commit> <YYYY-MM-DD>` for the full corrected range in place of that note, after the blocking verdict in the same step. Never record an approval that did not happen.

The driver writes the lines, and updates `Rounds: <n> blocking reviews, <m> replans` in the item's header for each blocking review, in the landing commit for a passed step and in the deferring commit for a deferred one. Use those exact labels even when a count is 0 or 1. The builder's only edit to the item is its step's tick; reviewers never edit the item. When review defers a step whose tick is in the builder's diff, nothing of it has landed: the deferring commit leaves the checkbox unticked and records the deferral as above. Why: your dashboard reads these lines to show whether each step passed review and the gate, and a result kept only in the run's artifacts is gone once the run is cleaned up.

### Build credits

In the landing commit, replace these three item header lines together. Earlier credits stay in Git, not beside a new builder.

- `Build driver:` the run recorded at that builder's launch, even if another session lands it. Never substitute the lander. Equal driver and builder runs still get two equal lines.
- `Built by:` the builder's own run. For direct work without a builder subagent, put the session that did the work here and `self` on `Build driver:`.
- `Reviewed by:` the reviewer's run.

Use `<harness> · <model>:<effort>`. Omit unknown harness or effort. Remove any line you cannot fill, including when its model is unknown; never leave `self` without `Built by:`.

A deferred step or one that builds nothing (including a final check) changes none of the three. For several steps in one commit, use the last that built something. For several builders, credit the builder whose diff lands last (including rework) and its launcher. A fix after a failed batch gate counts as a build step.

### Review-range rewrite

At closeout, check each step's latest `Review:` verdict. Rewrite its range only if the verdict is an approval, or a `findings fixed` record the project accepts, with a resolvable range whose end commit is not an ancestor of the target tip, and the step's manifest landing record or replay pairs identify an equivalent range on that target. Verify with Git: the ranges must have the same number of commits and the same `git patch-id --stable` for each commit, in order. On a managed replay, verify the generated index separately as in [checkout coordination](checkout-coordination.md#replay). Regeneration can change the patch ID. For each old and new commit compare the first field of this pipeline from the project root (check both commands succeeded, and count an empty diff only against another empty diff):

```sh
git show --format= --binary "$commit" -- . ':(exclude)work/README.md' | git patch-id --stable
```

A stable patch ID ignores whitespace; it does not override a changed-diff finding from the review comparison.

Replace only the range on that line, add an indented `Review note: reviewed as <old range>` under the same step, and report the replacement. Both lines are closeout records. Otherwise leave the records as they are and let the project's check report any invalid closeout; for a changed code diff follow the [code-round rule](SKILL.md#independent-lean-review-and-bounded-rework). Do not add a range to a plain approval or rewrite a `Gate:` line.

## Park

Before parking a decision (`HUMAN_BLOCKED`), follow [Reread and apply](SKILL.md#owner-instructions-and-decisions). If the driver settles it, record it and continue without writing `Waiting on owner:` or parking the item. If evidence contradicts an owner-approved method, send that choice to the owner now with options and evidence; don't replace it yourself. Give the next builder and reviewer the resolved contract with the answer and reason, keeping the driver’s own preflight and landing duties separate. Hold only dependent work: a decision that blocks only a later step does not stop the steps before it, so claim the item, build and land those steps, and park when the build reaches the blocked step.

Once the builder has stopped, the driver moves the finished part and its acceptance, word for word, into its own step before the disputed one. If the diff touches the disputed part, preserve it and hold. Before review, commit the split separately on target, noting under the disputed step the question, when it was sent, and 'do not build until answered'. Why: a restart after landing must still see the wait. Give the reviewer the split text, then gate, review and land the existing diff as that new step. Tell the reviewer that for this split only, the driver ticks the step and regenerates the index on target at landing.

If nothing was split, commit the same note under the disputed step now. Then build, gate, review and land independent later steps as ordinary steps, each builder ticking its own, before parking the remainder in one commit. Recheck for an answer first; if it arrived, record it and continue instead. Why: the answer cannot change that work. To park:

- `git mv` it from work-active to work-drafts;
- add the line `Waiting on owner: <question>`, phrased so the owner can answer it: the decision first, the options (as [Owner instructions and decisions](SKILL.md#owner-instructions-and-decisions) allows) and what each leads to, then the evidence;
- tick only steps that landed and keep their commits;
- remove its `Held by:` line;
- run the work index script.

File the question where the owner sees questions: the project's or machine's instructions name the place, and the private overlay may name the tool. If no place is named or the named place cannot be used, the parked item's `Waiting on owner: <question>` line is the fallback; include the exact question and item in the run report. Release the worktree if there is no useful local work, or preserve useful work in a validated recovery bundle before releasing it. Keep the claim until the batch push succeeds (or local closeout in local-only mode). Why: the work item shows it is waiting even without a separate question destination.

## Resume

On resume, [reassess](SKILL.md#owner-instructions-and-decisions) even waits without recommendations. Record the actual owner answer or supported agent decision beside the affected step or requirements, update the inbox and clear only the settled `Waiting on owner:`. Never overwrite an owner reservation.

For a parked draft only, if the plan meets the planner's readiness bar (including no `Replanning:`), `git mv` it from work-drafts to work-ready; otherwise leave it in drafts for planning. Keep active items in place and verify the original claim. Clearing a wait does not remove `Replanning:` or authorize replanning. Re-place it in the order when promoted, run the work index script and commit. The item resumes at its first unticked step when eligible again. A noted, unanswered question on that step means go to [Park](#park), never dispatch.

## Finish

If a later local landing changes files covered by a still-open item's review, get an independent closeout integration review for that item before the next local landing or the batch gate, whichever is first. A clean work-index check is not approval: it can credit a sibling's range for edits to a shared path without checking whether the earlier behavior still works. Have the reviewer check that behavior on the combined tree and record the verdict in the earlier step's Notes, including the actual reviewed range where required. Do not substitute a driver approval. Disjoint changes alone need no extra review.

Ignore regenerated files such as the work index and, within item files, only step checkbox ticks and the mechanical `Plan driver:`, `Planned by:`, `Build driver:`, `Built by:`, `Reviewed by:`, `Held by:`, `Review:`, `Gate:`, `Rounds:` and `Spent:` updates. Requirements, step text and evidence changes still need review. Why: bookkeeping does not change the scope or substance of the prior review; a gate pass does not restore stale review coverage.

When the last step lands locally, the item stays in work-active and its claim stays held. After the batch gate passes, repeat the [live blocker check](#live-blocker-check) before closing any item. If a completed item is now blocked, retain the claim and stop batch publication for reconciliation; otherwise finish every completed item the gate covered: record its passing batch `Gate:` line, fill `## Outcome` with what landed (the step commits and validation; a closeout commit cannot cite its own SHA), record spend as described below, remove `Held by:`, and `git mv` it into the work-done month folder `<YYYY-MM>/` (create it when missing). Apply the [review-range rewrite](#review-range-rewrite) before the index check. Regenerate and check the work index; commit the closeout records for the single batch push. Release the claim after publication (or local closeout in local-only mode); release the worktree only with the core's landing proof.

The `Spent:` line comes from the spent script beside the work index script: run `python3 .bc-agent/scripts/work_spent.py <item-name>` in the main checkout and paste the line it prints, unchanged, as the last line of `## Outcome`, for example `Spent: 2h 10m active, 3.4M tokens, $5.20 (estimated; pi 3 sessions, claude-code no files, codex 0 sessions; other tools not counted)`. It estimates the item's active time, tokens and cost from the agent tools' session files; never write or adjust the figures yourself. If the script is absent or prints `Spent: not measured`, follow the project’s close-out rules for that case; if they say nothing, omit the line. Why: your dashboard shows what each item cost, and a guessed figure is worse than none.

## Report

Report, per item: steps landed with commits, the item finished or parked (with its question and where it was filed), any step deferred, and any bounded replanning attempt (independent plan-review result, active/draft hold reason, next action, and remaining blocked items).

For the [original set accounting](SKILL.md#driver-owned-landing), run `python3 .bc-agent/scripts/work_index.py --json --no-history` and read each item's `name`, `folder`, `state` and `header.blocked_by`. Folder `done` is landed; an open item's `progress` and `steps` show its landed steps; `waits_on` lists only local waits; include [live blocker check](#live-blocker-check) results even for empty arrays and paused active claims alongside any landed steps; `header.held_by` and `replanning` show a hold. An item still in work-ready with no open blocker and no `Held by:` was never claimed: not reached if the run stopped early, otherwise unaccounted.
