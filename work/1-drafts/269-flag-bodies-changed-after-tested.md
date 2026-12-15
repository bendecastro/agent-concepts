# Flag concept bodies changed after their tested date

Why: The 0.16.7 audit found six rule changes committed after their concepts' `tested:` dates with no held result; clearing them cost most of a drain. The 0.6.0 and 0.11.0 audits found the same. `scripts/lint.py` checks only `tested: never`/`not-run`.
Done when: `scripts/lint.py` warns, and `scripts/release_check.py` fails, when a concept's `body/` has a commit later than its `tested:` date and no results file dated on or after it exists; each branch has a test that was watched failing; per-run cost stays under a second.
Stage: next
Blocked by: nothing
Kind: tests
Source: self-improve, private reflection report ~/Sync/Automation-reports/agent-reflect/2026-12-15-agent-concepts-drain-release.md (proposal 1), the owner's pick 2026-12-15

## Steps

- [ ] Add the stale-tested check to lint and the release check, with tests.

## Outcome
