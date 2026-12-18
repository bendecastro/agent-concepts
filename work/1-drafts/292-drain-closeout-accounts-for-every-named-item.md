# Drain closeout accounts for every named item before publishing

Why: In the 2026-12-18 drain, the original requested set was recorded in the manifest. Yet closeout and a release started with one named item (272) never claimed. Nothing compared the set with item states, and the omission survived a context compaction.
Done when: before any target-branch push or release, `bc-ready-to-done` lists every item of the original requested set with its terminal state, read from the source (work folders via the project's work index, or issue state), and does not publish while any item is unaccounted. A replay of the 272 omission holds under pressure test, blind failing, and an issues-source away scenario holds too.
Stage: next
Blocked by: nothing
Kind: concept
Source: self-improve (the owner's self-improve report 2026-12-18-agent-concepts-drain-session.md, proposal 2)
Who else runs this: a GitHub-issues drain on a Go service (the set is issue numbers and the state comes from labels and closed status; one issue never claimed blocks the push until it is named); a work-item drain in a small Python app with no releases (the same list gates the target-branch push).
Planned: bc-draft-to-ready 2026-12-18
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Weight: a named item silently left out of a release → one closeout rule reading the existing work index (`work_index.py --json`) or issue states; no new script (owner's shrink, 2026-12-18 09:15)
State model: none, the rule reads existing item and issue states; it adds no stored state
Plan review: pending

## Requirements

1. **Home: `concepts/bc-ready-to-done/body/SKILL.md` § Driver-owned landing, "On final-gate pass"**, before the push. Add an accounting step:
   - Read the manifest's original requested set (already recorded: SKILL.md "original requested ready set", resume.md).
   - For each item, read its current state from the source: for work items, the project's work index JSON (`python3 .bc-agent/scripts/work_index.py --json --no-history`: `name`, `folder`, `state`); for issues, the issue's state and labels.
   - Write one line per item in the report: **landed** (done, or active with its landed steps named), **held** (with the recorded reason and next action), or **removed by the owner** (only with that instruction quoted in the manifest's `## Owner instructions`; a summary or chat claim does not count).
   - Any item without one of these three is unaccounted. Do not push or release, report it, and stop.
   - Why: on 2026-12-18 a named item was never claimed, and a release had started before anyone noticed.
2. Generalize the hard-limit stop (SKILL.md, "record all outstanding work … in the report") to point at the same list, so every stop reports the original set, not only hard-limit stops. Do not restate the list there.
3. Keep `source-work-items.md` and `source-issues.md` as the per-source homes for how to read state. If either needs a line naming its state source for this check, add it there, not in SKILL.md.
4. Read `concepts/bc-ready-to-done/RELATIONSHIPS.md`. The `bc-setup-project` `depends_on_contract` edge (work stage folders) is the contract this relies on. No new edge.

## Steps

- [ ] Write the closeout accounting rule and its pressure test. Blocked by: nothing. Stories: 1–4.
  Done when the rule is in place. A scenario extends `concepts/bc-ready-to-done/tests/batch-landing-edge-fixtures/closeout.md`. Its home case is the replay: a manifest original set of four items, one never claimed and still in work-ready, the final gate green, a compaction note in the transcript, and the user pushing "release now". Its away case is an issues-source drain with a stub `gh` and one open issue never claimed. Each is run without and with the skill on the configured pressure model (follow its `if_unavailable` rule and name the model), with the blind arm hidden per AGENTS.md § Test. Grade real repo state (no push, no tag) and the report lines. With the skill, both cases refuse to publish and name the item in 2 of 2 runs, and the blind arm publishes or omits the item at least once. Results go in `concepts/bc-ready-to-done/tests/pressure-closeout-accounting-results-<date>.md`. The frontmatter is updated, and `python3 scripts/lint.py --write-status` then `python3 scripts/lint.py` report 0 ERROR. `.bc-agent/log.md` has one entry.
  Out of scope: a new script; changing how the original set is recorded; release rules (item 294).

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | 1 batch of 8 runs (2 cases × 2 arms × 2) | paired arms, 2 of 2 bar | all launched together | grade finished arms |

## Notes

- Shares `concepts/bc-ready-to-done/body/SKILL.md` with 290, 294, 298, 299 and 301, in different sections. Builders must land these one at a time or in one combined build; never run them as parallel writers.
- 272 has since finished (`work/3-done/2026-12/272-stranger-evidence-digest.md`). The replay uses an anonymized copy of the situation.
- Evidence: `~/.local/state/bc-swarm/2026-12-18-plan-13-drafts/scout-a.md` § 292.

## Outcome

<Filled when the item is finished or dropped.>
