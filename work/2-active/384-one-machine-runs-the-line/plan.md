# Restrict the line to one machine and protect a running drain

Why: A second checkout can look authoritative, and a rank commit, line save or progress write can invalidate the exact tree a drain must check.
Done when: Installed readers agree on the only writer; managed drains protect each required tip through recovery and admit verified writes between landings. Standalone projects need no private settings.
Stage: now
Blocked by: bc-agent-dashboard:273-pick-the-new-look
Kind: architecture
Source: bc-council-create-plan
Changes UI: Setup offers coordination explicitly; agents name the authoritative machine or the paused run and remedy.
Planned: bc-draft-to-ready 2026-12-27
Dependencies: none new
Plan driver: pi · anthropic/claude-opus-5-6
Planned by: pi · openai-codex/gpt-6.3-astra:high
Weight: survive missing local state and interrupted Git writes → one committed mode, private routing and drain-owned local status, not a distributed lease
Plan review: approved 2026-12-27 by re-reviewer (pi · openai-codex/gpt-6.3-astra:medium), second check, after a reviewer (pi · anthropic/claude-opus-5-6:high); all findings closed
Who else runs this: a standalone library uses main-checkout checks without a dashboard; an unmarked documentation site with no line keeps ordinary rank and needs no status.
Rounds: 3 blocking reviews, 0 replans
Replanning: earlier enrollment must be found from repository content, whatever the checkout's shape or settings — decides: agent
Build driver: pi · anthropic/claude-opus-5-6
Built by: pi · openai-codex/gpt-6.3-astra:medium
Reviewed by: pi · anthropic/claude-opus-5-6:high
Held by: pi 01a2b7cd since 2026-12-27 15:44 UTC

## Steps

