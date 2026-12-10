# Drain leaves landed builder worktrees behind

Why: in the 0.15.0 stranger end-to-end test the drain landed both reviewed changes correctly, but left both builder worktrees in place. The builder never commits; the driver applies the reviewed uncommitted diff to the target branch and commits it there. The worktree then holds the same change, still uncommitted, and has no commits that an ancestor or patch-equivalence proof (`SKILL.md` "Before releasing an integrated worktree or branch, prove its commits are in `HEAD`") can match, so a careful driver keeps it as dirty work. Every drain leaks one worktree per landed unit; on a long drain that is the storage leak the rule exists to stop.
Done when: after a step lands, the driver can prove the builder worktree holds nothing beyond the landed change and removes it (and its branch) without force, recording the proof in the manifest; a worktree with any change beyond the landed diff is still kept and reported.
Stage: next
Blocked by: nothing
Kind: bug
Source: stranger end-to-end on 0.15.0, 2026-12-10 (release audit `docs/research/2026-12-10-release-audit-0.15.0.md`, Stall)
Planned: not yet
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5:medium
Who else runs this: any project drained by `bc-pipeline-to-done` with worktree builders, in any harness; a long drain on a small disk hits it first.

## Notes

- Evidence: run folder `2026-12-10-build-015/stranger-0.15.0` (private): the driver applied `review-packet/item-001/round-1/diff.patch` and the round-2 gate-fix patch to the main checkout; its final reply says the two worktrees "retain the reviewed, uncommitted diffs; I left them in place rather than discard dirty work".
- Options to weigh at planning: (a) the driver commits the reviewed diff in the worktree first and lands that commit (cherry-pick), so the existing ancestor or patch-equivalence proof applies; (b) a diff-hash proof: the worktree's diff against its base equals the landed `diff_sha256`, then the worktree is reset and removed. (a) keeps one proof form and fits the kernel's "never `--force`" removal rule; check it against the builder contract "never commits" (the builder still doesn't; the driver does).
- Touches `bc-pipeline-to-done` landing and release text, and possibly `bc-safe-runs` worktree removal; items 217 and 218 also edit `bc-pipeline-to-done`, so serialise with them.

## Steps

- [ ] Plan with `bc-plan-to-pipeline`.

## Outcome

<Filled when the item is finished or dropped.>
