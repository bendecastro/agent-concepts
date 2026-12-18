# Reading check: batch gate at the last landed commit (2026-12-18)

Source: work item `290-gate-on-clean-expected-commit` (v0.17.0 private-versus-public comparison).

Rule: [SKILL.md § Driver-owned landing](../body/SKILL.md#driver-owned-landing), Per batch: the default full gate runs "on the combined clean local target tree after the last change, with `HEAD` at the last landed commit recorded in the manifest, and before any target-branch push."

Moment: starting the batch-end full gate. The general stop sentence (clean `git status --porcelain`, `HEAD` is the commit you will land) lives once in `bc-durable-subagents`' [integrated-tree-gate.md](../../bc-durable-subagents/body/integrated-tree-gate.md), which the drain already loads; this sentence adds only the drain's expected commit, so the two texts do not repeat (lint's repeated-text check passes).

Why mechanical: one fixed check (compare `HEAD` with the last landed commit in the manifest) at one named moment, with nothing to weigh. This meets the one-sentence mechanical rule bar in [AGENTS.md](../../../AGENTS.md), Test operation.

Result: pass. The same paragraph still records "the exact command, result and checked commit and tree SHA together in the manifest" for every attempt, keeps "default to one full project gate at batch end" and "before any target-branch push", and the `Gate:` line format in `bc-setup-project` is unchanged.
