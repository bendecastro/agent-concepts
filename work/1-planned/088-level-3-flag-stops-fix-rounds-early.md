# A reviewer's Level 3 flag on shared stored state sends code back to planning before more fix rounds

Why: in one 2026-11-30 session a play-count sync (stored counts written by two programs) took five worker rounds and five blocking reviews; from the third review on, the reviewer marked it a "Level 3 candidate" (model the states before code), yet each answer was another fix round, and every round found a new crash or ordering sequence. The stop rule in `bc-code-review` § "Review loops: when to stop fixing" fires only after two blocking reviews on new sequences, and for code it recommends a return to planning without naming the check that would have ended the loop.
Done when: `bc-code-review`'s stop rule says that a blocking review flagging a Level 3 candidate on persisted state with more than one writer ends fix rounds at once (no second blocking review needed), and that its recommendation for code names writing the outcomes that must never happen and testing a pure core against generated histories before any code touches user data; the change passes the workspace's pressure test and lint, and is deployed.
Stage: next
Blocked by: nothing
Kind: docs
Source: self-improve, ~/Sync/Archives/bc-agent-reflect/2026-11-30-beelink-offload-session.md (proposal 2, owner picked it 2026-11-30)

## Steps

- [ ] Draft the clause in `concepts/bc-code-review/body/SKILL.md` § Review loops, following `bc-prompting-agents`; keep the existing two-review rule.
- [ ] Pressure test it (a scenario where round one blocks with a Level 3 flag on a two-writer store) with and without the clause.
- [ ] Lint, status page, deploy, log entry.

## Outcome

<Filled when the item is finished or dropped: what happened, or why it was dropped.>
