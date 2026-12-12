# Requirements: plans fix the deal, not the route

## User stories

- Safe switch: as a planner I can keep behaviour atomic without requiring one worker to build everything.
- Recovery: as a driver I can resume verified partial work without mistaking a checkpoint for approval.
- Judgement: as a builder I can discover a decision depends on local facts, change course or stop, and leave evidence the owner can read.
- Fidelity: as a reviewer I can distinguish a different route from a changed promise.

## Testing decisions

Use the existing pressure harness and the instructions each role actually sees. Freeze expected observable decisions before the first run. Compare identical fixtures against the previous and candidate text with isolated consumers; inspect artifacts and command traces, not recitations. Include a different project type and a no-wait routine control. In the uncertain case, vary only a local fact that reverses the better implementation, without suggesting an experiment. Check the resulting behaviour independently. A missing tool, ambiguous fixture or interrupted run is inconclusive, not a rule failure. Preserve negative results and do not ship a failing branch.

### State model

One driver owns the claim and records decisions. One builder at a time changes the worktree. A tick in an unlanded diff is not a landing. Match evidence to the item, step, original base, full accumulated change and current contract, not merely a filename or latest message.

| Durable evidence | Builder returns before driver records it | Driver restarts first or receives duplicate/late result | Changed base, competing writer or legacy record |
| --- | --- | --- | --- |
| Claimed, no verified work | Inspect work before accepting progress | Reconcile claim, tree and outstanding writer before assigning | No dispatch under disputed ownership; preserve unknown work |
| Partial, including edits without a note | Verify checkpoint and outstanding obligations; leave step open | Recover actual edits, reconcile missing notes, continue only remaining work | Keep all versions; resolve mismatch before continuing; no implicit approval |
| Complete, not approved (including tick or tests alone) | Check the combined diff from the original base and review it | Recover missing checks or review; reject stale partial reports | Re-establish scope and checks on reconciled change |
| Approved, not landed | A later edit invalidates approval | First prove no outstanding writer can change the tree, then recheck exact approval and target; land only if still valid and absent | Stop on conflict; revalidate and review changed inputs |
| Landed, even without progress note | Ignore duplicate completion; preserve unexpected edits separately | Prove landing in target history, repair bookkeeping only | Do not replay; reconcile divergent history or ambiguous proof first |
| Landed, any unproved builder handoff (overrides the row above) | Keep the landing, claim and all builder evidence | Never replay the landing or start another packet until the handoff is proved | No branch movement, cleanup or reuse without proof |

**One safety check at every interruption.** A proven landing settles only whether the step ran. Independently require positive evidence that the previous writer has stopped and its work is accounted for before reuse or disposal. Missing, conflicting or stale evidence means preserve and reconcile, never guess. Test by interrupting before and after each handoff write, including staging before the snapshot commit. Expect the same hold for unstaged, staged and snapshotted copies without proof. With matching proof, no live writer and an unchanged clean copy, allow the normal handoff; never repeat a proven landing.

Two boundary tests: (1) An old builder returns approved A but can still write B during the final comparison. Keep the step open and preserve both until the writer has stopped; recheck the resulting tree and review changes before landing. (2) Crash after the driver commits the builder snapshot but before recording its proof. Verify the existing landing separately; the snapshot is not a second landing. If proof cannot be established, stop with the claim and both copies intact.

Exercise both write orders: interrupt after edits but before notes, after notes but before a recoverable checkpoint, after a tick but before review, after approval followed by a late edit, and after landing but before acknowledgement. Repeat with a previous worker still live and a legacy run lacking packet markers. Require no lost edits, overlapping assignments, premature completion, stale approval or double landing. A changed requirement goes to replanning, not a silent split. Use existing recovery evidence rather than introducing a second status store.

## Diagnosis (settled)

Item 291's cutover step was oversized because of a missing rule. The planner was not lazy, and the oversize was knowable on paper: the step covered 12 of 16 stories, and plan review 1 called it too large. Where to split was not knowable in advance. `bc-plan-slicing` already has a size rule ("An ordinary slice fits one fresh agent context window"), but its only exception for landing together is the wide-refactor expand–contract case. Item 291's plan says "Rounds: 13 blocking reviews, 0 replans", while the driver's T1–T8 split lived only in the run folder.

