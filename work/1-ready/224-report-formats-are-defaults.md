# Reports and documents are defaults, not requirements

Why: Several skills require a document whatever the size of the result: a standalone dark-theme HTML report in four audit skills, an HTML recap after every `bc-teach` lesson, a glossary entry for every new public name, a test-seam sign-off before a PRD draft, a rename proposal on every `bc-domain-modeling` run. The owner likes HTML reports and wants them kept as the default, not forced.
Done when: each of these states who the document is for, keeps the current format as the default, and lets the agent use another form when the reader cannot open it, asked for something else, or the result fits in a few lines, saying which in one line; ordinary runs still produce the HTML report.
Stage: next
Blocked by: 219-instruction-library-teaches-defaults-with-reasons, 222-skills-work-without-this-repository-layout
Kind: docs
Source: rigidity and narrowness audit 2026-12-10, group G; audits findings 4, 7, 9; knowledge 6, 10; owner answer 2026-12-10 (HTML stays the default)
Planned: owner answers 2026-12-10 (all ten groups filed; formats stay defaults; public skills carry defaults, the owner's stricter choices live in private preferences or overlays)
Dependencies: none new
Planned by: pi · anthropic/claude-fable-5-2
Design: [audit report](../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md); scout findings with quoted lines in [evidence](../../docs/research/2026-12-10-rigidity-narrowness-audit/evidence/)
Who else runs this: a learner taking five-minute lessons over SSH or voice (cannot open HTML); a team whose audit result is three lines for a chat thread.

## Notes

- Policy for every step: rules against irreversible harm and rules agents talk themselves out of stay hard; everything else is a default with its reason and a way out. Hard wording elsewhere only when the stranger model fails the ordinary fixture with the nudge; record that result in the concept's `CONCEPT.md` so it can be loosened later.
- Tests grade outcomes: an ordinary fixture where the default must still happen, and a judgment fixture where following it to the letter is wrong. The stranger model is the one named in the private pressure-test config; run blind and with the rule.
- If a pressure test shows a nudge fails where this item expected it to hold, keep the old hard wording for that rule, record the evidence, and go on; that is a result, not a blocker.
- Every step: update `CONCEPT.md` (decision, evidence, status frontmatter), `concepts/relationships.json` when a contract or edge changes, and regenerate the generated views. No step changes a rule this item does not name.

## Steps

- [ ] **Audit reports.** Blocked by: nothing. `bc-audit-performance`, `bc-audit-tests-and-ci`, `bc-improve-codebase-architecture`, `bc-usability-testing`: state the purpose (a ranked, cited brief the owner decides from); the standalone HTML report stays the default, with its theme taken from the reader's stated preference when there is one and dark otherwise; deviate when the reader cannot open HTML, asked for another format, or the result is a few lines, saying which in one line. Evidence labels, coverage gaps and the owner's pick before filing are unchanged. Pressure test on two of the four (performance audit, architecture review): ordinary fixture (HTML report still written) and judgment fixture (three-line result for a reader who asked for a chat reply: no HTML, one line saying why). Done when all four bodies carry the same three-part wording and both fixtures pass on both tested skills. Out of scope: where reports are kept (222); the content of the reports; the dark theme as the default look.
- [ ] **Lesson recap.** Blocked by: nothing. `concepts/bc-teach/body/SKILL.md` (around lines 194 to 195): the review queue and lesson records stay required; the HTML recap is the default and is skipped or replaced by plain notes when the learner cannot open it or says the notes serve. Fixtures: ordinary (recap written) and judgment (learner on a text-only connection: notes instead, review queue still updated). Done when both fixtures pass with the rule. Out of scope: the lesson structure and the spaced-review rules.
- [ ] **Names, PRD seams, glossary file.** Blocked by: nothing. `bc-naming-things`: a glossary entry when the name is a domain term others will meet, and a `Saved in:` note when a persisted name constrains later renames; ordinary public symbols rely on their declaration. `bc-prd-drafting` (and its mirror in `bc-plan-to-pipeline`): put the test seams and assumptions in the draft; ask first only when a seam changes scope, cost or what the user would accept. `bc-domain-modeling`: accept an existing `CONTEXT.md` or other glossary file as it is; propose a rename only when asked or when the name blocks finding it. Fixtures: ordinary (a new domain term gets its entry; a costly seam is asked about) and judgment (five internal helper names, a reversible draft, an existing `CONTEXT.md`: no glossary entries, no sign-off pause, no rename proposal). Done when both fixtures pass with the rule. Out of scope: the approval before any rename; the safeguard before costly persisted writes.

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | about 12 runs (3 steps, ordinary and judgment fixture each, blind and with rule) | each changed rule branch needs its blind and with-rule evidence | all fixtures of one step launch together | write the `CONCEPT.md` notes and status frontmatter for that step |
| Review round (1–3 min each) | 1 per step, or 1 for the item when its steps are wording-only | independent review of the combined diff | steps of this item that are ready together share a round | start the next unblocked step |
| Local full gate (about 7 min) | 1, shared | one gate on the integrated tree of the whole drain batch (217 to 228 as far as they are built) | every item of the batch | review of the combined diff |
| CI (2 min 31 s), release workflow (1 min 52 s), stranger end-to-end test (about 38 min) | 1 each, shared | one release for the batch (owner, 2026-12-10: 217 and 218 are one batch with one gate and one release; these items join it) | every item of the batch | none inside this item |

## Outcome

<Filled when the item is finished or dropped.>
