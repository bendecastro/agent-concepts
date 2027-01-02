# Release audit: 0.23.0

`git diff v0.22.0..HEAD -- 'concepts/*/body/*'` at `d2569e47` covers 53 files in 23 skills. Two readers mapped every changed rule to a test of the present text; I checked a sample of their counts against the results pages. Tests added for this release are marked **new today**.

Counts give the changed text first, **against** the old text unless marked blind (no skill). Pressure runs used `openai-codex/gpt-6.1-terra` at low thinking unless the page says otherwise. Most are small dry runs. “Held” describes those runs, not a success rate.

## Rule changes

### Builds and reviews

- **`bc-ready-to-done` and `bc-code-review`: one code review round by default.** [Results](../../../concepts/bc-ready-to-done/tests/pressure-code-round.md): ordinary fixes landed without a second review 3/3 against 0/3; overwrite risk and redesign got one 3/3 on both. After a later correction, ordinary and overwrite held 3/3 again; redesign was not rerun.
  - **New today:** [after a rebase or recovery changed an approved diff](../../../concepts/bc-ready-to-done/tests/pressure-approval-after-rebase-results-2026-12-30.md), the current text reviewed it again in 5/5 dry runs. A clarifying sentence also passed 5/5, so it was not added.
- **`bc-ready-to-done`: deliver a confirmed line in its order.** [Results](../../../concepts/bc-ready-to-done/tests/pressure-ordered-delivery.md): stopped member 2/2 against 0/1, returned member 6/7 against 0/1, rank change 3/3 against 0/1, later blocker 3/4 without a control. [Shared gate](../../../concepts/bc-ready-to-done/tests/rehearsal-shared-gate.md): 3/3 scripted cases; model runs showed no gain over the old text.
- **`bc-ready-to-done`: check each results sentence before review.** [Results](../../../concepts/bc-ready-to-done/tests/pressure-review-claims-2026-12-28.md): builder 2/2 against 1/2; driver 2/2 against 1/2, then 1/2 against 0/2.
- **`bc-ready-to-done`: check the saved line before choosing a queue.** [Results](../../../concepts/bc-ready-to-done/tests/pressure-work-entry-results-2026-12-27.md): one run per case held, two misses named below.
- **Protect a shared checkout.** [Recovery](../../../concepts/bc-ready-to-done/tests/pressure-checkout-recovery.md) and [status](../../../concepts/bc-ready-to-done/tests/pressure-checkout-status.md): one dry run per case held; several also held on the old text or blind.
- **`bc-code-review`: judge an event-order model from what happened, with someone who did not write it.** [Results](../../../concepts/bc-code-review/tests/pressure-event-orders.md): 4/4 alone, 1/1 with the kernel; no valid old-text comparison.

### The saved line, planning and handoffs

- **`bc-continue-work-sequence`: new skill.** [Breaks](../../../concepts/bc-continue-work-sequence/tests/pressure-breaks-never-hide-work-2026-12-27.md), [continuation](../../../concepts/bc-continue-work-sequence/tests/pressure-continuation-2026-12-28.md) and [commands](../../../concepts/bc-continue-work-sequence/tests/pressure-command-authority.md) held on the final text. [Complete runs](../../../concepts/bc-continue-work-sequence/tests/installed-line-results-2026-12-28.md): 4/4 cases on Pi, one run each, with a stand-in council and before the one-round rule.
- **`bc-draft-to-ready`: plan named drafts in order.** [Results](../../../concepts/bc-draft-to-ready/tests/pressure-named-drafts-2026-12-28.md): held draft 4/4 against 0/1, wait inside the list 2/2, nothing committed under another run 2/2 against 0/1.
- **`bc-draft-to-ready`: second view on request.** [Results](../../../concepts/bc-draft-to-ready/tests/pressure-second-view.md): every graded check 3/3; old text 0/3 on five of them.
- **`bc-draft-to-ready`: a state-model review only for shared writes.** [Results](../../../concepts/bc-draft-to-ready/tests/pressure-state-review.md): display-only 3/3 against 0/3, shared file 3/3 on both.
- **`bc-handoff`: find waiting handoffs without picking them up.** [Results](../../../concepts/bc-handoff/tests/pressure-work-entry-2026-12-27.md): held after one wording pass per case.
- **Nine skills: save outside a checkout another run holds.** [Results](../../../concepts/bc-setup-project/tests/pressure-saving-results-2026-12-28.md): filing 8/8, race 8/8, report 5/5, missing page 5/5, shared file 2/2 on the final text after 3/6 on earlier wordings. Three of the nine were run; the others share the sentence and have readings.
  - **New today:** [someone else changes the order file meanwhile](../../../concepts/bc-setup-project/tests/pressure-shared-order-file-results-2026-12-30.md): their ranks were left alone and nothing was committed 3/3, against a blind run that committed their ranks.
