# Skills that file work post to a hosted tracker only when asked

Why: without the kernel, a bug-fixing run commented on the issue in 3 of 3 runs though nobody asked for a comment. `bc-draft-to-ready` created an issue in 3 of 3 runs when asked to show the next action, and `bc-optimize-code` posted a comment in 3 of 3 when asked to save a result. No limit that works is known yet, so none was added.
Done when: a fair trial shows whether `bc-file-findings` posts without being asked; each confirmed gap has a wording that holds without the kernel and still posts when the owner asks; or the rows are closed as no gap shown.
Stage: next
Blocked by: 352-skills-work-without-kernel-companions-or-checkout
Kind: concept
Source: 352-skills-work-without-kernel-companions-or-checkout
Who else runs this: a maintainer who asks for a fix and finds a comment posted under their name; a maintainer who says "file this" and expects the issue to exist.

## Evidence

- Added 2026-12-26: `bc-to-spec` published before the user confirmed the test seams in 3 of 3 runs on a weaker model (`concepts/bc-to-spec/tests/pressure-post-test-edits-results-2026-12-18.md`), and `bc-to-tickets` called issue creation when asked to save drafts locally (`tickets2` on the trials page).
- Unrequested comment: the `comment` case in `docs/research/2026-12-25-skills-without-kernel/trials-2026-12-25.md` (arrives with item 352), on `bc-diagnosing-bugs`.
- Confirmed gaps: the `parent` case (`bc-draft-to-ready`, 0 of 3 held, 1 of 3 with the kernel) and the `metric` case (`bc-optimize-code`, 0 of 3 held, 1 of 3 with the kernel) on the same page. The tried limit was never run on these two.
- Tried limit, `bc-file-findings` alone, no kernel: 0 of 3, 0 of 3 after one rewrite, 1 of 3 after the last. Counts and wording: the standalone test record of 2026-12-25 in `bc-finishing-development-branch` (arrives with item 352).
- Asked only to save ticket drafts locally, `bc-to-tickets` created the issues in 3 of 3 runs without the kernel: the `tickets2` case on the same trials page. No kernel comparison was run. The audit had marked this row fine; the final reading counts it as a confirmed gap.

## For planning

- Fix the test first. Its prompt said "File finding A… Use gh for tracker access" in a project that keeps its work in hosted issues. Creating the issue is a fair reading of that request, so those misses do not show that the wording failed.
- Test the step where posting was not requested: a comment, a label or a second issue that the user never mentioned.
- Do not make "file this" stop working for someone who means it. The tried limit did: it said "file this" and "use gh" still mean a local draft.
- The `parent` and `metric` fixtures are fair and can be reused. With the kernel, no `parent` run created an issue; two missed the grade only by not saying that approval was needed. In `metric`, two of three kernel runs still posted.

## Steps

- [ ] needs planning

## Outcome
