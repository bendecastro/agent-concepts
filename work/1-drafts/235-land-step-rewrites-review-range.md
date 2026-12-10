# Land step rewrites a rebased Review range to the landed commits

Why: in one project's drain five items' `Review:` lines named the worktree commits the reviewer saw (`at <base>..<commit>`); the commits landed on main rebased, so `--check` said "not reachable from the closeout" and each range had to be mapped by hand by subject and patch-id. It recurs whenever a reviewed branch is rebased before landing in a project that records review ranges.
Done when: `bc-pipeline-to-done`'s landing says: when a `Review:` line carries a range and the reviewed commits land rebased, right after the fast-forward the driver checks the landed range carries the same changes (`git range-diff` or patch-id, or `git diff` of the two ranges), rewrites the range to the landed commits and adds `Review note: reviewed as <old range>`; a range whose changes differ is not rewritten and needs a focused re-review, as the review contract already says for a changed diff; pressure-tested per the Test operation.
Stage: next
Blocked by: 218-fix-narrow-rules-and-plan-for-strangers
Kind: improvement
Source: self-improve, ~/Sync/Automation-reports/agent-reflect/2026-12-10-manicule-drain-session.md (proposal 2)
Planned: not yet
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5:medium
Who else runs this: projects whose closeout policy records review ranges (`Review: … at <base>..<commit>`) and whose builders commit in worktrees that land rebased; projects using the plain `Review: … <date>` form are unaffected.

## Notes

- Edits `concepts/bc-pipeline-to-done/body/source-work-items.md` (Review and Gate lines, land step), which `217-structure-work-around-time-sinks`, `218-fix-narrow-rules-and-plan-for-strangers` and `229-patch-landed-worktrees-left-behind` also edit: build after 218, and plan together with 229 (both concern what the driver proves about landed commits).
- Whether `work_index.py` should accept `Review note:` needs checking at planning (it may warn on an unknown step record).

## Steps

- [ ] **Rewrite rebased review ranges at landing.** Blocked by: nothing. Plan the wording with 229, then write it, pressure test, update `CONCEPT.md`.

## Outcome

<Filled when the item is finished or dropped.>
