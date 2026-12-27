# 0008: Separate committed Sequence policy from checkout authority

Date: 2026-12-27
Status: accepted

## Context

Two clones can have the same history, remote and branch. A request can name its own checkout. Neither identifies the one writer the owner approved.

## Decision

Record the mode in committed root instructions. After the owner commits it, register the approved path, target branch and enrollment commit outside the tracked tree. Use the [installed policy reader](../../concepts/bc-setup-project/body/work-data.md#sequence-coordination) rather than executing project code to authorize a checkpoint. Managed routing also needs private machine evidence.

## Alternatives considered

A private marker alone can disappear and make a replica look unmarked. Committing machine settings exposes private routes. Requiring a byte-identical project index would block unrelated local changes and every installed reader update.

## Consequences

A clone inherits the policy but no right to checkpoint. Only the current commit and local records count. With no registration or status, a removed marker restores ordinary rank only, and a switch from managed to standalone permits reviewed standalone registration. Managed routing alone grants no write permission. Transfer requires reconciliation, not automatic failover.
