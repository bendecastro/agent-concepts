# Compare Sol low and medium through review

Why: Low was faster on five small assignments but had similar estimated total cost. No corrective round was measured.
Done when: matched historical assignments compare first submissions, withheld checks, blind independent review, one correction if needed, time and estimated total cost. Report limits and recommend when to use each effort.
Stage: next
Blocked by: nothing
Kind: research
Source: owner follow-up to the [first comparison](250-plans-fix-the-deal-not-the-route/builders.md)
Dependencies: none new
Planned: 2026-12-12
Plan review: none: isolated measurement, no production or routing changes.

## Steps

- [x] **Prepare six paired historical tasks.** Blocked by: nothing. Done when base snapshots, requests, later tests and scoring are frozen and checked against historical code. Out of scope: live project edits.
- [x] **Run and grade the pairs.** Blocked by: Prepare six paired historical tasks. Done when both efforts receive identical tasks, reviewers cannot see effort, and corrections and incomplete cases are counted. Out of scope: concurrent runs.
- [x] **Compare cost to approval.** Blocked by: Run and grade the pairs. Done when per-task quality, time, usage and limits support a recommendation. Out of scope: changing defaults.

## Outcome

[Matched results](../../../docs/research/2026-12-12-sol-builder-results.md): three first-pass approvals apiece. After one correction, three low and four medium approvals. Replayed reported defects against both efforts. Recommend low for bounded changes with clear checks, not a general switch. No routing changes.

Spent: 1h 25m active, 18.6M tokens, $10.75 (estimated; pi 21 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
