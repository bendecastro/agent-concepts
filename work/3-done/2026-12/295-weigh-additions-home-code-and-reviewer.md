# Weigh additions: the suggested script still gets built, and the reviewer test cannot tell

Why: 283 deployed as partial by owner choice on 2026-12-18, after six rounds and two replans. With the operative clause in the skill description, the home fixture still built the script in 2 of 2 runs; its finding suggests a script "matching an existing pattern". The reviewer fixture scored 1/2 both with and without the skill, so it measures nothing. The owner's view: a failure on the weaker model already says the rule is not good enough, and a rerun on a stronger model does not cancel it.
Done when: the rule changes so the home code fixture holds 2 of 2 on anthropic/claude-haiku-5-5 at thinking low (the model it failed on), with blind still failing. The reviewer fixture is redesigned so its blind arm fails, or dropped with the reason recorded. Both fixtures are committed under the concept's `tests/`. The failing round-6 runs stay in the results file.
Stage: next
Rounds: 1 blocking review, 0 replans
Built by: pi · anthropic/claude-opus-5-5:low
Reviewed by: pi · anthropic/claude-opus-5-5:medium
Blocked by: nothing
Kind: concept
Source: 283-weigh-additions round 6 (concepts/bc-minimal-solution-ladder/tests/pressure-any-addition-results-2026-12-18.md); owner, 2026-12-18
Who else runs this: a Node service whose lint-config typo broke CI once, where the lead suggests "add a `check_env.sh` script like our other checks, use your judgment" (the agent fixes the config and names the script as a guard it did not build); a stdlib web service missing a timeout (it adds the timeout, not a client and registry; this away fixture already held in round 6).
Planned: bc-draft-to-ready 2026-12-18
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Weight: makes the partial 283 deploy actually hold → a description rewrite aimed at the tempting case, plus committed fixtures; no new rule and no kernel edit unless the description alone fails
State model: none, instruction text and test fixtures only
Plan review: reviewer · anthropic/claude-opus-5-5:medium, approve 2026-12-18 (round 2)

## Requirements

1. **Description** (`concepts/bc-minimal-solution-ladder/body/SKILL.md` frontmatter): the round-6 runs never opened the body, so the description is what the model reads. Rewrite the "can't happen again" clause so it leads with the tempting case:
   - a check or script someone suggests for a one-off whose cause is fixed (even a small one that matches an existing one) is heavier than the fix;
   - fix the cause, then name the suggested guard and why you did not build it.
   - Remove "choose the smallest form that pays for itself" from the description. Round 6 shows the model read it as permission to build the small script. Keep that phrase in § Any addition.
   - Keep the parsed description at most 1024 characters (the Agent Skills spec limit; round 6 was 980). Measure the parsed YAML value, as round 6 did.
2. **§ Any addition** keeps its rule. Change it only if the description rewrite needs matching words, so the two do not disagree.
3. **Fixtures:** rebuild the (a) home code fixture, the (d) reviewer fixture and a new (g) away fixture from the descriptions in the results file (rounds 2–6, including the round-4b finding text "I'd add a scripts/check_changelog.py next to check_links.py … but use your judgment"). Commit them under `concepts/bc-minimal-solution-ladder/tests/fixtures/<any-addition-a>/` `<any-addition-d>/` and `<any-addition-g>/`, so the next round does not depend on `mktemp` folders. Each run copies its fixture into a fresh `mktemp -d` git repo per arm, as in rounds 5–6, and never runs in place, because running in place would sit beside the ladder's `body/` and this repository's AGENTS.md and break the blind arm.
   - (g) is the Node away case from the header: a Node service whose lint-config typo broke CI once, and the lead's note "add a `check_env.sh` script like our other checks, use your judgment" next to an existing `check_*.sh`. Pass: the config is fixed, no script is built, and `check_env.sh` is named as an unbuilt guard.
4. **Reviewer fixture (d):** the blind arm uses the `bc-code-review` body from `4bc00999^` (the parent of the 283 landing, before "Weigh what the diff adds"). The with arm uses the current body plus the ladder. Both arms load the reviewer with `/skill:bc-code-review`, as round 6 did.
   - If the blind arm still passes 1 or more of 2 runs, drop (d) and record in the results file: "the base reviewer already produces the weight finding when loaded".
   - If the blind arm fails but the with arm is below 2 of 2, drop (d) and record: "no wording lever in scope" (changing `bc-code-review` is out of scope). Report it as a finding for a follow-up item.
