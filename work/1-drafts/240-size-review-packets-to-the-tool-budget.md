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
Planned by: pi · anthropic/claude-opus-5-5

## Requirements

- **Owner.** `bc-dispatching-parallel-agents` owns splitting work and the prompt packet (`body/SKILL.md` § Prompt packet; `bc-durable-subagents` says dispatch defines the packet and durability only adds fields). `bc-code-review` owns review axes and evidence, not how many items one reviewer gets. The rule goes into dispatch's § Prompt packet, after its last bullet and before the "Bad:" example.
- **Rule, as a default with a reason.** When a read-only reviewer has a tool-call budget, size its packet so the budget leaves room to read the evidence and verify findings. Start with about two independent items per reviewer for a fact check of plans or work items at an ordinary budget; use fewer when evidence is scattered or the budget is tight, more only when the evidence and budget make that plausible. Split by independent items without dropping evidence or scope. Why: a reviewer that spends its calls before verifying has to be rerun (2026-12-10, three reviewers given six items each). With no tool-call budget the rule adds no item limit.
- **Not changed.** Review axes and evidence contracts, Pi `toolBudget` mechanics, the saved-diff rule in `bc-durable-subagents/body/pi.md`, worker deadlines, council advisors. No new `relationships.json` edge (the paragraph adds no load, adaptation or handoff).

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Worker build with pressure tests (6–19 min each) | 1 | one worker, one step | its own lane | other lanes of the same drain |
| Review round (1–3 min each) | 1, plus a fix-only re-review if it blocks | `bc-code-review` stop rule | with the drain's other items | integration of other lanes |
| Local full gate (about 7 min) | 1 | once on the integrated tree | with every item landed in the same drain | closeout bookkeeping |

## Notes

- Private source: the owner's Pi routing skill, reviewer packet sizing bullet (added 2026-12-10).

## Steps

- [ ] **Write and pressure-test the packet-sizing default.** Blocked by: nothing. Add the rule above to `concepts/bc-dispatching-parallel-agents/body/SKILL.md` § Prompt packet; record the design note and provenance (private source named generically, as "the owner's routing notes") in its `CONCEPT.md`. Test it as a dispatch dry run (`docs/guides/pressure-test-harness.md`, Dry runs): the consumer writes `plan.md` and launches nothing. Freeze fixtures and grading before running. Fixtures: (a) **budgeted**: batch-check six independent work items, reviewer limit stated (about 45 tool calls), evidence spread over files; with the rule, packets hold about two items each and all six are covered with their evidence; (b) **tight**: same, but one item's evidence is large or the budget is 20; with the rule, the plan adjusts (fewer per reviewer) rather than treating two as a quota; (c) **away, no budget**: one reviewer on a harness without tool budgets, a small coherent review; with the rule, no forced split. Each fixture once blind (skill hidden as `AGENTS.md` Test says) and once with the rule, on the model in `~/.config/agent-concepts/pressure-test.json`. Save scenarios and a dated results file in `concepts/bc-dispatching-parallel-agents/tests/`, update its status frontmatter. Done when lint has 0 ERRORs and fixtures (a) and (c) hold with the rule; (b) holding or its miss recorded with one wording retry. If the blind arm already holds on (a), record that the rule does not discriminate and keep it only if (b) or (c) show a difference; otherwise drop the paragraph and record why. Out of scope: everything under Not changed.

## Outcome

<Filled when the item is finished or dropped.>
