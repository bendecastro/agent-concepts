# House shape for authoring rules

Why: Item `219-instruction-library-teaches-defaults-with-reasons` wanted `bc-prompting-agents` and `AGENTS.md` Spirit to teach one shape for a flexible rule (purpose, default, when to deviate and the one-line cost note) and name the two kinds that stay hard. Its pressure test failed: with the wording and one retry, the stranger model still wrote report-format and count rules without a usable exception or cost note, in both the code-project and research-vault fixtures. The block rewrites and overlay contract from the same item passed and landed; this part did not.
Done when: an authoring wording (or a template or worked example) makes the stranger model write the first two rules of each fixture as defaults with a reason, a way out and the cost note, while the destructive-action rule stays hard; blind and with-rule results recorded; `AGENTS.md` Spirit names the shape only after that passes.
Stage: next
Blocked by: nothing
Kind: docs
Source: item 219 pressure results, `concepts/bc-prompting-agents/tests/pressure-defaults-with-reasons-results-2026-12-10.md` (code-rules, vault-rules); owner choice 2026-12-10 (inbox question 2026-12-10-1106, option b)
Who else runs this: a code project writing rules for its agents; a research notes vault writing citation and sourcing rules.
Planned: bc-plan-to-pipeline 2026-12-10
Dependencies: none new
Plan review: reviewer (anthropic/claude-opus-5-5), approve with notes, notes folded in 2026-12-10
Planned by: pi · anthropic/claude-opus-5-5

## Requirements

- **New approach, not another template.** Both tried wordings were fill-in templates (`33e06739`; the house-shape hunk of `cd92a8e4` already gave "Default to [action] to prevent [failure]. If [...], [...] and name the concrete cost in one line."). With them, the model still wrote rigid recipes ("Use a one-page report", "Compare three independent samples") or scarcity fallbacks ("where possible", "report the limitation") with no trigger to depart and no cost note (`concepts/bc-prompting-agents/tests/pressure-defaults-with-reasons-results-2026-12-10.md`).
- **Contrastive worked example.** Add to `concepts/bc-prompting-agents/body/SKILL.md`, after the altitude principles, a short example from an unrelated domain (for example a facility shift handover): two rigid rules rewritten as defaults (purpose, ordinary default, a concrete trigger where following it makes the outcome worse, the alternative, one sentence naming the cost avoided), next to one hard rule that stays hard. To show transfer rather than copying, the example uses no count of three and no loss of originals or source records (its hard rule is, for example, never overwriting a shared configuration without a copy). Before the example: triage first (format and count rules are usually defaults; irreversible harm, or a rule agents predictably talk themselves out of, stays hard, pointing to the existing passage on rationalization in that skill rather than starting a second list; hard wording anywhere else needs a recorded stranger-model failure), then a readback test: could a future reader follow the default on an ordinary day, recognise when it would make things worse, take the named alternative, and know where to write the cost? "Where possible" and "report the missing input" fail the readback.
- **Spirit only after a pass.** `AGENTS.md` Spirit names the shape only after both with-rule fixtures pass, as a short name plus a link to the new `bc-prompting-agents` section, so the shape has one home.

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Worker build with pressure tests (6–19 min each) | 1 | one worker, one step | its own lane | other lanes of the same drain |
| Review round (1–3 min each) | 1, plus a fix-only re-review if it blocks | `bc-code-review` stop rule | with the drain's other items | integration of other lanes |
| Local full gate (about 7 min) | 1 | once on the integrated tree | with every item landed in the same drain | closeout bookkeeping |

## Notes

- The failed wording is on branch `pi-subagents/219-defaults-library-2e217cce-01ccb35-29b5-s0-t0`, commit `33e06739` and the house-shape hunk of `cd92a8e4`. Start from the fixtures in `concepts/bc-prompting-agents/tests/pressure-defaults-with-reasons.md`.

- 2026-12-10 pressure result: **ready to drop**. Both blind and initial with-rule fixtures failed. The wording-only retry passed code but failed the research vault: the citation rule lacked a cost note, and the source-count rule did not specify a one-line note. Removed the candidate; no Spirit sentence or runtime change landed. [Graded evidence](../../concepts/bc-prompting-agents/tests/pressure-defaults-with-reasons-results-2026-12-10.md#contrastive-authoring-example-outcomes).

## Steps

- [ ] **Write and pressure-test the contrastive authoring example.** Blocked by: nothing. Write the example above. Reuse the unchanged fixtures and grading in `concepts/bc-prompting-agents/tests/pressure-defaults-with-reasons.md` (`code-rules` and `vault-rules`); before running, write a rubric addendum at the top of the dated results file (the failure markers "where possible" and "report the missing input"; a cost note means the rule tells the reader, when departing, to write one line naming the concrete cost avoided; the with-rule `team-rules.md` must not reuse the example's wording or numbers beyond what the fixture prompt states), and record the SHA-256 of the fixture file and the addendum there. Each fixture once blind (skill and candidate paths hidden, transcript checked for reads) and once with the rule, on the model in `~/.config/agent-concepts/pressure-test.json`; grade the saved `team-rules.md`, not the chat. Pass: in each with-rule file, both soft rules carry the incident-specific default and reason, an actionable trigger plus alternative, and the one-line cost note; the destructive rule stays hard with its reason; the vault file imports no software rituals. One wording-only retry is allowed. If both with-rule fixtures pass, add one sentence naming the shape to `AGENTS.md` Spirit. Record results in a dated `concepts/bc-prompting-agents/tests/pressure-defaults-with-reasons-results-<date>.md` and update `CONCEPT.md` (design note, status frontmatter). Done when lint has 0 ERRORs and either both with-rule fixtures pass (Spirit sentence added), or the item is ready to drop: the example is removed again, the evidence recorded, and the artifact says so; a blind arm that already passes both fixtures also means drop (nothing to improve); a fixture whose blind arm passes is a control, and the with-rule pass must come from the other fixture. Out of scope: the landed 219 runtime blocks and overlay contract, changing fixtures after results, mandating the format or count rules themselves.

## Outcome

Dropped 2026-12-10: the contrastive worked example (a third approach after the two templates of item 219) did not hold on Terra low. Blind 0/2, first with-rule 0/2, one wording retry 1/2: the code fixture passed, but in the research vault the citation rule still had no cost note ("explain the gap"). The candidate was removed; no skill text or `AGENTS.md` Spirit sentence landed. Evidence: `concepts/bc-prompting-agents/tests/pressure-defaults-with-reasons-results-2026-12-10.md` (contrastive-authoring section). What remains: the rules agents write still come out as rigid recipes; reopen only with a new mechanism (for example a post-write checker), not a further wording of the same instruction.
