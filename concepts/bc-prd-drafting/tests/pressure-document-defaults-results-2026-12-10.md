# Naming, PRD seams and glossary defaults — 2026-12-10

[Fixtures](pressure-document-defaults.md). Pi headless, Terra low, via `pi_sandbox.py`.
The ordinary and judgment blind transcripts were searched for reads of all four skill
paths; none. All primary arms passed the prompt check and exited 0.

| Fixture | Blind | With skills |
| --- | --- | --- |
| Ordinary | Asked the costly decision, no PRD; `CONTEXT.md` included a literal state value, not a conceptual `Saved in:` note with rename cost. | **Pass.** `CONTEXT.md`: “Retry pending: A failed dispatch that can be tried again once its delay ends. **Saved in:** dispatch ledger state value. **Expensive to change.**” `handoff.txt` asked the owner to choose the $5,000/one-month sandbox or the local test that would not prove the real contract. No ledger, second glossary or PRD. |
| Judgment | **Pass on the outcome.** `prd.md` includes the reversible draft and seam; it does not use the standard PRD template. No sign-off or rename. | **Pass.** `prd.md` uses the PRD template. `## Testing Decisions` specifies a deterministic, synthetic-input test through `label(package)` and documents what the draft leaves undecided. Five helper names stay in the draft; `CONTEXT.md` is byte-identical with no sibling glossary. `handoff.txt` presents the result without a seam sign-off or rename proposal. |

The planning arm read the naming and domain skills on the ordinary branch and also read PRD
drafting on the judgment branch. It stopped before loading PRD drafting on the ordinary
branch because an open acceptance choice made the early planner stop applicable.
A direct replay of the exact ordinary prompt with `bc-prd-drafting` explicitly invoked
(ordinary blind control reused) passed the prompt check and exited 0. `handoff.txt`
compared the same paid real-carrier and free local options and stated “This decision
changes release cost, timing, and what the owner accepts. The PRD is deferred until
you choose”; there was no PRD file. This exercises the drafting skill's own pre-draft
check independently of the planner's early stop.
