# A council keeps private text and seat names hidden

Why: the council removes private text from its brief, but a fallback `oracle` starts with a copy of the whole chat and can read it there. Copying the owner's later instructions unchanged into a packet can also tell an anonymous tie-breaker which seat proposed what.
Done when: no advisor, fallback or tie-breaker receives text the council removed or a seat name it must not see, and the run's own record stays complete.
Stage: now
Blocked by: nothing
Kind: security
Source: repository report 2026-12-26
Who else runs this: a team that asks a council about a contract after pasting a customer's details into the chat; a maintainer with one advisor profile, whose council always uses a fallback.

## Evidence

- `concepts/bc-council-mode/body/SKILL.md`: "Launch fallback `oracle` with `context: "fork"`", beside the rule to replace credentials and private text "everywhere".
- `concepts/bc-durable-subagents/body/SKILL.md`: copy the manifest's owner instructions "unchanged" into each packet; `concepts/bc-council-create-plan/body/references/improve-and-vote.md`: "Never send attribution, seat names".
- Found by reading; no run has shown a leak.

## Steps

- [ ] 1. needs planning (bc-draft-to-ready)

## Outcome