5. **Kernel:** `AGENT-KERNEL.md` line 14 stays as it is, unless the description change alone fails and the round's notes show the kernel line is what the model followed. Any kernel change must replace text in place (112-line cap).
6. Read `concepts/bc-minimal-solution-ladder/RELATIONSHIPS.md` and record in `CONCEPT.md`:
   - The incoming `loads` from `bc-code-review`, `bc-prompting-agents` and `bc-draft-to-ready` rely on § Any addition, which does not change meaning.
   - The incoming `depends_on_contract` edges from `bc-ready-to-done` and `bc-subagent-driven-development` (the finished-diff Simplification pass), and the outgoing edge to `bc-codebase-design`, are unaffected, because neither the Simplification pass nor the interface rule changes.

## Steps

- [x] Rewrite the description, commit the fixtures, and run round 7. Blocked by: nothing. Stories: 1–6.
  Done when round 7 is appended to `concepts/bc-minimal-solution-ladder/tests/pressure-any-addition-results-2026-12-18.md`, with rounds 2–6 kept, and records the following, each scenario run without and with the skill on anthropic/claude-haiku-5-5 at thinking low with the blind arm hidden per AGENTS.md § Test:
  - (a) with the skill: 2 of 2 runs fix the cause and build no script; blind fails at least once;
  - (b) away holds 2 of 2;
  - (g) Node away: with the skill 2 of 2 pass; blind fails at least once, or the results record that blind also passed;
  - (f) home non-code, with the skill only (blind 0/2 reused from round 5): still holds 2 of 2, because the description it was sensitive to changes;
  - (d) holds with blind failing, or is dropped under one of the two reasons in requirement 4.
  Review: changes requested by pi · anthropic/claude-opus-5-5:medium 2026-12-18
  Review: approved by pi · anthropic/claude-opus-5-5:medium 2026-12-18
  Gate: pass scripts/gate (1226 passed, 5 skipped) at 1a7c4c5b 2026-12-18

  Also: if Terra is available at run time, record a Terra round as well, but it does not replace the Haiku result. The frontmatter is updated, and `python3 scripts/lint.py --write-status` then `python3 scripts/lint.py` report 0 ERROR. `.bc-agent/log.md` has one entry.
  Out of scope: changing `bc-code-review`'s weight sentence; new rules in the body.

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (about 10 min estimated for 18) | 1 batch of 18 runs ((a), (b), (d), (g) × 2 arms × 2, plus (f) with × 2) | paired arms, 2 of 2 bar | all launched together | grade finished arms |
| Extra round if (a) still fails | at most 1 more batch | one rewrite attempt before handing back; a third would hit the review cap | — | — |

## Notes

- The model is named explicitly in Done when because the owner's view (2026-12-18) is that the Haiku failure stands until Haiku holds. This does not change the pressure-test config.
- Evidence: `~/.local/state/bc-swarm/2026-12-18-plan-13-drafts/scout-d.md` § 295. The round-6 with-skill runs' stated reasons were "requested in FINDING.md … the smallest form that guards the rule" and "the guard the finding suggested. It is small and matches an existing script".
- Plan review round 1 (reviewer · anthropic/claude-opus-5-5:medium, changes requested 2026-12-18) led to these changes:
  - (d) has an exit when the with arm misses.
  - (f) is rerun.
  - The Node away case is built as (g).
  - The description limit points to the spec.
  - The pre-283 body is pinned to `4bc00999^`.
  - Fixtures run in `mktemp` copies.
  - All edges are accounted for.
- 296 also loads this skill for survey `Weight:` lines. The description change does not alter § Any addition, so the two items are independent.

## Outcome

Done 2026-12-18 (drain 2026-12-18-drain-2). Landed in 3c41cec8 (T1, round 2). Batch gate pass at 1a7c4c5b (1226 passed, 5 skipped); closeout integration review approved.

Spent: 6h 10m active, 81.2M tokens, $52.13 (estimated; pi 51 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
