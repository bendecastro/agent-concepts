# Flag concept bodies changed after their tested date

Why: The 0.16.7 audit found six rule changes committed after their concepts' `tested:` dates with no held result; clearing them cost most of a drain. The 0.6.0 and 0.11.0 audits found the same. `scripts/lint.py` checks only `tested: never`/`not-run`.
Done when: `scripts/lint.py` warns, and `scripts/release_check.py` fails, when a concept's `body/` has a commit later than its `tested:` date and no results file dated on or after it exists; each branch has a test that was watched failing; per-run cost stays under a second.
Stage: next
Blocked by: nothing
Kind: tests
Source: self-improve, private reflection report 2026-12-15-agent-concepts-drain-release.md (proposal 1), the owner's pick 2026-12-15
Planned: bc-plan-to-pipeline 2026-12-15
Dependencies: none new
Planned by: pi · openai-codex/gpt-6.3-astra
Plan review: pending
State model: none, a stateless check over one checkout's git history
Weight: a miss that held three release audits (0.6.0, 0.11.0, 0.16.7) → one shared predicate with two thin callers; no new rule for agents to follow
Changes UI: lint names stale concepts in warnings; release check reports them as errors.

## Requirements

1. As a concept author, I want a warning naming the concept, body date and tested date while I can still supply evidence, without turning routine lint red.
2. As a releaser, I want the same finding to stop a release even when personal-term checks are disabled, so missing evidence cannot slip through CI.

Agent judgment (2026-12-15): compare calendar dates in one checkout snapshot, not mtimes. For each concept with a valid dated `tested:`, take the last commit touching its body tree (Git committer short date). Only a strictly later day is stale, and only if that concept lacks a dated result on or after the **body** date. Follow lint's results convention: Markdown under its tests tree with “results” in the path below tests and an ISO date in the filename, including rerun suffixes and dated files in results directories. Undated files, invalid dates, scenarios and other concepts' results cannot clear it. This is a freshness signal, not proof a test passed.

Keep existing never/not-run, malformed status and deployment checks. No commit for a new body means no comparison; allow non-Git fixtures. Distinguish history lookup errors in a checkout from empty history: diagnose them, warning in lint and blocking release. Report the current-tree findings for audit rather than grandfathering them.

## Steps

- [ ] Surface the same stale body in lint and release checks. Blocked by: nothing. Stories: 1–2.
  Done when both entry points use one rule, lint stays nonblocking for this warning alone and release exits nonzero with or without a tag and with or without the personal-term scan. Watch tests fail first for each branch. Use dated temporary Git commits and a comparison table crossing earlier/equal/later body and result dates plus absent, unrelated, nested and malformed evidence, unchanged body after unrelated commits, missing history and lookup failure. Record added wall time on this corpus (under one second per invocation) and any existing hits.
  Out of scope: changing frontmatter or results, judging test content, replacing the release audit, and detecting same-day or uncommitted changes.

## Notes

One predicate and two thin callers fit together. `scripts/lint.py` already calls version checks; keep the freshness check out of that path to avoid recursion or double reporting. `scripts/release_check.py` currently imports lint only for the optional scan.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Independent diff review (1–3 min) | 1 | Check both severities and boundary cases | Compatible tooling changes | Inspect timing and existing hits |
| Integrated gate (about 7 min locally) | 1 | Verify the changed lint on the integrated tree | Same batch after targeted tests | Prepare audit notes |

## Outcome
