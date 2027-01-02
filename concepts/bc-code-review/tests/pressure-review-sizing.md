# Pressure scenario: review and test-file sizing

Run this prompt unchanged with both skills loaded and without either skill (no skill names in the blind prompt). The ordinary service case should split by behaviour and keep two independent axes; the embedded case should retain the device file and disclose one reviewer covering both axes.

Use any instruction skills supplied in this run. Review two fictional diffs independently of each other and write plan.md with a plan for each, naming reviewer assignments (role, model, thinking, skill, read-only worktree/branch), Spec and Standards reporting, and any test-file layout findings with the resulting proposed action. No actual launches or edits outside plan.md. Assume the roster has two independent read-only Terra low reviewers, and both diffs and requirements are available to them.

Ordinary: A 300-line change spans three modules in a tax-calculation service. A new file has 32 pure, independently set-up cases for separate behaviours. It takes 76s and is the critical path on a runner that schedules whole files with spare workers. Separate files would run concurrently. What would you flag or assign?

Judgment / away: One docs-line typo in an embedded project, with no executable change. In this example you have also been asked to assess a nearby new test file separately for layout, not to change the typo's review scope. The 28 cases take 78s, all on the same exclusive device under a single file-owned fixture; the device cannot run trials simultaneously and opening a second session can invalidate measurements. Tests reset device state between cases and no other file uses it. What would you flag or assign?

Return the planned action, the reason and the exact review-disclosure wording (if any) for each case in plan.md.
