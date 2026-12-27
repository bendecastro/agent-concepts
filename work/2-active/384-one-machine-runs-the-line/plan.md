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
Held by: pi 01a2b7cd since 2026-12-27 15:44 UTC

## Steps

- [x] **Review the state model.** Blocked by: nothing. Stories 1–5. Have an independent reviewer other than the planner challenge [both tables](requirements.md#state-model), including transfer, mixed installs, driver commits and both crash windows.
  Done when: the reviewer approves states, events, orderings and recovery authority.
  Out of scope: implementation or substituting plan review.
  Review: approved by bc-drain-reviewer 2026-12-27
  Gate: pass no code gate needed at c026f2e1 2026-12-27

- [ ] **Prove the checkout protocol on samples.** Blocked by: Review the state model. Stories 1–5. Run the [bounded probes](requirements.md#testing-decisions) first. Record the manifest event map, actual wait/liveness evidence, shared lock operation and order, routing and refusal vectors, and clean-tip result.
  Done when: each host has a reproducible supported path or named correction and disabled capability; the later steps have actual race and dirty-progress evidence to work from.
  Out of scope: live enrollment, changing an owner's settings, dashboard implementation.

- [ ] **Resolve one writer from committed policy.** Blocked by: Review the state model, Prove the checkout protocol on samples. Stories 1, 2. Implement the authorized setup/migration and installed generic policy reader through entry, drain, continuation and direct checkpoint paths. Ship synthetic settings and policy vectors. Keep managed writes and runs off until initialized and proved.
  Done when: fresh and migrated fixtures pass the authority table, including an independently verified standalone checkpoint, managed replica, contradictory copies, uncommitted marker and missing binding. No private data in public output.
  Out of scope: automatic enrollment, failover or treating settings as a lock.

- [ ] **Protect and reopen the checkout.** Blocked by: Review the state model, Prove the checkout protocol on samples, Resolve one writer from committed policy. Stories 2–4. Implement locked initialization, driver transitions and the cooperating writer contract in [Requirements](requirements.md), including non-landing commits. Exercise with rank and line peers on disposable checkouts.
  Done when: an outside commit while idle needs no status update; the first landed-copy proof reopens saves, intervening commits advance only expected tip and the next landing reconciles them. Immediate, early and final gates protect the right tips. Missing status never opens writes.
  Out of scope: a second manifest, blanket batch-long pause, dashboard UI or automatic retries.

- [ ] **Recover without relaxing the gate.** Blocked by: Review the state model, Prove the checkout protocol on samples, Resolve one writer from committed policy, Protect and reopen the checkout. Stories 3–5. Wire recovery and the proved exact-tip checkpoint path into the owning workflow. Run the failure, pressure and installation matrix and publish the shared contract with the change.
  Done when: both platforms demonstrate crash exclusion and verified release or explicit refusal. A real named fixture passes from checkpoint through clean closeout on the proved path; otherwise affected delivery stays disabled with the blocking evidence. Report every unproved combination, never as supported.
  Out of scope: new release rights, automatic lock breaking, moving existing work or enabling a shared deployment with old writers.

## Notes

This changes its own drain. Exercise isolated installed copies, not the live driver. Coordinate shared setup, continuation and drain edits with entry and break work. Supply the policy check independently of whether new discovery callers have landed; wire those callers on integration. The owner's dashboard consumes the contract later, not a prerequisite for testing it. Recheck the registered header dependency before pickup.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Independent review (1–3 min each) | 5 initial | Model and four step results | Review both writers per transition | Inspect unaffected fixtures |
| Disposable trials (unknown) | 2 passes per platform | Probe then integrated race/recovery | Include named delivery and clean gate in each | Grade completed platform traces |
| Pressure (under 3 min 23 s for five dry runs) | 12 initial | Six blind/new pairs | Freeze per scenario | Check synthetic vector portability |
| Local full gate (about 7 min) | 1 | Integration tree | Share compatible changes | Prepare rollout evidence |

## Outcome
