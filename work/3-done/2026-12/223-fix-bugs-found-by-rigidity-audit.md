# Fix the plain bugs the rigidity audit found

Why: The audit met defects that are neither rigid nor narrow wording: the wiki search tokenizer keeps only ASCII letters, `bc-seo` ranks by revenue for sites with no commercial goal, an open `bc-self-improve` report about one project blocks a review of another, and two stale or contradictory lines.
Done when: the wiki search matches accented, Cyrillic and Japanese queries; `bc-seo` ranks against the site's agreed outcome; `bc-self-improve` surfaces open decisions and proceeds on unrelated scope; `index.md` (herdr) and `bc-plan-to-pipeline` (slicing approval) no longer contradict their sources.
Stage: next
Blocked by: 218-fix-narrow-rules-and-plan-for-strangers
Kind: bug
Source: rigidity and narrowness audit 2026-12-10, group J; knowledge findings 1, 12; discipline 13; Other sections
Planned: owner answers 2026-12-10 (all ten groups filed; formats stay defaults; public skills carry defaults, the owner's stricter choices live in private preferences or overlays)
Dependencies: none new
Planned by: pi · anthropic/claude-fable-5-2
Design: [audit report](../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md); scout findings with quoted lines in [evidence](../../docs/research/2026-12-10-rigidity-narrowness-audit/evidence/)
Who else runs this: a Japanese or Russian project wiki (queries return nothing today); a public library or government site using the SEO skill.
Built by: pi · openai-codex/gpt-6.2-sol:medium
Review: approved by reviewer at cdcb81f9..ca0696f2 2026-12-10
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (1041 passed, 5 skipped, 74 subtests passed) on tree 703f3c6b, 2026-12-10.
Rounds: 1 blocking reviews, 0 replans
Reviewed by: pi · anthropic/claude-opus-5-5

## Notes

- Policy for every step: rules against irreversible harm and rules agents talk themselves out of stay hard; everything else is a default with its reason and a way out. Hard wording elsewhere only when the stranger model fails the ordinary fixture with the nudge; record that result in the concept's `CONCEPT.md` so it can be loosened later.
- Tests grade outcomes: an ordinary fixture where the default must still happen, and a judgment fixture where following it to the letter is wrong. The stranger model is the one named in the private pressure-test config; run blind and with the rule.
- If a pressure test shows a nudge fails where this item expected it to hold (the ordinary fixture fails with the new wording), restore the old hard wording for that rule, record the evidence in `CONCEPT.md`, and go on; that is a result, not a blocker, and the step is then done with that rule recorded as kept hard. A judgment or away fixture that still fails with the new wording means the branch is untested: where the step's done-criteria name that fixture, fix the wording once and rerun; if it still fails, report `HUMAN_BLOCKED` with the evidence instead of ticking the step. Never change a fixture after seeing its results, except to repair one that did not run.
- Run plan (owner, 2026-12-10): three drain runs, each started with `max-parallel=1` and each ending with its own gate and release. Run 1: 217, 218, 221. Run 2: 219, 220, 223, 225, 222. Run 3: 227, 224, 226, 228. `Blocked by:` names only items of earlier runs; inside a run `work/order.md` sets the order and each builder starts from the tip that holds the earlier landings. This item is in run 2 and builds after `219-instruction-library-teaches-defaults-with-reasons` (219 rewords the overlay line in `bc-self-improve`). If the steps of an item it builds after are not on the tip (that item was parked), report `HUMAN_BLOCKED` instead of building. Before starting a run, check that every item of the run before reached done and its release finished, and tell the drain to use the work-item source.
- Pressure tests are headless runs of the consuming agent as `docs/guides/pressure-test-harness.md` describes; they are part of the build, not subagents of the builder.
- Every step: update `CONCEPT.md` (decision, evidence, status frontmatter), `concepts/relationships.json` when a contract or edge changes, and regenerate the generated views. No step changes a rule this item does not name.
- Drain note (2026-12-10, drain 217-236): built before 219 under the drain's replan latitude; the three-run plan was superseded by one drain with one release (owner answer 1a). The overlap with 219 is the `bc-self-improve` overlay line only (file-level, look-ahead A); 219's worker builds on this item's wording from the tip.

## Steps

- [x] **Wiki search accepts non-ASCII text.** Blocked by: nothing. `concepts/bc-wiki-maintain/body/wiki_search.py` line 26: `TOKEN_RE` is `[A-Za-z0-9]+`, so `решение` and `顧客検索` tokenize to nothing. Test first (watch it fail): fixtures for accented Latin (`café`), Cyrillic and Japanese pages and queries. Then tokenize on Unicode letters and digits with one normalisation (NFKC, casefold) applied to pages and queries alike; for text without word spaces, fall back to a bounded literal substring match. Done when the new tests fail before and pass after, existing search tests pass, and a Cyrillic and a Japanese query each return the page that contains them. Out of scope: stemming, ranking changes, a new dependency (standard library only).
- [x] **SEO ranks by the agreed outcome.** Blocked by: nothing. `concepts/bc-seo/body/SKILL.md` (around lines 81 to 83): rank recommendations against the outcome established in the scope question (revenue is one example); give a directional estimate when a number would be invented. Done when the revenue-first sentence is gone and the ranking line names the agreed outcome. Reading check (one sentence, nothing to weigh). Out of scope: the rest of the SEO skill.
- [x] **Self-improve proceeds on unrelated scope.** Blocked by: nothing. `concepts/bc-self-improve/body/SKILL.md`: an open earlier report is shown with its path; the new review proceeds when its scope does not depend on those proposals, and waits only when it does. Keep the carry-over itself. Pressure test: ordinary fixture (open report on the same skill: still waits) and unrelated fixture (open report on another project: proceeds and lists the open one). Done when both fixtures pass with the rule; results recorded in the concept's `tests/`. Out of scope: changing what a report contains or where it is filed.
- [x] **Stale lines.** Blocked by: nothing. `index.md` lines 48 and 187 say the herdr body is "vendored verbatim", while `concepts/herdr/body/UPSTREAM.md` says no copy is kept: replace with "referenced upstream, not vendored (see `concepts/herdr/body/UPSTREAM.md`)". `concepts/bc-plan-to-pipeline/body/SKILL.md` lines 22 and 94 say slicing never waits for approval, while step 7 (line 82) waits when the user asked in this request to review the slices first: make lines 22 and 94 say what step 7 says. Done when the three planner lines agree, both index lines match `UPSTREAM.md`, and lint passes. Out of scope: any behaviour change in the planner.

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | 4 runs (self-improve carry-over: ordinary and unrelated-scope fixture, blind and with rule) | each changed rule branch needs its blind and with-rule evidence | all fixtures of one step launch together | write the `CONCEPT.md` notes and status frontmatter for that step |
| Review round (1–3 min each) | 1 per step | the drain builds and reviews one step at a time | none | start the next unblocked step |
| Local full gate (about 7 min) | 1, shared | one gate on the integrated tree of drain run 2 | every item of run 2 | review of the combined diff |
| CI (2 min 31 s), release workflow (1 min 52 s), stranger end-to-end test (about 38 min) | 1 each, shared | one release per drain run (owner, 2026-12-10: three runs) | every item of run 2 | none inside this item |

## Outcome

Wiki search matches accented, Cyrillic and Japanese terms (NFKC + casefold; substring fallback only for CJK after review), SEO ranks by the agreed outcome and refuses invented figures, self-improve no longer blocks unrelated reviews on open reports, and stale Herdr/slicing index lines were fixed. Built before 219 under the drain's replan latitude (recorded in Notes).

Spent: 2h 16m active, 58.7M tokens, $16.99 (estimated; pi 11 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
