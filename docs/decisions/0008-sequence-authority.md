# 0008: Separate committed Sequence policy from checkout authority

Date: 2026-12-27
Status: accepted

## Context

Two clones can have the same history, remote and branch. A request can name its own checkout. Neither identifies the one writer the owner approved.

## Decision

Record the mode in committed root instructions. After the owner commits it, register the approved path, target branch and enrollment commit outside the tracked tree. Use the [installed policy reader](../../concepts/bc-setup-project/body/work-data.md#sequence-coordination) rather than executing project code to authorize a checkpoint. Managed routing also needs private machine evidence.

Keep the [checkout lock](../../concepts/bc-setup-project/body/work-data.md#managed-checkout) separate from the replaceable status. Use short transactions around changes, not a drain-long lock. Only the driver changes phase; a verified between-landing save advances the expected tip without renewing the driver. Store evidence in the existing manifest. Append a verified successor rather than starting a new history: claims and landing obligations survive the process that acquired them. Recover the recorded phase, never infer a pass from an unlocked checkout.

Compute each replay from the unique merge base with the new target. A saved start tip can omit an unpushed rank change or cease to be an ancestor after the first replay. Verify regenerated indexes separately so a table conflict cannot hide a lost edit. Use the latest replay target and actual claim additions to distinguish imported holders from this run's obligations. A replay during work can reopen after proof; a rejected publication invalidates the old gate.

## Alternatives considered

Locking the status inode loses exclusion on replacement. Holding the checkout lock for a whole gate would lose the refusal on process death and block useful work between landings. A private marker alone can disappear and make a replica look unmarked. Committing machine settings exposes private routes. Requiring a byte-identical project index would block unrelated local changes and every installed reader update.

## Consequences

A clone inherits the policy but no right to checkpoint. Only the current commit and local records count. With no registration or status, a removed marker restores ordinary rank only, and a switch from managed to standalone permits reviewed standalone registration. Managed routing alone grants no write permission. Transfer requires reconciliation, not automatic failover. [Journal trials](../../concepts/bc-ready-to-done/tests/pressure-checkout-recovery.md) did not prove that the only difference from a gated copy was progress. The [progress exception](../../concepts/bc-setup-project/body/work-data.md#managed-checkout) therefore checks the raw line bytes against a separate durable receipt. Other paths use normal Git cleanliness: comparing every blob to its working file would reject valid checkouts with line-ending conversion or submodules. Putting progress in status would let a checkpoint replace driver evidence.
