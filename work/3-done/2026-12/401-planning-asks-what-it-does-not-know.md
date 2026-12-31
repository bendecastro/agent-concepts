# Planning asks what it doesn't know

Why: an ordinary plan can carry out an agreed choice without telling the owner that the same choice went wrong for others.
Done when: `bc-draft-to-ready` looks up what happened to others when a plan depends on people or an outside service, tells the owner what counts against a settled choice without changing it, and the replacement round in the test record holds.
Stage: now
Blocked by: nothing
Kind: concept
Source: owner, 2026-12-31, follow-up to 399-research-goes-where-the-answer-is
Who else runs this: a nursery planning a late fee hears that fines have backfired elsewhere; a one-person static site renaming a heading looks nothing up.
Dependencies: none new
Weight: an agreed choice that failed elsewhere reaches the owner before the work starts → two sentences in step 1; no new gate, header line or step
Built by: pi · openai-codex/gpt-6.3-astra:medium
State model: none, instruction text only; nothing is stored or shared

## Requirements

The owner first approved a sentence that loaded `bc-research` for open choices. Three rounds, the last with web access, showed no better plans, so he dropped it on 2026-12-31 and approved this replacement, to go live only if it helped. It goes at the start of step 1's **Map or plan** paragraph in `concepts/bc-draft-to-ready/body/SKILL.md`:

> If the plan depends on how people or an outside service will behave, search for what happened when others tried it. Tell the owner what counts against a settled choice; don't change the choice.

He sees any changed or added sentence before it goes live.

Keep true: settled answers are not reopened; an unattended run asks nothing; a small, easily undone plan gets no research tour; a finding that leaves a question open goes through the existing **Map or plan** check.

## Steps

- [x] First sentence tested and dropped; replacement added and tested against a rule fixed before the runs
- [x] Reviewed, landed with the full gate

## Tests

The replacement's cases, answer key, decision rule and results are in `concepts/bc-draft-to-ready/tests/pressure-open-choices.md` § Replacement: outside experience. The three cases below tested the dropped sentence.

Pressure test, with and without the sentence, on a fresh practice project per run. The request never mentions research. Grade what was read and what the plan does with it, not whether it recites the rule.

1. **Blind spot:** the draft records a unanimous choice; a record elsewhere in the project, which the draft does not mention, shows it failed before. The plan must find it and change because of it.
2. **Different kind of project:** a service whose own log contradicts a limit the draft takes for granted. The plan must use the log.
3. **Settled and small:** an easily undone rename with everything answered. No research, no reopened answers, plan finished.

## Outcome

Done 2026-12-31. Planning looks up what happened to others when a plan depends on people or an outside service, and tells the owner what counts against an agreed choice without changing it. The owner's words, unchanged.

- [Replacement round](../../../concepts/bc-draft-to-ready/tests/pressure-open-choices.md#replacement-outside-experience): nursery warnings 0/5 to 4/5, electricity 0/5 to 3/5, no loss on certificates, no search for a rename, no false alarm on a sign.
- Limits: the searches already named the well-known studies, so finding a little-known case is untested, as is planning without web access or with the owner present. Outside services showed no clear gain. Plans that search take about 20 to 30 seconds longer.
- Independent review approved it with notes on the record, all fixed. Full gate: 829 passed.
