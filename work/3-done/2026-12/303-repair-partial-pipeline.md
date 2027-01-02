# Repair partially scaffolded pipelines

Source: owner
Blocked by: nothing
Why: A working index without a role table stopped a work-item drain.
Done when: Cover the missing mapping with a safe scaffold repair, regression test and actionable drain diagnostic.

## Steps

- [x] Cover the missing mapping with a safe scaffold repair, regression test and actionable drain diagnostic.

  Review: approved by independent reviewer 2026-12-20 (5bd21f01)
  Gate: pass scripts/gate at 5bd21f01 2026-12-20 (1235 passed, 5 skipped, 190 subtests passed)

## Outcome

Added --repair-work-layout and the exact missing-table diagnostic. Verified dry run, creation and repeat no-op in an existing project. No publish or release in this repair; fresh-install release validation remains separate.
