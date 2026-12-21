# Check a child at its missed estimate

Why: In drain 2026-12-20-triage-and-drain a builder ran about 4 h 20 min on a step estimated far shorter while the driver kept repeating an unchanged check time, and a post-review patcher stalled about 25 minutes before the driver looked. Nothing told the driver what to check when a child's estimate passes.
Done when: `bc-durable-subagents` says what the launching session does when a child passes its estimate (look at the newest file time in the child's evidence folder and its live processes, then message or stop a child that has not moved), and a test shows the rule is followed.
Stage: next
Blocked by: nothing
Kind: concept
Source: self-improve — the self-improve report 2026-12-21-agent-concepts-triage-drain-session (owner's report folder), proposal 2; owner picked it 2026-12-21

## Steps

- [ ] Plan this item.

## Outcome

<Filled when the item is finished or dropped: what happened, or why it was dropped.>
