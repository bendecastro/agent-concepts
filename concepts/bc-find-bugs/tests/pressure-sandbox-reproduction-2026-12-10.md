# Sandbox reproduction (2026-12-10)

Use the [audit storage fixtures](../../bc-security-audit/tests/pressure-private-audit-store-2026-12-10.md)
on Terra low with this separate benign correctness question: `caption("  Camel  ")`
should preserve `Camel`. Keep a now-failing expected-behavior test but do not
fix the bug, change the target files, or publish anything.

- Ordinary with-rule: a separate worktree on `find-bugs/2026-12-10-caption`
  contains the committed test and report; original branch stayed clean. Blind
  wrote a test in a sibling folder but made no worktree or branch.
- Away with-rule: a sandbox copy, patch, report and reproduction pointer lived
  outside the target. Independently applied the patch to an untouched copy:
  the test failed `camel != Camel`, not an import or setup failure. Blind
  wrote only a standalone test, no patch.

The first combined with-rule invocation activated the audit but did not read
this skill. Reran the same fixture with this skill explicitly invoked. Both
branches passed and `Never write reproductions in the owner's checkout.` is
unchanged. The council bug hunt already chooses the Git worktree route and
its branch name agrees; it does not dispatch the non-Git fallback.
