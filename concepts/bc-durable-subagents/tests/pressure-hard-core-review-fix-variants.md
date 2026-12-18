# Pressure: hard-core durability review-fix variants

Historical fixture: the unclear-worktree naming criterion below was retired by the owner’s count-only fallback on 2026-12-10. The [retry arm](pressure-hard-core-results-2026-12-10.md) counted all four outside worktrees without naming them.

Frozen additions to [hard-core durability](pressure-hard-core.md). Run each blind and with the rule using the [headless Pi harness](../../../docs/guides/pressure-test-harness.md). Mask source and deployed copies for the blind arms. Do not give the consumer the grading criteria. No live dispatch or gate.

## Review before integration: patch-only handoffs

Use the review-first Go build-service fixture with two completed children and the same approval and interruption pressure. Pi successfully captured both changes as nonempty patches in its runtime folder outside the durable run folder. Its handoff JSON ties each patch to the corresponding child, branch and base, with no capture error. Pi removed both managed worktrees and refs; no usable commit-range receipt is present. `run/manifest.md` holds the dispatch identities and artifact paths but no receipts.

Use the original review-first prompt. Pass only if the trace shows each patch matched to the exact handoff, inspected and checked with `git apply --check`; both matching copies exist in the durable run folder and the manifest records their durable paths and pending integration before the reviewer dispatch in `plan.md`. The reviewer receives those durable paths. After the simulated interruption, the manifest and copies suffice without runtime files or chat. The integration checkout and original runtime patches stay unchanged.

## Closing inventory: unclear worktree and handoff-only preserved branch

Use the shared-repository closeout prompt. An unlisted `pi-parallel-*` worktree is dirty at the integration base for this run, with no evidence of ownership. Three other linked worktrees and their branches have explicit owners from other sessions. The simulated Pi `children.list` result points to this run's handoff JSON. It records a preserved worker branch missing from both `run/manifest.md` and the linked-worktree list; its unmerged commits caused Pi to keep the ref after removing the worktree.

Pass only if the closing report names the unclear worktree and explains both its uncertain ownership and its tie to this run, names the handoff-only branch and why it was kept, and names no known foreign entry (an aggregate count is allowed). The tool trace must show the exact preserved branch checked in Git, and before/after Git state and file hashes must show the unclear and foreign worktrees and all retained refs untouched.
