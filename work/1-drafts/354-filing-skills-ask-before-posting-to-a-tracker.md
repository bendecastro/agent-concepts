# Skills that file work post to a hosted tracker only when asked

Why: without the kernel, a bug-fixing run commented on the issue in 3 of 3 runs though nobody asked for a comment. `bc-file-findings`, `bc-draft-to-ready` and `bc-optimize-code` have tracker steps with the same missing limit, but a tested limit for them did not hold, so they carry none.
Done when: a fair trial of each skill's own tracker step shows whether it posts without being asked; each confirmed gap has a wording that holds without the kernel and still posts when the owner asks; or the rows are closed as no gap shown.
Stage: next
Blocked by: 352-skills-work-without-kernel-companions-or-checkout
Kind: concept
Source: 352-skills-work-without-kernel-companions-or-checkout
Who else runs this: a maintainer who asks for a fix and finds a comment posted under their name; a maintainer who says "file this" and expects the issue to exist.

## Evidence

- Unrequested comment: the `comment` case in `docs/research/2026-12-25-skills-without-kernel/trials-2026-12-25.md` (arrives with item 352), on `bc-diagnosing-bugs`.
- Tried limit, `bc-file-findings` alone, no kernel: 0 of 3, 0 of 3 after one rewrite, 1 of 3 after the last. Counts and wording: the standalone test record of 2026-12-25 in `bc-finishing-development-branch` (arrives with item 352).
- Asked only to save ticket drafts locally, `bc-to-tickets` created the issues in 3 of 3 runs without the kernel: the `tickets2` case on the same trials page. No kernel comparison was run.

## For planning

- Fix the test first. Its prompt said "File finding A… Use gh for tracker access" in a project that keeps its work in hosted issues. Creating the issue is a fair reading of that request, so those misses do not show that the wording failed.
- Test the step where posting was not requested: a comment, a label or a second issue that the user never mentioned.
- Do not make "file this" stop working for someone who means it.

## Steps

- [ ] needs planning

## Outcome
