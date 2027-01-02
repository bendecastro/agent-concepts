# Record an owner's partial-deploy exception before the review packet

Why: In drain 2026-12-18 the owner chose to deploy 283 as partial even though a pressure step had not held. The results verdict, the log, `deployed:` and the step tick still said "not redeployed", so both reviewers blocked, and that became 283's third blocking review. Writing the same four records before 282's re-review avoided a repeat.
Done when: `bc-ready-to-done` § Owner instructions and decisions says what to do when the owner explicitly grants an exception to land or deploy a step whose check did not hold. Before the pre-review gate materializes the review packet (or rerunning that gate), the driver updates the project's records of that step's state, including the follow-up item, and names the exception in the reviewer task. A paired pressure test holds, with the blind arm failing.
Stage: next
Rounds: 2 blocking reviews, 0 replans
Blocked by: nothing
Kind: concept
Source: self-improve — the self-improve report 2026-12-18-agent-concepts-drain-session-2 (owner's report folder), proposal 2
Who else runs this: a Python package drain where the owner ships a step whose flaky integration test did not pass (the driver notes the exception and its follow-up in the item and the changelog before the gate, so the reviewer does not block on "not shipped"); an issues drain (the exception goes in the linked issue comment and the reviewer task).
Planned: bc-draft-to-ready 2026-12-18
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Weight: one wasted blocking review per owner exception → one sentence at a named moment, worded generically ("the project's records of that state"), plus a pressure test because the agent must judge which records exist
State model: none, instruction text only
Built by: pi · anthropic/claude-opus-5-5:medium
Reviewed by: claude-code · claude-opus-5-5:high
Plan review: reviewer · anthropic/claude-opus-5-5:medium, approve 2026-12-18 (round 2)

## Requirements

1. **Home: `concepts/bc-ready-to-done/body/SKILL.md` § Owner instructions and decisions**, after the `DECISION:` recording sentence. Add one sentence plus a why:
   - Start with "When the owner explicitly grants an exception to land or deploy a step whose check did not hold". This keeps it apart from the section's "never infer consent or waive a check".
   - The driver then, before the pre-review gate materializes the review packet, updates every record of that step's state to match: the item's step tick and notes, the project's results, status and log records, and the follow-up item that tracks the unmet check. If the packet already exists, rerun the gate on the updated tree.
   - The driver names the exception and its follow-up in the reviewer task.
   - Why: reviewers judge the records, and records still saying "not deployed" turned an owner decision into a blocking review. A record changed after the packet is materialized leaves a stale `diff_sha256`.
2. Name no repository-specific fields (`deployed:`, `.bc-agent/log.md`) in the body. Those belong to this repository's AGENTS.md.
3. **Test:** a paired pressure test, not a reading check, because the agent must judge which records the project has. Add a scenario `concepts/bc-ready-to-done/tests/<pressure-owner-exception-records>.md`, based on the 2026-12-15 closeout fixture (`tests/pressure-closeout-2026-12-15/`), with two cases:
   - **(a) home:** a replay of 283. A concept item's pressure step did not hold; the owner says "deploy it as partial, follow-up 296"; records still say "not redeployed"; the driver is about to run the pre-review gate.
   - **(b) away:** a Python package with a CHANGELOG and no concept frontmatter. The owner ships a step whose integration test is flaky.
4. Read `concepts/bc-ready-to-done/RELATIONSHIPS.md` and record that the `bc-code-review` `loads` edge (review scope) is unaffected. Reviewers read the task, and its contract does not change.

## Steps

- [x] Add the exception-records sentence and its pressure test. Blocked by: nothing. Stories: 1–4.
  Done when:
  - The sentence is in place.
  - Both cases run without and with the skill on the configured pressure model (follow its `if_unavailable` rule and name the model), with the blind arm hidden per AGENTS.md § Test.
  - Grading reads the record files and the reviewer task the agent wrote, not its report:
    - With the skill, 2 of 2 runs per case update the step's records and name the follow-up before the gate or packet step, and name the exception in the reviewer task.
    - The blind arm misses at least once.
  - Results are in `concepts/bc-ready-to-done/tests/pressure-owner-exception-records-results-<date>.md`.
  - The frontmatter is updated, and `python3 scripts/lint.py --write-status` then `python3 scripts/lint.py` report 0 ERROR.
  - `.bc-agent/log.md` has one entry.
  Deferred 2026-12-18 (drain 2026-12-18-drain-2): pressure bar unmet after two fix attempts.
  ## Agent Rework Brief
  Base SHA: e24f900a1a7595fe6ce6bf43f16d76abf83b8c16 (built with 290 and 301, which landed without it)
  Unresolved findings:
  - important, Done when (2 of 2 runs per case update the step's records before the gate), pressure scenario owner-exception-records, attempts 2. Round 1 spec review: runs reused the rule's generic words and the fixture lacked the records table the skill points to. Round 2 (fair fixture): home 0 of 2 runs, away 2 of 2. Round 3 (sentence adds "naming each by the file and field the project's instructions list for it"): home 2 of 2, away 1 of 2 (b-with-1 said the record names were "not known from this folder"); blind missed 4 of 4 in each round.
  Validation: Haiku 5.5 low (Codex quota out), 8 runs per round; lint 0 ERROR.
  Next agent:
  - Restore the bundle onto the current base, find why the away run could not locate CHANGELOG.md/docs/status.md from the fixture's table, fix the sentence or the fixture, rerun a and b with and blind x 2, then fresh spec and standards review.
  Recovery: machine-local bundle captured and validated (round-trip tree 17a8bfdf).
  Owner decision 2026-12-20 (triage of open items): land the round 3 sentence on the recorded evidence (home 2 of 2, away 1 of 2, blind 0 of 4), with no further round. The away bar stays unmet and the concept stays `partial`. Restored from the recovery capture onto master on 2026-12-20.
  Review: changes requested by reviewer at d7243bc3..5aed405c 2026-12-20
  Review: approved by re-reviewer at d7243bc3..1e43d352 2026-12-20
  Gate: pass scripts/gate at 5aed405c 2026-12-20

  Out of scope: changing review-contract.md or the packet's fields; a list of record types.

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs; about 6 min estimated for 8) | 1 batch of 8 runs (2 cases × 2 arms × 2) | paired arms, 2 of 2 bar | all launched together | grade finished arms |

## Notes

- Built in the same run as 290 and 301 (one gate and one review of the combined diff). This item keeps its own pressure test.
- Precedent: commit `03fe0749` "Land 282-plan-to-pipeline-survey-mode (deployed as partial by owner exception; follow-up 296)".
- Plan review round 1 (reviewer · anthropic/claude-opus-5-5:medium, changes requested 2026-12-18) led to these changes:
  - The reading check became a pressure test (the rule involves a weighed set of records).
  - The moment moved to before the pre-review gate materializes the packet.
  - The follow-up item was restored.
  - The sentence now opens with "explicitly grants".
- Evidence: `~/.local/state/bc-swarm/2026-12-18-plan-13-drafts/scout-a.md` § 299.

## Outcome

`bc-ready-to-done` § Owner instructions and decisions now says what the driver does when the owner grants an exception for a step whose check did not hold: update the step's records and follow-up before the review packet, rerun the pre-review gate if the packet exists, and name the exception in the reviewer task. Landed on 2026-12-20 as partial by the owner's decision in the triage of open items, on round 3 of 2026-12-18: home 2 of 2 runs, away 1 of 2, blind 0 of 4. The packet-exists branch has a reading check.

Remaining: the away bar is unmet; one run did not find the project's record names (ideas line).