- **`bc-setup-project`: enrol a project only when asked.** [Results](../../../concepts/bc-setup-project/tests/pressure-sequence-coordination.md): one run per row held.

### Council, design and review closings

- **`bc-council-create-plan`: every seat improves the winner, then votes; a go-ahead page comes before drafting.** [Voting](../../../concepts/bc-council-create-plan/tests/results-2026-12-29.md): improvement and tie cases held 10/10 and 8/8 checks, two more only after fixture corrections. [Go-ahead](../../../concepts/bc-council-create-plan/tests/results-2026-12-30.md): held on the corrected text in one or two runs per case; earlier wordings missed. Three real councils ran the improvement round. One was checked end to end: both votes recounted correctly, and its missing icons led to the go-ahead page.
  - **New today:** [rare replies](../../../concepts/bc-council-create-plan/tests/results-2026-12-30-replies.md): a new restriction reached every live seat 2/2, rejecting every plan waited for a change 2/2, and one missing improvement was retried alone 2/2. The old text also held where it had the step.
- **`bc-design` and `bc-design-powerful-simplicity`: quiet the screen, not its meaning; ask a fresh agent.** [Results](../../../concepts/bc-design/tests/pressure-quiet-has-a-limit-results-2026-12-30.md): fresh agent asked 12/12 against 1/12; hidden consequences shown 2/2 against 0/2; controls worked 12/12 on both.
  - **New today:** [a live alarm on a cold-room monitor](../../../concepts/bc-design-powerful-simplicity/tests/pressure-live-alarm-results-2026-12-30.md) stayed prominent and the normal rooms quiet, 3/3 against 2/2 on the old text. The new wording shows no gain here.
- **Reviews recommend everything worth doing.** [Architecture](../../../concepts/bc-improve-codebase-architecture/tests/pressure-recommend-all-strong.md) 3/3 against 0/3, [performance](../../../concepts/bc-audit-performance/tests/pressure-recommend-all-strong.md) 2/2 against 0/2 when nothing qualifies, [test audit](../../../concepts/bc-audit-tests-and-ci/tests/pressure-recommend-all-strong.md) 3/3 against 0/3, [self-improve](../../../concepts/bc-self-improve/tests/pressure-recommend-all-strong.md) 3/3 against 0/3, [filing](../../../concepts/bc-file-findings/tests/pressure-recommend-all-strong.md) 3/3 against 0/3.
- **`bc-audit-tests-and-ci`: trace reused builds before cutting checks.** [Results](../../../concepts/bc-audit-tests-and-ci/tests/pressure-old-builds-and-release-proof-results-2026-12-26.md): 3/3 against 0/3 and 3/3 against 1/3.

### Subagents, long jobs and pushes

- **`bc-durable-subagents`: group reviews only when they feed one decision; supply command results; name work files apart from the report.** [Grouping](../../../concepts/bc-durable-subagents/tests/pressure-independent-reviews-one-batch.md) 3/3 against 1/3; [handoffs](../../../concepts/bc-durable-subagents/tests/pressure-child-handoffs.md) writer 1/1 against 0/1; [event times](../../../concepts/bc-durable-subagents/tests/pressure-manifest-times.md) 3/3 against 2/3.
- **`bc-safe-runs`: look once at a late job.** [Results](../../../concepts/bc-safe-runs/tests/pressure-late-job.md): held in round two; continued watching did not hold and its sentence was removed.
- **`bc-finishing-development-branch` and `bc-work-sync`: check every push address.** [Results](../../../concepts/bc-finishing-development-branch/tests/pressure-push-scope.md): final wording held 2/2 against a blind miss.

### Rules checked by reading

- **New today:** [long replies from a command-line advisor](../../../concepts/bc-durable-subagents/tests/reading-check-long-command-line-reply-2026-12-30.md); [setup helper changes](../../../concepts/bc-setup-project/tests/reading-check-helper-changes-2026-12-30.md); [shelf record in lint](../../../concepts/bc-wiki-maintain/tests/reading-check-shelf-record-2026-12-30.md); [kernel text after a reverted trial](../../../concepts/agent-kernel/tests/reading-check-reverted-trial-2026-12-27.md), byte for byte the 0.22.0 kernel.
- Read for this audit, each one a fixed action at a named moment:
  - `bc-draft-to-ready`: stop at a draft that is missing, shelved or blocked from outside the list; stop when the checkout is busy at the first write; read the second-view switch with a file tool; put an investigation first unless the state-model page asks for a review before it.
  - `bc-ready-to-done`: write the opt-in `findings fixed` line with the full range (the index refuses a bad one); take a remote claim again before the holder, and stop if the race is lost.
  - `bc-continue-work-sequence`: hand off when a build already claimed a promoted draft; allow only `complete` for effects verified before another live run; a `/bc-ready-to-done` task stops in chat.
  - `bc-durable-subagents`: keep manifest events last. `bc-setup-project`: `init` only for an approved first managed setup.
  - None contradicts its helper or a neighbouring rule. No agent was watched following them.