- [x] **Review the state model.** Blocked by: nothing. Stories 1–5. Have an independent reviewer other than the planner challenge [both tables](requirements.md#state-model), including transfer, mixed installs, driver commits and both crash windows.
  Done when: the reviewer approves states, events, orderings and recovery authority.
  Out of scope: implementation or substituting plan review.
  Review: approved by bc-drain-reviewer 2026-12-27
  Gate: pass no code gate needed at c026f2e1 2026-12-27

- [x] **Prove the checkout protocol on samples.** Blocked by: Review the state model. Stories 1–5. Run the [bounded probes](requirements.md#testing-decisions) first. Record the manifest event map, actual wait/liveness evidence, shared lock operation and order, routing and refusal vectors, and clean-tip result.
  Done when: each host has a reproducible supported path or named correction and disabled capability; the later steps have actual race and dirty-progress evidence to work from.
  Out of scope: live enrollment, changing an owner's settings, dashboard implementation.
  Review: changes requested by bc-drain-reviewer (Spec) 2026-12-27
  Review: approved by bc-drain-reviewer (Standards) 2026-12-27
  Review: approved by bc-drain-reviewer (Standards) 2026-12-27
  Review: approved by bc-drain-reviewer (Spec) 2026-12-27
  Gate: pass sample probe on Linux and macOS, lint and index check at 011ccc19 2026-12-27

- [ ] **Resolve one writer from committed policy.** Blocked by: Review the state model, Prove the checkout protocol on samples. Stories 1, 2. Implement the authorized setup/migration and installed generic policy reader through entry, drain, continuation and direct checkpoint paths. Ship synthetic settings and policy vectors. Keep managed writes and runs off until initialized and proved.
  Done when: fresh and migrated fixtures pass the authority table, including an independently verified standalone checkpoint, managed replica, contradictory copies, uncommitted marker and missing binding. No private data in public output.
  Out of scope: automatic enrollment, failover or treating settings as a lock.
  Review: changes requested by bc-drain-reviewer (Spec) 2026-12-27
  Review: changes requested by bc-drain-reviewer (Standards) 2026-12-27
  Review: changes requested by bc-drain-reviewer (Spec) 2026-12-27
  Review: changes requested by bc-drain-reviewer (Standards) 2026-12-27

- [ ] **Protect and reopen the checkout.** Blocked by: Review the state model, Prove the checkout protocol on samples, Resolve one writer from committed policy. Stories 2–4. Implement locked initialization, driver transitions and the cooperating writer contract in [Requirements](requirements.md), including non-landing commits. Exercise with rank and line peers on disposable checkouts.
  Done when: an outside commit while idle needs no status update; the first landed-copy proof reopens saves, intervening commits advance only expected tip and the next landing reconciles them. Immediate, early and final gates protect the right tips. Missing status never opens writes.
  Out of scope: a second manifest, blanket batch-long pause, dashboard UI or automatic retries.

- [ ] **Recover without relaxing the gate.** Blocked by: Review the state model, Prove the checkout protocol on samples, Resolve one writer from committed policy, Protect and reopen the checkout. Stories 3–5. Wire recovery and the proved exact-tip checkpoint path into the owning workflow. Run the failure, pressure and installation matrix and publish the shared contract with the change.
  Done when: both platforms demonstrate crash exclusion and verified release or explicit refusal. A real named fixture passes from checkpoint through clean closeout on the proved path; otherwise affected delivery stays disabled with the blocking evidence. Report every unproved combination, never as supported.
  Out of scope: new release rights, automatic lock breaking, moving existing work or enabling a shared deployment with old writers.

## Notes

This changes its own drain. Exercise isolated installed copies, not the live driver. Coordinate shared setup, continuation and drain edits with entry and break work. Supply the policy check independently of whether new discovery callers have landed; wire those callers on integration. The owner's dashboard consumes the contract later, not a prerequisite for testing it. Recheck the registered header dependency before pickup.

## Replan notes

### 2026-12-27

Request `20261227T154415Z-line`, revision A. Original approved source: this item at `d9ec89b3` (plan review approved 2026-12-27); baseline: the unchanged setup, entry and drain at that commit. Binding: the state model's "Never fall back to standalone, unmarked or omitted-key default", "contrary prior enrollment" pauses affected writes and runs, and "Ordinary rank unchanged" for a verified unmarked project. Steps 1 and 2 stay valid. The policy step is built but not landed (candidate `refs/bc-drain/384-policy-candidate-4`).

Trigger: two blocking reviews in a row of "Resolve one writer from committed policy", both axes each time, on repository shapes the model never named.

- First review: a marker dropped or added inside a merge, or hidden by Git attributes, was not found, so a formerly managed project could register a standalone writer. Unmarked projects opened through a link, in a subfolder, on a detached HEAD, without commits or without Git lost ordinary rank with nothing against them. Required: the first is refused, the second keeps rank.
- Second review: accepting subfolders opened a new path. With `core.worktree` pointing at a parent folder, or in a subfolder of a managed repository, the committed marker at the top of the repository is never read and the answer is `setup` with rank. Required: read only. `log.diffMerges=off` still hides a marker added inside a merge. The refusal for a repository without commits but with leftover checkout evidence had no test.

Not a Level 3 candidate: the reader writes nothing.

DECISION: agent choice — stop deriving enrollment from Git's diffs and from the folder's shape. (1) Enrollment belongs to the repository. Find it by files: the nearest `.git` above the real project path. If Git reports another top level, the checkout is redirected and only reading is allowed. (2) Evidence is content: the text of the instructions file at the top of that repository, and of the project folder's own when it is a subfolder, in HEAD and in every commit reachable from it, read as blobs without diffs, attributes or log settings. (3) Everything else about the checkout (link, linked worktree, subfolder, detached or other branch, shallow, alternates) can only take away line authority, never rank, and never add anything. (4) An uncommitted change (settings, attributes, working files, environment) may only lower what is allowed; authorized registration is the one exception. A shallow history that cannot show the past keeps rank as today. Discriminating check: one generated test crosses checkout shape, where the marker was committed, how it went away and uncommitted influences, and judges each result from what the fixture did, not from the reader: ever enrolled never gives `setup` or a contrary registration; never enrolled and not redirected always keeps rank; no uncommitted influence raises permission. 2026-12-27.

Owner offer, filed as a question while the replan proceeds: read only the current committed setting and drop the search for earlier enrollment. That removes the hidden-merge, attributes and log-setting findings and the two registration refusals, not the redirect or subfolder ones.

Expected change: the affected state-model rows, the step's Done when, and the generated test in Testing Decisions. Nothing else.

Dispatch 1: planner, revision A, input the commit that adds this note.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Independent review (1–3 min each) | 5 initial | Model and four step results | Review both writers per transition | Inspect unaffected fixtures |
| Disposable trials (unknown) | 2 passes per platform | Probe then integrated race/recovery | Include named delivery and clean gate in each | Grade completed platform traces |
| Pressure (under 3 min 23 s for five dry runs) | 12 initial | Six blind/new pairs | Freeze per scenario | Check synthetic vector portability |
| Local full gate (about 7 min) | 1 | Integration tree | Share compatible changes | Prepare rollout evidence |

## Outcome

### Checkout samples, 2026-12-27

[Probe results and rerun](../../../concepts/bc-ready-to-done/tests/sequence-coordination-probes.md): Linux and macOS both support nonblocking exclusive `flock(2)` on persistent `<git-common-dir>/bc-drain/write.lock`, then the v1 sibling for one line operation. Pin identity; never replace the lock or pass its descriptor. Replace and sync `write-status.json` beside it under lock. The current direct helper wrote through `final`; keep managed operation disabled pending coordinated upgrades and retest. With pinned progress only, the index check passed but a clean gate failed. Use the proved detached exact commit for checks only, comparing authoritative bytes, index and HEAD before and after. No proof means no delivery.

**Driver event map.** References are in `concepts/bc-ready-to-done/body/`: W = `source-work-items.md`, D = `SKILL.md`. Each target change below starts protected before mutation. Record old/new HEAD and result in the original manifest and advance expected tip under lock. Return to `safe` only with verified ownership, reconciled baseline and no check pending on this tip. A failure or unexplained difference stays protected for recovery.

| Event and evidence | Phase before → during → after; proof to reopen |
| --- | --- |
| Start and baseline (D:97–101 “starting commit and tree SHA”) | idle → safe after excluding outstanding work, recording run, branch, tip, manifest and next check-in. Isolated baseline, builders and reviews do not mutate target. |
| Claim or resume (W:37,49 “committed `git mv`”, “Held by:”) | safe → mutation → safe after claim, holder and index commit verified. Track remote claim separately. |
| Replan dispatch notes, approved revision, promotion or restored wait (W:66–71,138 “commit the approved plan revision locally”) | safe → mutation → safe per target commit after plan evidence, blockers, original claim, placement and index match. Isolated planning itself stays safe. |
| Review-only tick, split, deferral, park or hold (W:77,85,98,122–128 “deferring commit”) | safe → mutation → safe after verdict, step records, location and retained claim agree. These and the preceding bookkeeping commits are not landings. |
| Landing (D:213–217,244 “exact landed copy checks”, “a normal outcome”) | safe → landing → safe after reviewed hash, landed commit, HEAD and copy disposition. A recorded `keep:` with verified landing suffices. For an immediate check go directly to early or final. |
| Intervening saves, next landing or premature end (D:217 “last landed commit recorded in the manifest”) | safe stays safe; saves advance only expected tip. Verify every intervening commit and record new baseline; renew affected review/checks. Reconcile before early termination, never gate an unrecorded tip. |
| Early or final gate (D:217–221 “checked commit and tree SHA”) | landing or safe → early → safe only on recorded pass with work continuing. Final → closeout only on pass and original-set accounting; failed or stopped runs stay protected. |
| Repair after a failed final gate (D:219 “rerun the failed gate on the corrected tree”) | final → landing → final without reopening. Validate the fix, review independently, land and prove the copy, then rerun the gate. If the fix cannot land, stop protected. |
| Closeout and publication (W:146 “commit the closeout records”; D:221 “publication tip”) | final → closeout → publication or local release. Verify blockers, permitted records, index and clean checks on the new tip. Keep authorization, push result and any release preparation protected. |
| Replay with work left (D:227 “continue on the replayed tip”) | safe → mutation → safe after proof if no check is pending. For both replay paths include verified owner rank and line commits in order, record old/new pairs and compare reviewed diffs. Omitting owner commits lost edits in the probe. |
| Replay after rejected push (D:227 “the old gate does not count”) | publication → mutation → final without reopening. Apply the same replay proof, regate, refresh closeout and recheck authorization before retrying. |
| Claim release (W:146 “after publication”; D:284 “local closeout is complete”) | publication or local closeout → release → idle only after accounting for all claims and verifying tip. With no pending landing, safe → release → idle after the same accounting. |

**Wait evidence.** D:101 records “checkout and log paths, completion marker and result”; D:169 sends completion notification “to the driver”. The sampled manifest recorded a baseline attempt with marker and later result, and a builder launch with job ID and deadline, not a periodic heartbeat. A deadline alone is not a driver check-in. Record the actual watch window; `states()` kept a matching live wait safe but refused after missed check-in, lost job or manifest, or contradictory ownership. Neither PID nor age clears protection.
