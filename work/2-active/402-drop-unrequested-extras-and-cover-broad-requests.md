# Plans drop unrequested extras, and a council covers every place a broad request names

Why: in one session a plan's unrequested extra was repaired for 100 minutes and then cut; a council plan left out places the owner had asked for, so he widened it twice; and the council waited for an answer the project says not to wait for.
Done when: the three approved sentences are live in `bc-code-review` and `bc-council-create-plan`, each with a pressure test that shows it changing what the consumer does, or the owner has been shown why one should not go live.
Stage: now
Blocked by: nothing
Kind: concept
Built by: pi · openai-codex/gpt-6.3-astra:low
Source: self-improve
Who else runs this: a mobile app's plan for a new export drops a caching layer the brief never asked for at its first blocking review; a command-line tool's "improve every error message" council plan names each command and says change, leave or later.
Dependencies: none new
Weight: three observed delays → one sentence each in the page that is already open at that moment; no new gate, header or step
State model: none, instruction text only; nothing is stored or shared

## Requirements

The owner approved these exact words on 2027-01-01. He sees any changed or added sentence before it goes live.

1. `concepts/bc-code-review/body/review-loops.md`, under "Review loops: when to stop fixing", before the numbered stops:

   > At the first blocking review of a plan, check whether the finding depends on something the source did not ask for. If so, take that part out instead of repairing it, and say so.

   It must not weaken rule 2's "Never make the cut yourself", which is about a requirement the owner or the source did ask for.
2. `concepts/bc-council-create-plan/body/references/pass-contracts.md`, "2 — blind designs", inside the quoted task text for every seat:

   > When the owner asks for something broad or for the whole app, the plan names every surface on the map and says for each: change, leave (with the reason), or later.

3. Same file, "4b — repair", directly after "Wait.":

   > Where the project says to take the recommended option without waiting, take it instead and say which.

   4b shows the issue "without advice", so the test must show that the consumer has a recommended option to take.

## Evidence

- Extra: a plan's source asked for the earlier of two dates after a join. The plan added "the earlier date always wins"; the first review blocked on it, a 97-minute correction added a write-back, the second review blocked on that, and both were cut.
- Coverage: the brief quoted the owner's wish for the whole app; the plan task asked for a plan as short as possible and never for a verdict per place.
- Wait: the council held its work items for an answer although the project's instructions say to take the recommended option at once.

## Steps

- [x] Write the pressure cases, run them without and with each sentence, and add the sentences that hold
- [ ] Independent review of the combined change, then land and deploy

## Outcome
