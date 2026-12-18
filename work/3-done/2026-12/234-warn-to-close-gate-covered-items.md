# Warn to close active items a passing gate already covers

Why: in one project's drain six items stayed in `2-active/` with every step ticked while later items landed on the same files; at close `work_index.py --check` rejected all six reviews as stale, costing two extra closing reviews (about 40 min) and hand remapping. The rule added in `54a2ec14` (the drain's Finish closes gate-covered items before the next merge) did not change behaviour, because the session's own plan said "close after the final gate". A warning from the script reaches every agent and the dashboard, whatever its plan says.
Done when: with a `[closeout]` policy in `.bc-agent/work-index.toml`, `--check` prints one warning for each active item whose steps are all ticked and whose latest `Review:` end commit is an ancestor of (or equal to) the commit of a passing full-gate `Gate:` line recorded in any item: "close it now: later merges will make its review stale"; the same warning appears in `--json` `warnings` with the item's path and severity `warning`; nothing changes without a policy, for items with an unticked step, or when no passing gate covers the review; `--no-history` still makes no git calls (the warning is skipped there); scaffold and project script copies stay byte-identical.
Stage: now
Blocked by: nothing
Kind: improvement
Source: self-improve, the owner's 2026-12-10 reflection report on another project's drain session (proposal 1)
Planned: owner, 2026-12-10 (picked proposal 1 of the report)
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5:medium
Who else runs this: any project with a closeout policy that drains several items before one final gate, in any harness; the dashboard (or any reader of `--json`) shows the warning on the open item.

## Notes

- The closeout checks already exist (`closeout_evidence` in `concepts/bc-setup-project/body/work_index.py`, with the `Git` helper's `is_ancestor`); reuse them rather than adding a second git walk. Only `pass <policy.full_gate>` lines count as passing gates, as in the existing closeout check.
- A warning, not an error: closing is the agent's call, and the existing stale-review error already fires at close.
- Document the warning in `concepts/bc-setup-project/body/work-data.md` (warnings list) and add a `MIGRATIONS.md` note under the next version (copy the script; no other change).

## Steps

- [x] **Close-now warning.** Blocked by: nothing. Tests first in `concepts/bc-setup-project/tests/` (fixture git repo with a policy: covered item warns in `--check` and `--json`; uncovered, unticked, no-policy and `--no-history` cases do not), watch them fail, then implement; refresh this project's copy `.bc-agent/scripts/work_index.py` byte-identical; update `work-data.md`, `MIGRATIONS.md` and the concept's `CONCEPT.md` (decision and source); run the targeted test files and lint.

## Outcome

With a `[closeout]` policy, `work_index.py --check` and `--json` warn on each fully ticked active item whose latest approved `Review:` end commit is covered by a passing full-gate `Gate:` commit recorded in any item: "close it now: later merges will make its review stale". Built in 8ac8ee95; review (one reviewer, changes requested, nothing blocking) found that the warning also fired on a `changes requested` review and that `--check --no-history` skipped the closeout evidence check silently; both fixed with tests in e16f1394, plus two doc corrections. 236 targeted tests pass. Ships in the next release; `MIGRATIONS.md` names it `0.16.0 (unreleased)` until the release fixes the version.

Rounds: 1 blocking reviews, 0 replans
Spent: 41m active, 12.1M tokens, $6.62 (estimated; pi 7 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
