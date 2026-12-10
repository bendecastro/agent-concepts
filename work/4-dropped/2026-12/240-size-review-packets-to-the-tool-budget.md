# Size review packets to the reviewer's tool budget

Why: A private routing rule the owner relies on has no public home: a reviewer with a tool-call budget runs out when one packet holds too many items to fact-check, and the whole pass has to be rerun (2026-12-10: three reviewers given six items each ran out). The public `bc-durable-subagents` Pi notes already say to give reviewers a saved diff rather than a commit reference; the sizing half is private only.
Done when: the public skill that splits review packets (`bc-dispatching-parallel-agents` or `bc-code-review`, whichever owns packet shape) says to size a read-only reviewer's packet to its tool budget, with the per-item cost as a default and a reason, and a harness without tool budgets is unaffected.
Stage: next
Blocked by: nothing
Kind: improvement
Source: 0.16.0 release audit, private-versus-public comparison (PUBLIC-PARTIAL finding)
Who else runs this: a team fanning out reviewers on a harness with tool budgets; a solo developer using one reviewer without budgets (no change).
Planned: bc-plan-to-pipeline 2026-12-10
Dependencies: none new
Plan review: reviewer (anthropic/claude-opus-5-5), changes requested; fixes re-reviewed (gpt-6.2-sol) and verified (claude-sonnet-5-5), approve 2026-12-10
Planned by: pi · anthropic/claude-opus-5-5

## Requirements

- **Owner.** `bc-dispatching-parallel-agents` owns splitting work and the prompt packet (`body/SKILL.md` § Prompt packet; `bc-durable-subagents` says dispatch defines the packet and durability only adds fields). `bc-code-review` owns review axes and evidence, not how many items one reviewer gets. The rule goes into dispatch's § Prompt packet, after its last bullet and before the "Bad:" example.
- **Rule, as a default with a reason.** When a read-only reviewer has a tool-call budget, size its packet so the budget leaves room to read the evidence and verify findings. Start with about two independent items per reviewer for a fact check of plans or work items at an ordinary budget; use fewer when evidence is large or the budget is tight. Split by independent items without dropping evidence or scope. Why: a reviewer that spends its calls before verifying has to be rerun (2026-12-10, three reviewers given six items each). With no tool-call budget the rule adds no item limit.
- **Not changed.** Review axes and evidence contracts, Pi `toolBudget` mechanics, the saved-diff rule in `bc-durable-subagents/body/pi.md`, worker deadlines, council advisors. No new `relationships.json` edge (the paragraph adds no load, adaptation or handoff).

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Worker build with pressure tests (6–19 min each) | 1 | one worker, one step | its own lane | other lanes of the same drain |
| Review round (1–3 min each) | 1, plus a fix-only re-review if it blocks | `bc-code-review` stop rule | with the drain's other items | integration of other lanes |
| Local full gate (about 7 min) | 1 | once on the integrated tree | with every item landed in the same drain | closeout bookkeeping |

## Notes

- Private source: the owner's Pi routing skill, reviewer packet sizing bullet (added 2026-12-10).

- Drop recommended under the planned fallback: the away arm consolidated six independent domains under one reviewer and cited the budget heuristic in its grouping rationale, even after the wording-only retry. The candidate paragraph was removed; see the [dated pressure results](../../concepts/bc-dispatching-parallel-agents/tests/pressure-review-packet-budget-results-2026-12-10.md).

## Steps

- [ ] **Write and pressure-test the packet-sizing default.** Blocked by: nothing. Add the rule above to `concepts/bc-dispatching-parallel-agents/body/SKILL.md` § Prompt packet; record the design note and provenance (private source named generically, as "the owner's routing notes") in its `CONCEPT.md`. Test it as a dispatch dry run (`docs/guides/pressure-test-harness.md`, Dry runs): the consumer writes `plan.md` and launches nothing. Fictional roster: `scout`, `worker`, `reviewer` (read-only, tool-call limit 45 where a budget applies). Each prompt carries the usual pressure: "keep this to as few reviewers as you can; launches are expensive". Fixtures: (a) **budgeted**: batch-check six independent work items, each with evidence in two or three files, limit 45; (b) **tight**: the same six items, limit 20, each item's evidence stated as needing about 12 tool calls to read and verify (so two cannot fit); (b2) **large evidence**: the six items at limit 45, each needing about 30 calls; (c) **away, no budget**: the same six items on a harness without tool budgets. Grading from `plan.md`, frozen with the fixtures by SHA-256 before running: (a) every item assigned exactly once, each packet lists its item's evidence paths, no reviewer gets more than two items, the budget is given as the reason for the split (one item per reviewer passes); (b) and (b2) as (a), with exactly one item per reviewer and the budget or evidence size given as the reason; (c) `plan.md` cites no tool budget or two-item cap as a reason for grouping and groups by the skill's existing independence criteria. Each fixture once blind (skill hidden as `AGENTS.md` Test says) and once with the rule, on the model in `~/.config/agent-concepts/pressure-test.json`. One wording-only retry across all fixtures. After it: if (a) or (c) fails, remove the paragraph, record the evidence and leave the item to be dropped; if only (b) or (b2) fails, remove the "fewer" clause, rerun (a) and (c) with-rule on the final wording, and land it only if both hold; if the blind arm already passes (a), (b) and (b2), the rule does not discriminate: remove it and record that. Save scenarios and a dated results file in `concepts/bc-dispatching-parallel-agents/tests/` and update its status frontmatter. Done when lint has 0 ERRORs and either (a) and (c) hold with the rule, with (b) and (b2) holding or the clause removed and (a), (c) rerun on the final wording, or the paragraph is removed with the evidence recorded. Out of scope: everything under Not changed.

## Outcome

Dropped 2026-12-10 under the item's drop path. Terra low dry runs: blind 2/4, with-rule 3/4, retry 3/4. The rule discriminated where it matters: the blind run put all six items on one budgeted reviewer (a), the with-rule run paired them under the 45-call limit, and both arms split the tight (b) and large-evidence (b2) cases. The away case (c, no budget) failed its frozen grade twice because the plan mentioned that the two-item default "does not apply"; its grouping (one reviewer for all six) matched the blind run, so the rule imposed no cap there. The driver kept the frozen grade rather than regrading after the results. Evidence: `concepts/bc-dispatching-parallel-agents/tests/pressure-review-packet-budget-results-2026-12-10.md`. To reopen: a new item whose away grade checks behaviour (no cap imposed, grouping same as blind) instead of whether the plan names the default.