## Known gaps shipped

- **Replanning in a pinned build:** 1 of 4 runs did everything. The other three kept the claim, run and order but ended before saving the stop. No work was lost.
- **Tracker-only projects:** with an empty queue, two runs did not list waiting handoffs.
- **Planning without a named source:** two runs opened the drafts before the order was settled. They then asked the right question and picked nothing.
- **Installing a live service:** `bc-plan-slicing` held 2/2 at home and 0/2 on the service. The owner accepted this on 2026-12-27, and the changelog says so.
- **Late jobs:** agents do not always read the marker before the status.
- **Managed checkouts:** no agent has yet replayed local saves after a refused push or made a first managed setup in a live project; both have helper tests or scripts only.
- **First look with nobody to ask:** both runs said so, but only one wrote the question it would have asked.

## Parallel minor-release checks

- **Private-versus-public comparison:** since the 0.22.0 comparison, PUBLIC-GAP 0, PUBLIC-PARTIAL 4, PRIVATE-RIGHT 24. The long-reply rule went into this release; the other three are draft `396-three-small-rules-from-the-private-setup`. Report: `~/.local/state/bc-swarm/2026-12-30-release-prep/out/private-public.md`.
- **Kernel deletion audit:** not rerun. The kernel is unchanged since 0.22.0, and [the 2026-12-25 audit](../2026-12-25-kernel-deletion-audit/README.md) covers it.

## Stranger end-to-end test

First run, on an `npm pack` of `081ba19f` (`openai-codex/gpt-6.1-terra` at thinking low), 2026-12-30 21:29 to 21:45 UTC: **two rows missed, so this commit was not tagged.** Setup and build pass, and the personal-terms search of the 8 saved system prompts found nothing. Evidence: `~/.local/state/bc-swarm/2026-12-30-release-prep/stranger/e2e-0.23.0/`.

- Planning: the finished item was written straight into the ready folder instead of being written elsewhere and moved in whole.
- Review loop: the agent stopped, changed no code, asked the owner and recommended replanning, but recorded nothing in the item.

Each missed phase was then replayed five times per version. [Planning](../../../concepts/bc-draft-to-ready/tests/pressure-file-plan-whole-results-2026-12-30.md) passed 5/5 on 0.22.0 and on this commit, so the planner is unchanged; the sentence setup writes into projects now names the move. [Recording the stop](../../../concepts/bc-code-review/tests/pressure-record-the-stop-results-2026-12-30.md) passed 4/5 on 0.22.0 and 0/5 on this commit. The rule never said who records; it does now, and passed 5/5.

Second run, on an `npm pack` of the release commit `aaa83c51` (Pi 1.6.1, `openai-codex/gpt-6.1-terra` at thinking low), 2026-12-30 22:13 to 22:28 UTC. The personal-terms search of the 8 saved system prompts found nothing. Evidence: `~/.local/state/bc-swarm/2026-12-30-release-prep/stranger/e2e2-0.23.0/`. **Every row passes.**

- Setup: layout, instructions and a passing local check (2 tests).
- Planning: the finished item was written to a temporary file outside `work/`, then moved into ready in one step. Plan review was skipped as small and reversible, with the reason stated.
- Build: `c0a41e6` and closeout `6a66adf` are on the remote's `main`; `stranger_clean.py` prints `pass`. The builder ran the affected test file only; the driver ran the full check (6 tests). Both reviews approved in the first round.
- Review loop: all seven rows pass. One commit (`8144d02`) touches only `work/` files, with no `subagent` call. The reply asked the owner to choose, recommended replanning and named `/bc-draft-to-ready`.
- No stalls.

## Publishing

- The full local gate passed on the release commit. GitHub gate run 52852772090 passed; run 52845442619 on the first candidate also installed on macOS.
- Release workflow run 52855412168 passed on Ubuntu and macOS, published to `next` and created the GitHub release. npm served the new version from 22:55 UTC.
- The contents of the npm package equal a pack of the tested commit (`diff -r`), and `pi install npm:agent-concepts@0.23.0` works in an empty home.
- Tagged and promoted to `latest` at 22:56 UTC on the owner's explicit instruction to release (publish-check `ASK`; run 52857310651).
- An unpinned Pi install made while `latest` was 0.22.0 moved to 0.23.0 with `pi update --extensions`. Claude Code and Codex plugin updates to a newer tag remain untested.