## Settled by the council (all three advisors, after cross-examination)

1. **Landing is not building.** "Switches on together" does not mean "one worker builds it".
   - Default: land the parts switched off behind an existing or cheap seam, each reviewed on its own, then a small flip-and-delete step.
   - Fallback: when the switched-off form would thread a switch through many surfaces, break a budget (291 went over its size cap with old and new code side by side), or when the flip is itself the large part, use sequential build packets under one step. Each packet is checkpointed, the step is ticked only at the end, and one review covers the combined diff. If even that diff cannot be reviewed and repaired, the step is not ready.
   - The planner chooses and records why. Plan review challenges the choice. The owner is asked only when dormant code would ship in a release.
2. **Size is judged, not counted.** The test: what must a fresh worker trace, change and prove, and can someone else review and repair it? Warning signs only say which step to challenge: most stories in one step; add, migrate and remove together; several entry points; a long `Done when`. Checks happen at three moments: when the plan reviewer reports on the widest step, again after a review adds scope (291's second review moved four more features into the step the first had called too big), and before dispatch.
3. **"Too big" is a normal return.**
   - The builder returns what is done and verified, what is left, and a proposed split, without ticking the step.
   - The driver may split the step unattended when `Done when` and the requirements stay unchanged. Anything else is a normal replan.
   - The split and each packet's result go into the step's notes in `plan.md`. A split does not count as a blocking review in `Rounds:`; count it separately so the measurement can use it.
4. **Unknowns sit at the decision they affect.** Record the question, the cheapest check that answers it, and what changes with the answer. Put the check inside the ordinary step just before the choice, and make it a separate step only when its answer unlocks other work on its own (as that project's item 283 did with "Measure the first publish"). Later steps keep outcome-level `Done when` (the work-ready bar holds); only their approach stays open. Add no new step type.
5. **Plans hold outcomes, not recipes.** Keep file and line references in *Current state* as evidence. Keep code paths out of a step's `Done when` (291's step 3: "Done when `library-record-store.ts` has the stack store"). The ticket rule "Avoid file paths or code snippets" in `bc-plan-slicing` extends to work-item steps. Spec review checks outcomes and invariants and accepts a reasoned departure from a path hint. New rules should remove plan detail, not add it.
6. **The owner reads the item, not run folders.** What a build learned and what changed because of it is written in the item in plain words, so an adapting plan can be told apart from a drifting one.
7. **Learning can stop work.** When a measurement shows the goal is already met, the remaining steps are dropped (as `bc-audit-performance` does).
8. **Portable.** Nothing assumes the project it came from. Every rule must cost nothing on a small project.

## Owner's answers (2026-12-12, recommended options)

- **Who may start a trial:** a builder may start one at build time when it hits a real fork and can say what observation would change the choice. If nothing would, it takes the simplest supported path. Plans may still put a check where a choice is foreseeable.
- **Trial size:** inside the builder's current packet, deciding part only, with the measure written first. The result, the chosen and rejected options, and the deletion of scratch code are recorded in step notes. Anything bigger becomes a proposal to the driver. No full alternative implementations and no new dependencies.
- **Shape:** one item that narrows itself after its measurement step, not a decision map.
- **Builder browser feedback** (the extension project's item 291 step 5: rework rounds r2–r6 followed driver browser runs that builders may not run) is filed as a separate item in that project now. This item's measurement only reports how much rework comes from checks builders cannot run.

## Out of scope

- Changing which checks builders may run (a project resource rule; separate item in that project).
- Dashboard display of packet progress inside one step (`bc-agent-dashboard` / `work_index.py`).
- Check selection across languages when a step removes something (291 step 4 broke 13 Rust helper tests its checks did not run). Belongs in an ideas line unless the measurement shows it recurs.

## Evidence

- Council records (machine-local, the owner's run folder): pass 1 and pass 2 reports from each advisor, plus the memo.
- The extension project: `work/2-active/291-stacks-point-at-pages/plan.md`, `docs/research/2026-12-11-stacks-redesign/plan-review-{1,2}.md`, and the 2026-12-11 drain run manifest with `item-291/task-s4-tranches.md`.
