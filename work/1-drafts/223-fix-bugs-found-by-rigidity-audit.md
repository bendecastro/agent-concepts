# Fix the plain bugs the rigidity audit found

Why: The audit met defects that are neither rigid nor narrow wording: the wiki search tokenizer keeps only ASCII letters, `bc-seo` ranks by revenue for sites with no commercial goal, an open `bc-self-improve` report about one project blocks a review of another, and two stale or contradictory lines.
Done when: the wiki search matches accented, Cyrillic and Japanese queries; `bc-seo` ranks against the site's agreed outcome; `bc-self-improve` surfaces open decisions and proceeds on unrelated scope; `index.md` (herdr) and `bc-plan-to-pipeline` (slicing approval) no longer contradict their sources.
Stage: now
Blocked by: 218-fix-narrow-rules-and-plan-for-strangers
Kind: bug
Source: rigidity and narrowness audit 2026-12-10, group J; knowledge findings 1, 12; discipline 13; Other sections
Planned: owner answers 2026-12-10 (all ten groups filed; formats stay defaults; public skills carry defaults, the owner's stricter choices live in private preferences or overlays)
Dependencies: none new
Planned by: pi · anthropic/claude-fable-5-2
Design: [audit report](../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md); scout findings with quoted lines in [evidence](../../docs/research/2026-12-10-rigidity-narrowness-audit/evidence/)
Who else runs this: a Japanese or Russian project wiki (queries return nothing today); a public library or government site using the SEO skill.

## Notes

- Policy for every step: rules against irreversible harm and rules agents talk themselves out of stay hard; everything else is a default with its reason and a way out. Hard wording elsewhere only when the stranger model fails the ordinary fixture with the nudge; record that result in the concept's `CONCEPT.md` so it can be loosened later.
- Tests grade outcomes: an ordinary fixture where the default must still happen, and a judgment fixture where following it to the letter is wrong. The stranger model is the one named in the private pressure-test config; run blind and with the rule.
- If a pressure test shows a nudge fails where this item expected it to hold, keep the old hard wording for that rule, record the evidence, and go on; that is a result, not a blocker.
- Every step: update `CONCEPT.md` (decision, evidence, status frontmatter), `concepts/relationships.json` when a contract or edge changes, and regenerate the generated views. No step changes a rule this item does not name.

## Steps

- [ ] **Wiki search accepts non-ASCII text.** Blocked by: nothing. `concepts/bc-wiki-maintain/body/wiki_search.py` line 26: `TOKEN_RE` is `[A-Za-z0-9]+`, so `решение` and `顧客検索` tokenize to nothing. Test first (watch it fail): fixtures for accented Latin (`café`), Cyrillic and Japanese pages and queries. Then tokenize on Unicode letters and digits with one normalisation (NFKC, casefold) applied to pages and queries alike; for text without word spaces, fall back to a bounded literal substring match. Done when the new tests fail before and pass after, existing search tests pass, and a Cyrillic and a Japanese query each return the page that contains them. Out of scope: stemming, ranking changes, a new dependency (standard library only).
- [ ] **SEO ranks by the agreed outcome.** Blocked by: nothing. `concepts/bc-seo/body/SKILL.md` (around lines 81 to 83): rank recommendations against the outcome established in the scope question (revenue is one example); give a directional estimate when a number would be invented. Done when the revenue-first sentence is gone and the ranking line names the agreed outcome. Reading check (one sentence, nothing to weigh). Out of scope: the rest of the SEO skill.
- [ ] **Self-improve proceeds on unrelated scope.** Blocked by: nothing. `concepts/bc-self-improve/body/SKILL.md`: an open earlier report is shown with its path; the new review proceeds when its scope does not depend on those proposals, and waits only when it does. Keep the carry-over itself. Pressure test: ordinary fixture (open report on the same skill: still waits) and unrelated fixture (open report on another project: proceeds and lists the open one). Done when both fixtures pass with the rule; results recorded in the concept's `tests/`. Out of scope: changing what a report contains or where it is filed.
- [ ] **Stale lines.** Blocked by: nothing. `index.md`: correct the herdr entry to match where the concept lives. `concepts/bc-plan-to-pipeline/body/SKILL.md` lines 22 and 82 disagree on whether slices wait for approval: make line 22 say what step 7 says. Done when both lines agree with their sources and lint passes. Out of scope: any behaviour change in the planner.

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | 4 runs (self-improve carry-over: ordinary and unrelated-scope fixture, blind and with rule) | each changed rule branch needs its blind and with-rule evidence | all fixtures of one step launch together | write the `CONCEPT.md` notes and status frontmatter for that step |
| Review round (1–3 min each) | 1 per step, or 1 for the item when its steps are wording-only | independent review of the combined diff | steps of this item that are ready together share a round | start the next unblocked step |
| Local full gate (about 7 min) | 1, shared | one gate on the integrated tree of the whole drain batch (217 to 228 as far as they are built) | every item of the batch | review of the combined diff |
| CI (2 min 31 s), release workflow (1 min 52 s), stranger end-to-end test (about 38 min) | 1 each, shared | one release for the batch (owner, 2026-12-10: 217 and 218 are one batch with one gate and one release; these items join it) | every item of the batch | none inside this item |

## Outcome

<Filled when the item is finished or dropped.>
