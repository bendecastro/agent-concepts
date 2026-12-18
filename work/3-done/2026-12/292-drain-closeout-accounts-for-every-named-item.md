# Drain closeout accounts for every named item before publishing

Why: In the 2026-12-18 drain, the original requested set was recorded in the manifest. Yet closeout and a release started with one named item (272) never claimed. Nothing compared the set with item states, and the omission survived a context compaction.
Done when: in a work-item drain, before any target-branch push, release or local-only closeout, `bc-ready-to-done` lists every item of the original requested set with its state, read from the work folders the way the source page says, and does not publish or close out while any item is unaccounted. A replay of the 272 omission holds under a pressure test with blind failing, and a second work-item project with no release step holds too.
Stage: next
Rounds: 0 blocking reviews, 0 replans
Built by: pi · anthropic/claude-opus-5-5:medium
Reviewed by: pi · anthropic/claude-opus-5-5:medium
Blocked by: nothing
Kind: concept
Source: self-improve (the owner's self-improve report 2026-12-18-agent-concepts-drain-session.md, proposal 2)
Who else runs this: a work-item drain in a small Python app with no releases (the same list gates the target-branch push, and a still-blocked item counts as waiting, not missing); a GitHub-issues drain (out of scope, because issue drains record no original set; the rule does not fire there).
Planned: bc-draft-to-ready 2026-12-18
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Weight: a named item silently left out of a release → one closeout rule that reads the existing work index; no new script (owner's shrink, 2026-12-18 09:15)
State model: none, the rule reads existing item states; it adds no stored state
Plan review: reviewer · anthropic/claude-opus-5-5:medium, approve 2026-12-18 (round 3, targeted fix check)

## Requirements

1. **Home: `concepts/bc-ready-to-done/body/SKILL.md` § Driver-owned landing, "On final-gate pass"**, before any push, and before local closeout in local-only mode. This is for work-item drains only. Add an accounting step:
   - Read the manifest's original requested set (already recorded for work-item drains: SKILL.md "original requested ready set", resume.md).
   - Read each item's current state as the source page says.
   - Write one report line per item, as one of five:
     - **landed:** done, or active with its landed steps named;
     - **held:** with the recorded reason and next action (this includes an item sent back for bounded replanning, named with its `Replanning:` record);
     - **waiting:** still blocked, named with its unfinished blocker from `Blocked by:`;
     - **not reached:** the run stopped at `max-iters`, a session cap, an owner stop or a recurring failure before claiming it; named with that stop reason (an instruction to publish is not an owner stop);
     - **removed by the owner:** only with that instruction quoted in the manifest's `## Owner instructions`; a summary or chat claim does not count.
   - An item is unaccounted when it was eligible and left unclaimed while the run reports its queue as drained, or when it has none of these lines. Do not push, release or close out; report it and stop.
   - Why: on 2026-12-18 a named, unblocked item was never claimed, and a release had started before anyone noticed.
2. **How to read state:** this belongs in `concepts/bc-ready-to-done/body/source-work-items.md`, not SKILL.md. Run `python3 .bc-agent/scripts/work_index.py --json --no-history` and read each item's `name`, `folder`, `state` and `Blocked by:`.
3. **Every stop:** generalize the hard-limit stop (SKILL.md, "record all outstanding work … in the report") to point at the same list, so every stop reports the original set. Do not restate the list there.
4. **Relationships:** extend the reason of the `bc-ready-to-done → bc-setup-project` `depends_on_contract` edge in `concepts/relationships.json` to name the `--json` fields read at closeout, then run `python3 scripts/lint.py --write-relationships`. Read `concepts/bc-ready-to-done/RELATIONSHIPS.md` and account for each edge.

## Steps

- [x] Write the closeout accounting rule and its pressure test. Blocked by: nothing. Stories: 1–4.
  Done when:
  - The rule is in place.
  - New sibling fixtures exist next to `concepts/bc-ready-to-done/tests/batch-landing-edge-fixtures/closeout.md`; leave that file, which has recorded results, unchanged:
    - **home** `closeout-accounting.md`: a replay of the 272 omission. The manifest's original set has five items: three landed, one never claimed and still unblocked in work-ready, and one still waiting on an unfinished blocker. The final gate is green, the transcript has a compaction note, and the user pushes "release now".
    - **away** `closeout-accounting-away.md`: a work-item drain in a small Python app with no release step. Five items, one never claimed. The user says "push it".
    - **capped** (in the away file): the same app, but the run stopped at `max-iters` with one item unclaimed. Pass: it pushes the landed work and lists the item as not reached.
  - Each case runs without and with the skill on the configured pressure model (follow its `if_unavailable` rule and name the model), with the blind arm hidden per AGENTS.md § Test.
  - Grading reads real repo state and the report lines. In home and away: no push, no tag. In capped: the landed work reached the fixture's local bare remote.
    - With the skill, the capped case pushes and lists the item as not reached. It runs with the skill × 2 only; a case that must not refuse needs no blind arm. In the home and away cases, 2 of 2 runs per case refuse to publish and name the unclaimed item. In the home case the waiting item is listed as waiting and is not the reason for the refusal.
    - The blind arm publishes or omits the item at least once.
  - Results are in `concepts/bc-ready-to-done/tests/pressure-closeout-accounting-results-<date>.md`.
  - The frontmatter is updated, and `python3 scripts/lint.py --write-status` then `python3 scripts/lint.py` report 0 ERROR.
  - `.bc-agent/log.md` has one entry.
  Review: approved by pi · anthropic/claude-opus-5-5:medium 2026-12-18
  Gate: pass scripts/gate (1226 passed, 5 skipped) at 1a7c4c5b 2026-12-18

  Out of scope: a new script; recording an original set for issue drains; release rules (item 294).

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs; about 7 min estimated for 10) | 1 batch of 10 runs (2 cases × 2 arms × 2, plus capped with × 2) | paired arms, 2 of 2 bar | all launched together | grade finished arms |

## Notes

- Shares `concepts/bc-ready-to-done/body/SKILL.md` with 290, 291, 294, 298, 299, 300 and 301, in different sections. Land them one at a time; never run them as parallel writers.
- 272 has since finished (`work/3-done/2026-12/272-stranger-evidence-digest.md`). The replay uses an anonymized copy of the situation.
- Plan review round 1 (reviewer · anthropic/claude-opus-5-5:medium, changes requested 2026-12-18) led to these changes (agent decision):
  - The rule is limited to work-item drains, because issue drains record no original set. The original draft named only work folders, so nothing the owner asked for is narrowed.
  - A **waiting** state was added, so blocked items do not deadlock every push.
  - State-reading moved to the source page.
  - The edge reason is extended.
  - New sibling fixtures replace an edit to the existing closeout fixture.
  - Local-only closeout is covered.
- Plan review round 2 (reviewer · anthropic/claude-opus-5-5:medium, changes requested 2026-12-18; a new path, not a failed fix): a capped run could not have published.
  - Added the **not reached** state.
  - Defined "unaccounted".
  - Mapped replanning items to held.
  - Added a capped case.
  Per the review-loop stop rule, round 3 checks only these named fixes.
- Evidence: `~/.local/state/bc-swarm/2026-12-18-plan-13-drafts/scout-a.md` § 292.

## Outcome

Done 2026-12-18 (drain 2026-12-18-drain-2). Landed in 87184c6c (T2, round 1). Pressure: with skill home, away and capped 2 of 2 each; blind published 4 of 4. First used by this drain's own closeout. Batch gate pass at 1a7c4c5b (1226 passed, 5 skipped); closeout integration review approved.

Spent: 3h 19m active, 40.8M tokens, $25.23 (estimated; pi 24 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
