# Clear the stale-test hits the new freshness check reports

Why: Item 269 made `scripts/release_check.py` fail when a concept's body changed after its `tested:` date and no dated results or reading-check file covers the change. It reported 21 current hits; `bc-tdd` and `bc-triage` are cleared by items 274 and 285 in the same drain, leaving 19. The release the owner asked for (2026-12-18) cannot pass until they are cleared.
Done when: `python3 scripts/release_check.py --no-personal-terms` reports no stale-test problem, each cleared concept has one dated reading-check file that names the body commits since its tested date and why they need no pressure test (or the item records which need one and parks only those), and the two Minor findings from 269's review are fixed with tests.
Stage: next
Rounds: 1 blocking reviews, 0 replans
Built by: pi · anthropic/claude-opus-5-5:low
Reviewed by: pi · anthropic/claude-opus-5-5:medium
Blocked by: nothing
Kind: chore
Source: 269 closeout (landed locally at 7451b7bf) (drain 2026-12-18); driver decision recorded in the run manifest
Planned: bc-plan-to-pipeline 2026-12-18
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5 (drain driver)
Plan review: none: mechanical records of already-landed edits; the drain's diff review checks each claim against git history
State model: none, dated Markdown records and a regex fix; no stored state or events
Weight: a release blocked by 19 records → one reading-check file per concept, no new rule

## Requirements

1. For each concept below, list the commits that touched `concepts/<name>/body/` after its `tested:` date (`git log --since=<tested> --format='%as %h %s' -- concepts/<name>/body`) and read each diff. When every change is mechanical (a rename, a link or path update, a glossary pointer, an alias, a removed reference to a retired tool, or a wording change that adds no rule branch), write `concepts/<name>/tests/reading-check-post-test-edits-2026-12-18.md` naming each commit and why it adds no rule branch, set `tested: 2026-12-18`, and append `; 2026-12-18 reading check: post-test edits are mechanical (tests/reading-check-post-test-edits-2026-12-18.md)` to `test_status`.
   Concepts: bc-audit-performance, bc-brainstorming, bc-council-challenge-plan, bc-council-find-bugs, bc-diagnosing-bugs, bc-domain-modeling, bc-explain-visually, bc-finishing-development-branch, bc-handoff, bc-obsidian-bases, bc-obsidian-markdown, bc-plain-language, bc-subagent-driven-development, bc-swarm, bc-teach, bc-to-spec, bc-to-tickets, bc-wiki-maintain, herdr.
2. When a commit adds or changes a rule branch, look for an existing dated results file in any concept's `tests/` or in the commit's own work item that tested that rule; if one exists, the reading-check file cites it. If none exists, do not invent a pass: list the concept and commit in the handoff as needing a pressure test, and leave that concept's status unchanged.
3. Fix 269's review Minor findings in `scripts/body_freshness.py`: (a) when the `HEAD` lookup fails and `<root>/.git` exists, report a history lookup error instead of treating the tree as non-Git (a missing `git` executable is also a lookup error, not a crash); (b) anchor the filename date so `results-2026-01-050.md` does not count. Each gets a test in `scripts/tests/test_body_freshness.py`, watched failing first.

## Steps

- [x] Write the records and fix the two findings. Blocked by: nothing. Stories: 1–3.
  Done when the reading-check files and status updates exist; `python3 scripts/lint.py --write-status` then `python3 scripts/lint.py` report 0 ERROR; `python3 -m pytest scripts/tests/test_body_freshness.py scripts/tests/test_release_check.py` passes; `python3 scripts/release_check.py --no-personal-terms` lists no stale-test problem except concepts still being changed by other items in the drain (name them) and those listed under requirement 2; `.bc-agent/log.md` has one entry.
  Out of scope: pressure tests, changing body text, changing the freshness rule.
  Review: changes requested by bc-drain-reviewer (combined, round 1) 2026-12-18; driver applied the bookkeeping fixes
  Review: approved by bc-drain-reviewer (combined, round 2) 2026-12-18

## Schedule: no slow steps

## Outcome

Done 2026-12-18. 11 concepts cleared by reading checks; 8 with new rule branches handed to item 288; body_freshness HEAD-lookup and date-boundary fixes.
