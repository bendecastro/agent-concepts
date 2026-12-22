# Council gets the owner's words and asks its own questions

Why: in the last two councils, the owner had to tell the driver two things. First, pass the owner's request to the advisors verbatim, so that each reads the owner's intent for itself instead of through the driver's paraphrase. Second, let the advisors ask questions, which the driver merges, filters and answers where it can before passing the rest to the owner. `bc-council-mode` and `bc-council-chain` do neither by default: the brief is the driver's summary ("question, scope, non-goals…"), and the advisor report has an `ownerDecisions` field but no field for questions to the owner.
Done when: by default, without the owner asking, a council launched from an owner request:
- gives every advisor the owner's words verbatim, plus a separate driver note that resolves references to earlier conversation, with no driver opinion in Pass 1;
- lets advisors return questions for the owner, each saying what its answer would change;
- records every question in the memo with what happened to it: answered by the driver (with its source), merged, relayed, or dropped (with the reason);
- relays only the questions whose answer would change the recommendation, and waits for an answer before cross-examination when it could settle a disputed claim;
- sends the questions to the owner's inbox when the owner is away.

A paired pressure test shows these defaults hold.
Stage: next
Blocked by: nothing
Kind: feature
Source: owner (2026-12-22)
Settled:
- 2026-12-22: both behaviours become defaults in the public council skills, not an owner-only overlay. They help anyone who runs a council.
- 2026-12-22: the driver may answer questions it can settle from evidence. It must record each answer with its source, so the owner can audit what was filtered out.
Open questions:
- Whether the driver's own view is left out of Pass 1 entirely, or allowed after the owner's words under a clear label. For bc-draft-to-ready.
- How `bc-council-chain` (where a parent skill, not the owner, starts the council) handles the case with no owner words. For bc-draft-to-ready.
- How the questions field fits the Pass 1 and Pass 2 output contracts, including advisors on external runners that cannot take an output schema. For bc-draft-to-ready.
Who else runs this: a developer who asks a council whether to split a monolith, in a one-line request whose intent depends on an earlier chat; a team lead running an architecture council chain on a repository, where the parent skill writes the brief.

## Steps

- [ ] 1. needs planning (bc-draft-to-ready)

## Evidence

- **2026-12-12, this repository's council on agent-concepts.** The owner gave a prompt file and asked the driver to pass it verbatim. The owner's reason: each advisor "will try to read my intentions subjectively… I would never be able to explicitly say exactly what my intention is due to the low bandwidth information transmission capability I have."
- **2026-12-22, council for draft `328-step-back-triggers-at-counted-moments`.** The owner asked for the prompt verbatim, and asked that the council could ask questions for the driver to filter. Both worked: the advisors returned three questions. Two were the same scope question and were merged; one became an owner question. The driver settled a decision one advisor had raised (whether to add to the capped kernel) from evidence, without asking the owner.
  - The run also showed two gaps:
    - **The driver anchored the advisors.** Its brief included a section titled "What the parent already thinks", labelled "challenge it", that every advisor read before forming its own view.
    - **The verbatim prompt was not self-contained.** It referred back to the earlier conversation ("you came up with some useful things"), so the driver had to add a context file.
  - The owner's answers arrived after cross-examination had already started. They happened not to change anything.
- **Current text:**
  - `concepts/bc-council-mode/body/SKILL.md:32`: the brief is "question, scope, non-goals, evidence targets…", written by the driver.
  - `concepts/bc-council-mode/body/references/pass-contracts.md`: the Pass 1 schema has `ownerDecisions` but no questions field.
  - `concepts/bc-council-chain/body/SKILL.md:45`: every advisor gets the same brief, built from the map and the chain's extras.
