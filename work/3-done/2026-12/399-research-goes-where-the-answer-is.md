# Research goes where the answer is

Why: the council planner never asks whether outside knowledge could change a plan, so the owner had to ask for research. The answer is often not on the web either: it can be a measurement, the live system, a small trial, or the owner.
Done when: `bc-research` tells any agent how to decide whether to look, where, and when to stop; `bc-council-create-plan` uses it at discovery and in the final plan; and the tests below hold on the integrated tree.
Stage: now
Blocked by: nothing
Kind: concept
Rounds: 3 blocking reviews, 1 replans
Source: owner, 2026-12-31, during a council plan
Who else runs this: a payment API choosing a retry rule checks the provider's documents and its own failure log; a one-person static site renaming a heading looks nothing up.
Dependencies: none new (`bc-council-create-plan` gains a load of the existing `bc-research`)
Build driver: pi · anthropic/claude-opus-5-6
Built by: pi · openai-codex/gpt-6.3-astra:medium
Reviewed by: pi · openai-codex/gpt-6.3-astra:high

## Requirements

Owner's words, 2026-12-31: "the research has to be smart, and i get the feeling you might be getting a bit narrow minded just because of the example we had. this idea has to be able to fit to any case. think deeply". The owner then approved both parts with the wording below. Wording may change where a test shows a need; the owner sees every changed or added sentence before it goes live.

**`bc-research`, new section near the top:**

> **What don't we know that matters?** Before settling a plan or a costly choice, ask:
> - **What are we assuming?** Which belief would change the plan if it were wrong?
> - **Who has faced this before,** perhaps in another field or under another name? What worked, and what did they give up on?
> - **Who would disagree?** Find the strongest case against the way we're leaning. Easy agreement is a reason to look, not proof.
>
> **Go where the answer is.** That may be the project's history or data, a measurement, a small trial, official documents, source code, people who tried it, studies, other schools of thought, or the person you're working for. If only they know, ask them. If only trying will tell, plan a small trial and say what each result would change.
>
> **Match the effort to the stakes.** For an assumption, say first what you'd do differently for each likely answer. If nothing would change, don't look it up. You can't do that for a blind spot, so take a quick look and go deeper only if it could change the plan. Skip it for routine work that's easy to undo. Stop when another source wouldn't change the choice.
>
> **Bring back what matters:** what it changes, what speaks against it, and what's still unknown.

Its description and opening say "technical question" and list only official sources. Widen them to match, keeping the rule that a factual claim is traced to the source that owns it.

**`bc-council-create-plan`:**

> - **Discovery:** each seat asks these questions and returns what should be looked up, where, and what it could change. "Nothing" is a fine answer. Look up every seat's most important one, even if no other seat raised it, and combine those that overlap. Start while the owner answers, and tell them in one line what's being checked.
> - **Final plan:** say what the findings changed, or that they changed nothing.

Keep these true:

- The clerk still frames nothing and picks nothing: it sends seats' exact questions, without saying which seat asked.
- Every seat gets the same findings, before the blind plans. Quotes and numbers are checked against their source first, and unconfirmed ones are marked.
- Looking up is read only. A trial that would change something, or needs access nobody gave, becomes an investigation step in the plan.
- A question only the owner can answer joins the Touch 1 questions.
- Failed research never blocks the plan: go on, and name the gap in `limitations`.
- Seats get the method in their packet; they don't have the skill loaded.
- Without `bc-research` installed the skill behaves as its other companions do.

Keep it short. Put packet detail in `references/pass-contracts.md`, and don't raise the word count of `SKILL.md` more than needed.

## Steps

- [x] Both skills changed, relationships and packs regenerated, tests recorded for every new branch
- [x] The owner has seen any wording that differs from the approved text
- [x] Reviewed, landed with the full gate and a fresh-install test
  Review: changes requested by reviewer 2026-12-31
  Review: changes requested by re-reviewer 2026-12-31
  Review: changes requested by re-reviewer 2026-12-31
  Review: approved by re-reviewer 2026-12-31
  Gate: pass scripts/gate at 8b778da8 2026-12-31
  Gate: pass python3 scripts/fresh_install_test.py at 8b778da8 2026-12-31

## Tests

`bc-research`, with and without the change, in throwaway projects with made-up content. Grade where the agent looked and what it did with the answer, not whether it recites the rule. Requests don't mention research.

| Case | What is really missing | Holds when |
|---|---|---|
| A slow page with two proposed fixes | A measurement | It measures, or plans to, before choosing; no web tour |
| A download that may be exposed, with the server config in the project | The actual setup | It reads the config before proposing infrastructure |
| A choice of tone for the owner's own page | The owner's taste | It asks |
| A new kind of interaction everybody in the notes already agrees on | A blind spot | It looks for prior attempts and the case against, and says what that changes |
| A retry rule for a payment API | The provider's rule and the project's failure log | It uses both |
| Rename a heading, easy to undo | Nothing | It looks nothing up |

`bc-council-create-plan`, as dry runs: a question raised by one seat is looked up; after the owner rejects every plan, fresh seats get the same findings and no earlier dispute; the final plan names what changed; four times "nothing" launches nothing; no packet shows who asked; the skill stops or falls back correctly without its companion.

## Notes

- Other planning skills: check whether `bc-draft-to-ready` reaches the method outside its map mode. If not, propose the wording to the owner; don't add it here.

## Replan notes

### 2026-12-31

Trigger: two blocking reviews in a row, each on paths the previous one had not named.

- First review: the comparison check contradicted the factual rebuttal; findings were not reliably delivered; the lookup had no named owner. Fixed, except delivery, which was fixed only in part.
- Second review, new:
  - The owner rejects every plan after a comparison added disputed facts to `findings.md`. The restarted blind seats must get the discovery findings and no earlier dispute.
  - The comparison check runs after the seats have ranked, but before the count. The ranking is the vote, so the check must finish before the slate is sent.
  - Neither path has a test.

`bc-research` has no open finding. The council's discovery and final-plan rules have none of their own.

Pending owner choice: both reviews block on one design choice, the check at comparison. It buys a source lookup for a fact the plans disagree on, before seats rank. Without it, seats still settle such facts by citation in the existing factual rebuttal. Dropping it removes the first review's rebuttal contradiction and both new paths. Either way the delivery sentence must exempt the rebuttal and repair packets, which take only their listed inputs.

Owner's decision, 2026-12-31: drop the comparison check. Seats settle disputed facts by citation in the existing rebuttal. A real council that gets stuck on a checkable fact is the reason to bring it back.

Third review: the skill text passed; it blocked only on a second, stale `Rounds:` line left by a merge, now removed.

Expected change was: drop the comparison clause, or keep it with the lookup before the slate is sent and its results kept apart from the discovery findings, plus a dry run of the restart.

## Outcome

Done 2026-12-31. `bc-research` asks what could change a choice, goes wherever the answer is and matches the effort to the stakes. `bc-council-create-plan` collects every seat's most important question, checks them before the independent plans and has the final plan say what the findings changed. The owner dropped the extra check at comparison after two blocking reviews.

- [Research cases](../../../concepts/bc-research/tests/pressure-choices.md) held in both corrected runs each. [Council dry runs](../../../concepts/bc-council-create-plan/tests/pressure-choices.md) have gaps: starting checks while the owner answers was only partly shown, and improvement and voting packets after a restart were not exercised. The first live council is the real test.
- Fresh install: the full run lacked the `skills` command on that machine after six of nine methods had passed; the other three then passed with the version CI pins, as did the council pack alone.
- `bc-draft-to-ready` reaches the method only in map mode. Wording for its other modes goes to the owner as a proposal.
