# Deliver a Build from a confirmed line

Read this only when `bc-continue-work-sequence` hands you a pinned Build, or when you resume the run of one. Ordinary drains skip it and keep their own order and parallelism. Where this page and the rest of the drain differ, this page wins. Everything else still applies: claims, review, bounded replanning, gates, checkout protection, caps and publishing.

## Take only these names, in this order

Before the first claim, record in the manifest the request ID, run ID, step ID and every assigned name in the step's order, including names that wait. That list is the original requested ready set. Entry has already settled order and scope: don't move the names in the rank, and take no other item, issue or idea. Never build something a name waits for if it isn't on the list.

**Always work on the first unresolved name.** Finish its claim, build, review and landing before you claim, audit or build the next. A name is resolved once it is done, or once all its steps have landed and the [landed copy is proved](SKILL.md#release-an-exact-landed-copy). Landed is enough to go on to an independent name. It never clears a `Blocked by:`.

Just before each name is claimed or continued, have the continuation run `resume`, and compare its answer with the recorded order. `outstanding`, `recover` and `waiting` are groups, not an order: if the first unresolved name isn't in `outstanding` or `recover`, stop, even when a later name is ready. Why: the owner agreed to an order, and a drain that skips ahead has changed it. The one exception is the owner's yes, asked for by the continuation, that names a prerequisite listed after the name waiting for it: build and close out that prerequisite, then return to the order.

**A name that waits for an earlier one on the list** needs that name closed, not just landed. Run the final gate, closeout and any authorized publication for what has landed, release the run, then go on in the **same** run with the same manifest, request ID, review counts and caps. On a managed checkout `start` it again from `idle`. Whatever others committed while it was idle is ordinary work, not a peer save: check that it leaves the assigned names and your landed work intact, then start from the current tip. This is the one reason to close out in the middle of a list.

An edit to later steps of the line changes nothing here: finish the pinned names. Review the edit before the next step.

## Share one gate

Names in this pin that don't wait for each other share one final gate, one closeout and one authorized publication. Run them once, after the last name lands or when the line stops. Why: a gate per name costs time and proves nothing more about the tree you publish.

- **Never share across steps.** A later Build, even the very next step, is its own delivery and starts only after this pin is completed. So does anything behind a task or a break.
- **Landed is not closed.** If a name needs an earlier one released or approved, not just built, it waits for that as well, under the rule above for a name that waits.
- **A landed name keeps its claim and stays Active.** `resume` lists it under `recover` until it closes. That is not work to do again. Before you claim the next name, on recovery and at a stop, check it against the manifest: its landing record, reviewed diff and landed-copy proof, with that commit (or its recorded replacement after a replay) still in the target's history. If anything disagrees, stop and reconcile; don't rebuild it. Report it as landed and waiting for the gate, never as done.

## When the first name can't go on

A wait, hold, owner question, deferral, failed check, competing claim or unknown effect stops the line there. Don't skip to another name. Do all of this now, in this order. Why: a saved stop alone leaves the claim and the checkout held by a run that has stopped.

1. Keep the work: finish the recovery bundle or evidence the drain asks for.
2. **If you hold the name, save the stop first**, while its `Held by:` line still stands and the checkout is in this run's `safe`: have the continuation save `blocked`, or `decision` for a missing answer. That is before you remove `Held by:`, add `Replanning:` or `Waiting on owner:`, move the item, or enter the final gate. A name you never claimed has no holder: save the stop from its pin.
3. Then commit the deferral, hold or parking. Record in the manifest the name, the reason, the exact holder line, that commit, the bundle and what would let it continue.
4. Gate and close out names that landed earlier. Release the claims, then the run.

**`Replanning:` that an agent decides is not the end of the run.** Do step 2, then keep the claim and the run open and go through the drain's [bounded replanning](SKILL.md#bounded-replanning). Once the approved revision is committed, call `resume` and go on with the same name; meanwhile start no other. Steps 3 and 4 apply only if it ends in a hold.

Too late for step 2, or the save is refused: report the stop in chat only and keep the pin. Never put a holder line back just to save a stop.

Report every assigned name with the drain's accounting lines. Names behind the stop are **not reached**; name the member that stopped the line.

## Recover an interrupted delivery

Only the original run continues it, under [resume.md](resume.md). Match request, run, step and names in its manifest with the pin, and the holder with the item, or find the documented release. No match, or another holder: chat only, keep the pin, change nothing.

| Interrupted | Go on |
| --- | --- |
| Before the claim | Prove that no claim or work began, then claim the first unresolved name. |
| After a claim, no work yet | Keep the claim and go on with it. Don't free it for others. |
| Active, or in review | `resume` must return the name in `recover`. Continue at the recorded phase. |
| After landing | Prove the landed copy. Never rebuild it. |
| After closeout, before the checkpoint | Verify the closeout and release, then `complete` the pin once, or go on to the next name. |

## A stopped member returns

A deferral or hold leaves the item in work-active without `Held by:`, and the run released. Nobody else may take it. On an explicit request to continue, and once `Replanning:`, `Waiting on owner:` and the obstacle are gone:

1. Match the item with the recorded stop: name, removed holder line, commit and claim release. A missing record, another holder or uncertain absence: chat only, keep the pin.
2. Go on under the same run and request IDs with the same manifest. On a managed checkout `inspect`, then `start` from `idle`. If status still names this run, don't `start`: `recover` first if its driver died, then go on in its own `safe`. If the drain's rules don't allow the return there, finish and release that run first.
3. If the claim used a remote ref, take it again before the holder. A lost race stops the return.
4. Commit only the new `Held by:` line and the regenerated index. On a managed checkout: `protect` with `phase:mutation`, commit, `record`, `reopen`. If the driver dies in between, `recover` the run and finish this step.
5. Only now call `resume`. It must return the name in `recover`. Restore the bundle and continue at the first step that hasn't landed. Landed steps, review counts and caps stand.

A stopped member that was parked and planned again is in work-ready: `resume` returns it as `outstanding`, and this same run claims it normally.
