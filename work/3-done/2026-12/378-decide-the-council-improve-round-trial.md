# Decide whether every council seat keeps improving the leading plan

Why: the round costs about two runs per seat, and the owner does not want all seats doing it if the leading plan's own author always wins.
Done when: three more improve rounds are recorded, and the round is either removed or kept under the rule below.
Stage: next
Blocked by: 381-count-council-votes-without-self-judging
Kind: concept
Source: owner
Planned: bc-draft-to-ready 2026-12-26
Dependencies: none new
Plan driver: pi · anthropic/claude-opus-5-6:low
Planned by: pi · openai-codex/gpt-6.3-astra:high
Weight: apply the agreed stop rule → read three private results once, no new tracker or live runs to fill the quota
State model: none, read an existing append-only record without changing it; one decision, no new workflow state
Plan review: pending
Who else runs this: a CLI council of two and a service council of four both count one completed common-base election.

## Decision

Settled with the owner on 2026-12-26. **Restarted at zero on 2026-12-29:** only rounds counted under `381-count-council-votes-without-self-judging` qualify, because earlier results could rest on self-votes. The rule itself is unchanged.

- Count three more rounds in which every seat improves the same leading plan.
- **The leading plan's author wins all three:** remove the round. After the vote the leading plan's author writes the final version directly; the other seats' best pieces still go in and they still check it.
- **Another seat wins even once:** keep the round and look again after five more.

## Rounds so far

Before the change, when seats chose freely which plan to improve: two rounds on 2026-12-26, both won by the author of the plan the winner grew from. One round on 2026-12-27 with a shared leading plan was won by its author, but counted without self-judging another seat's version wins it. None of the three counts toward the trial.

## Outcome

2026-12-30: in the first three qualifying rounds the leading plan's author won one and another seat won two. **The round stays**, with the skill and its recording unchanged. The owner confirmed closing on this result. The rows name who led and who won; the run details behind them were not rechecked. The next look is `395-look-again-at-the-council-improve-round`.

## Requirements

Left in drafts until `381-count-council-votes-without-self-judging` lands **and** three qualifying rounds exist. The owner wants to stop paying for alternatives if the same author always wins. Read the results file named by `~/.config/agent-concepts/overlays/bc-council-create-plan.md` privately. The producer's proposed contract is in `377-council-seats-improve-the-leading-plan` under “Private close”; check the landed text first. No file or too few rows: wait, don't infer outcomes from deleted runs or start councils.

Take the first three distinct `run` IDs in append order with `trial: true`, `count: "pairs"` and known `leader` and `winner` profiles. Each is one live round in which **all original seats** improved the same elected leader and at least two valid final ballots led to an election, including by outside tiebreak. Every council now improves the winner, so a unanimous first vote qualifies too. Compare the original author's profile to the winning improver's, not a fallback drafter's. No line without `count`, pre-change rounds, direct drafts, incomplete improvements, unelected picks, fixtures or duplicates. Resolve conflicting or damaged evidence privately before counting. Keep only the aggregate comparison here, never private lines, IDs or profiles.

- **Three matches:** in `concepts/bc-council-create-plan/body/SKILL.md` drop the round from the announcement and step 4. In `body/references/improve-and-vote.md` replace the improvement dispatch for new runs with “After counting the original vote and the owner’s go-ahead, send the winning plan to its author for drafting.” Keep the go-ahead from `392-the-owner-approves-the-winning-plan-before-the-draft` (Touch 3). Remove the new-run improvement and final ballot, not the count by matches, outsider, owner controls, applicable steals, investigations or peer checks. In `body/references/pass-contracts.md` keep original drafting, verification and private closing results; drop improvement-only wording for new runs. Preserve recovery of spent/in-flight rounds and old pass meanings. Update scenarios, relationship reason, concept, status, index, changelog and log as in the producer item. Check H6 (answers → winner's author drafts with pieces), H8 (tie → outsider then draft), H9 (old in-flight resume) and A1 (unanimity) against the text then installed.
- **Any mismatch:** keep the skill and recording unchanged. File one follow-up draft to look again after the **next five** qualifying rounds, starting after this sample, not including it. Use qualifying rows four through eight in the same file, without copying IDs. No automatic decision after five was agreed.

## Steps

- [x] **Apply the three-round rule**
  - Blocked by: 381-count-council-votes-without-self-judging and three qualifying results. Story: stop paying for an unused alternative.
  - Done when the aggregate and the matching outcome above are recorded. For removal, require paired dry-run evidence and lint on the actual revision; for retention, check that the five-round follow-up exists and the skill diff is empty.
  - Out of scope: collecting extra rounds, publishing evidence, estimating quality or changing the owner's threshold.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure, removal only (under 3 min 23 s for five dry runs historically) | 8 | four changed, three blind (H6, H8, H9), H6 also with kernel | reuse producer harness, configured model and isolated copies | grade finished cases |
| Review (1–3 min) and full gate (about 7 min) | one each for removal | one skill change | integrated tree | check recorded aggregate |

## Notes

No model runs for counting or keeping. For removal use the producer's artifact grades, replacing new-run improvement expectations with direct drafting; unchanged behavior in both arms is coverage only. Recheck wording and test scope against the then-current files before promotion.

**The next release waits for one real council** (owner, 2026-12-26). Unreleased since 0.22.0: the drafts batch 370 and 372 to 376, the Mac handoff fix and item 377-council-seats-improve-the-leading-plan. After the first real council that runs the improve round, check that run for problems, then ask the owner again whether to release.
