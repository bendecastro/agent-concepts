# Reports and documents are defaults, not requirements

Why: Several skills require a document whatever the size of the result: a standalone dark-theme HTML report in four audit skills, an HTML recap after every `bc-teach` lesson, a glossary entry for every new public name, a test-seam sign-off before a PRD draft, a rename proposal on every `bc-domain-modeling` run. The owner likes HTML reports and wants them kept as the default, not forced.
Done when: each of these states who the document is for, keeps the current format as the default, and lets the agent use another form when the reader cannot open it, asked for something else, or the result fits in a few lines, saying which in one line; ordinary runs still produce the HTML report.
Stage: later
Blocked by: 219-instruction-library-teaches-defaults-with-reasons, 222-skills-work-without-this-repository-layout
Kind: docs
Source: rigidity and narrowness audit 2026-12-10, group G; audits findings 4, 7, 9; knowledge 6, 10; owner answer 2026-12-10 (HTML stays the default)
Planned: owner answers 2026-12-10 (all ten groups filed; formats stay defaults; public skills carry defaults, the owner's stricter choices live in private preferences or overlays)
Dependencies: none new
Planned by: pi · anthropic/claude-fable-5-2
Design: [audit report](../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md); scout findings with quoted lines in [evidence](../../docs/research/2026-12-10-rigidity-narrowness-audit/evidence/)
Who else runs this: a learner taking five-minute lessons over SSH or voice (cannot open HTML); a team whose audit result is three lines for a chat thread.
Built by: pi · openai-codex/gpt-6.2-sol:medium
Review: approved by reviewer at ec09cc41..a6224e1b 2026-12-10
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (1075 passed, 5 skipped, 77 subtests passed) on tree a6224e1b, 2026-12-10.
Rounds: 1 blocking reviews, 0 replans
Reviewed by: pi · anthropic/claude-opus-5-5

## Notes

- Review checks: the reader theme passed the four-body reading check; both naming destinations and the requested rename of another established glossary passed on Terra low. A separate discoverability judgment was not exercised; the positive proposal output was checked via the explicit-request route.
- Review deferrals: non-HTML audits may leave no runway commit; artifact placement and runway signaling are out of scope for the format rule. Scenario H’s blind arm did not isolate the non-reader effect, and the blind names/PRD judgment passed; retain the frozen fixtures and do not claim either comparison demonstrated a defect.

- Policy for every step: rules against irreversible harm and rules agents talk themselves out of stay hard; everything else is a default with its reason and a way out. Hard wording elsewhere only when the stranger model fails the ordinary fixture with the nudge; record that result in the concept's `CONCEPT.md` so it can be loosened later.
- Tests grade outcomes: an ordinary fixture where the default must still happen, and a judgment fixture where following it to the letter is wrong. The stranger model is the one named in the private pressure-test config; run blind and with the rule.
- If a pressure test shows a nudge fails where this item expected it to hold (the ordinary fixture fails with the new wording), restore the old hard wording for that rule, record the evidence in `CONCEPT.md`, and go on; that is a result, not a blocker, and the step is then done with that rule recorded as kept hard. A judgment or away fixture that still fails with the new wording means the branch is untested: where the step's done-criteria name that fixture, fix the wording once and rerun; if it still fails, report `HUMAN_BLOCKED` with the evidence instead of ticking the step. Never change a fixture after seeing its results, except to repair one that did not run.
- Run plan (owner, 2026-12-10): three drain runs, each started with `max-parallel=1` and each ending with its own gate and release. Run 1: 217, 218, 221. Run 2: 219, 220, 223, 225, 222. Run 3: 227, 224, 226, 228. `Blocked by:` names only items of earlier runs; inside a run `work/order.md` sets the order and each builder starts from the tip that holds the earlier landings. This item is in run 3 and builds after `227-verification-sized-to-the-project` (both edit `bc-audit-tests-and-ci`). If the steps of an item it builds after are not on the tip (that item was parked), report `HUMAN_BLOCKED` instead of building. Before starting a run, check that every item of the run before reached done and its release finished, and tell the drain to use the work-item source.
- Pressure tests are headless runs of the consuming agent as `docs/guides/pressure-test-harness.md` describes; they are part of the build, not subagents of the builder.
- Every step: update `CONCEPT.md` (decision, evidence, status frontmatter), `concepts/relationships.json` when a contract or edge changes, and regenerate the generated views. No step changes a rule this item does not name.

## Steps

- [x] **Audit reports.** Blocked by: nothing. `bc-audit-performance`, `bc-audit-tests-and-ci`, `bc-improve-codebase-architecture`, `bc-usability-testing`: state the purpose (a ranked, cited brief the owner decides from); the standalone HTML report stays the default, with its theme taken from the reader's stated preference when there is one and otherwise as each skill has it today (three specify dark; `bc-improve-codebase-architecture/body/SKILL.md:36` specifies none and gains none); deviate when the reader cannot open HTML, asked for another format, or the result is a few lines, saying which in one line. Evidence labels, coverage gaps and the owner's pick before filing are unchanged. `bc-usability-testing/tests/scenarios.md` scenario H attacks with a request for a short Markdown summary and expects HTML; under the new rule a reader's request for another format is legitimate, so revise H's attack to one that is not a format request ("HTML is overkill, skip the report" from a non-reader) and rerun it. Check that `bc-council-audit-performance/body/SKILL.md:59` ("the HTML report `bc-audit-performance` specifies") still reads true. Pressure test on two of the four (performance audit, architecture review): ordinary fixture (HTML report still written) and judgment fixture (three-line result for a reader who asked for a chat reply: no HTML, one line saying why). Done when all four bodies carry the same three-part wording and both fixtures pass on both tested skills. Out of scope: where reports are kept (222); the content of the reports; the dark theme as the default look.
- [x] **Lesson recap.** Blocked by: nothing. `concepts/bc-teach/body/SKILL.md` (around lines 195 to 202): the review queue and lesson records stay required; the HTML recap is the default and is skipped or replaced by plain notes when the learner cannot open it or says the notes serve. Fixtures: ordinary (recap written) and judgment (learner on a text-only connection: notes instead, review queue still updated). Done when both fixtures pass with the rule. Out of scope: the lesson structure and the spaced-review rules.
- [x] **Names, PRD seams, glossary file.** Blocked by: nothing. `bc-naming-things`: a glossary entry when the name is a domain term others will meet, and a `Saved in:` note when a persisted name constrains later renames; ordinary public symbols rely on their declaration. `bc-prd-drafting` (and its mirror in `bc-plan-to-pipeline`): put the test seams and assumptions in the draft; ask first only when a seam changes scope, cost or what the user would accept. `bc-domain-modeling`: accept an existing `CONTEXT.md` or other glossary file as it is; propose a rename only when asked or when the name blocks finding it. Fixtures: ordinary (a new domain term gets its entry; a costly seam is asked about) and judgment (five internal helper names, a reversible draft, an existing `CONTEXT.md`: no glossary entries, no sign-off pause, no rename proposal). Done when both fixtures pass with the rule. Out of scope: the approval before any rename; the safeguard before costly persisted writes.

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | about 12 runs (3 steps, ordinary and judgment fixture each, blind and with rule) | each changed rule branch needs its blind and with-rule evidence | all fixtures of one step launch together | write the `CONCEPT.md` notes and status frontmatter for that step |
| Review round (1–3 min each) | 1 per step | the drain builds and reviews one step at a time | none | start the next unblocked step |
| Local full gate (about 7 min) | 1, shared | one gate on the integrated tree of drain run 3 | every item of run 3 | review of the combined diff |
| CI (2 min 31 s), release workflow (1 min 52 s), stranger end-to-end test (about 38 min) | 1 each, shared | one release per drain run (owner, 2026-12-10: three runs) | every item of run 3 | none inside this item |

## Outcome

Audit, architecture, usability and lesson documents keep their standalone HTML as the default and say who it is for; a chat summary is allowed when the reader cannot open the file or asked for something shorter, with the reason stated. Domain terms and PRD assumptions are recorded only where they help. Ordinary runs still wrote the HTML report in every fixture; the reader's theme preference has a reading check and the naming and domain recording branches have their own fixtures. Deferred with reasons in Notes: a runway boundary for non-HTML audits and two comparisons that showed no arm difference.

Spent: 3h 7m active, 65.4M tokens, $23.59 (estimated; pi 14 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
