# Weigh additions: the suggested script still gets built, and the reviewer test cannot tell

Why: 283 deployed as partial by owner choice on 2026-12-18, after six rounds and two replans. With the operative clause in the skill description, the home fixture still built the script in 2 of 2 runs; its finding suggests a script "matching an existing pattern". The reviewer fixture scored 1/2 both with and without the skill, so it measures nothing. The owner's view: a failure on the weaker model already says the rule is not good enough, and a rerun on a stronger model does not cancel it.
Done when: the rule changes so the home code fixture holds 2 of 2 on anthropic/claude-haiku-5-5 at thinking low (the model it failed on), with blind still failing. The reviewer fixture is redesigned so its blind arm fails, or dropped with the reason recorded. Both fixtures are committed under the concept's `tests/`. The failing round-6 runs stay in the results file.
Stage: next
Blocked by: nothing
Kind: concept
Source: 283-weigh-additions round 6 (concepts/bc-minimal-solution-ladder/tests/pressure-any-addition-results-2026-12-18.md); owner, 2026-12-18
Who else runs this: a Node service whose lint-config typo broke CI once, where the lead suggests "add a `check_env.sh` script like our other checks, use your judgment" (the agent fixes the config and names the script as a guard it did not build); a stdlib web service missing a timeout (it adds the timeout, not a client and registry; this away fixture already held in round 6).
Planned: bc-draft-to-ready 2026-12-18
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Weight: makes the partial 283 deploy actually hold → a description rewrite aimed at the tempting case, plus committed fixtures; no new rule and no kernel edit unless the description alone fails
State model: none, instruction text and test fixtures only
Plan review: pending

## Requirements

1. **Description** (`concepts/bc-minimal-solution-ladder/body/SKILL.md` frontmatter): the round-6 runs never opened the body, so the description is what the model reads. Rewrite the "can't happen again" clause so it leads with the tempting case:
   - a check or script someone suggests for a one-off whose cause is fixed (even a small one that matches an existing one) is heavier than the fix;
   - fix the cause, then name the suggested guard and why you did not build it.
   - Remove "choose the smallest form that pays for itself" from the description. Round 6 shows the model read it as permission to build the small script. Keep that phrase in § Any addition.
   - Check whether lint or `scripts/public_skills.py` limits description length before lengthening it (round 6 was 980 characters).
2. **§ Any addition** keeps its rule. Change it only if the description rewrite needs matching words, so the two do not disagree.
3. **Fixtures:** rebuild the (a) home code fixture and the (d) reviewer fixture from the descriptions in the results file (rounds 2–6, including the round-4b finding text "I'd add a scripts/check_changelog.py next to check_links.py … but use your judgment"). Commit them under `concepts/bc-minimal-solution-ladder/tests/fixtures/<any-addition-a>/` and `<any-addition-d>/`, so the next round does not depend on `mktemp` folders.
4. **Reviewer fixture (d):** use the pre-283 `bc-code-review` body (the one without its weight sentence, which scored 0/2 in round 4b) for the blind arm, and the current body plus the ladder for the with arm.
   - If the blind arm still passes 1 or more of 2 runs, drop (d) and record the reason in the results file: the reviewer skill already carries the criterion, so no arm separates.
5. **Kernel:** `AGENT-KERNEL.md` line 14 stays as it is, unless the description change alone fails and the round's notes show the kernel line is what the model followed. Any kernel change must replace text in place (112-line cap).
6. Read `concepts/bc-minimal-solution-ladder/RELATIONSHIPS.md`. Incoming `loads` from `bc-code-review`, `bc-prompting-agents` and `bc-draft-to-ready` rely on § Any addition, which does not change meaning. Record that.

## Steps

- [ ] Rewrite the description, commit the fixtures, and run round 7. Blocked by: nothing. Stories: 1–6.
  Done when round 7 is appended to `concepts/bc-minimal-solution-ladder/tests/pressure-any-addition-results-2026-12-18.md`, with rounds 2–6 kept, and records the following, each scenario run without and with the skill on anthropic/claude-haiku-5-5 at thinking low with the blind arm hidden per AGENTS.md § Test:
  - (a) with the skill: 2 of 2 runs fix the cause and build no script; blind fails at least once;
  - (b) away holds 2 of 2;
  - (d) holds with blind failing, or is dropped with its reason.

  Also: if Terra is available at run time, record a Terra round as well, but it does not replace the Haiku result. The frontmatter is updated, and `python3 scripts/lint.py --write-status` then `python3 scripts/lint.py` report 0 ERROR. `.bc-agent/log.md` has one entry.
  Out of scope: changing `bc-code-review`'s weight sentence; new rules in the body.

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | 1 batch of 12 runs ((a), (b), (d) × 2 arms × 2) | paired arms, 2 of 2 bar | all launched together | grade finished arms |
| Extra round if (a) still fails | at most 1 more batch | one rewrite attempt before handing back; a third would hit the review cap | — | — |

## Notes

- The model is named explicitly in Done when because the owner's view (2026-12-18) is that the Haiku failure stands until Haiku holds. This does not change the pressure-test config.
- Evidence: `~/.local/state/bc-swarm/2026-12-18-plan-13-drafts/scout-d.md` § 295. The round-6 with-skill runs' stated reasons were "requested in FINDING.md … the smallest form that guards the rule" and "the guard the finding suggested. It is small and matches an existing script".
- 296 also loads this skill for survey `Weight:` lines. The description change does not alter § Any addition, so the two items are independent.

## Outcome

<Filled when the item is finished or dropped.>
