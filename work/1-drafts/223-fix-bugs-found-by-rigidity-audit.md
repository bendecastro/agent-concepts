# Fix the plain bugs the rigidity audit found

Why: The audit met defects that are neither rigid nor narrow wording: the wiki search tokenizer keeps only ASCII letters, `bc-seo` ranks by revenue for sites with no commercial goal, an open `bc-self-improve` report about one project blocks a review of another, and two stale or contradictory lines.
Done when: the wiki search matches accented, Cyrillic and unsegmented-script queries (or documents the limit beside the command where it cannot); `bc-seo` ranks against the site's agreed outcome; `bc-self-improve` surfaces open decisions and proceeds on unrelated scope; `index.md` (herdr) and `bc-plan-to-pipeline` (slicing approval) no longer contradict their sources.
Stage: now
Blocked by: nothing
Kind: bug
Source: rigidity and narrowness audit 2026-12-10, group J; knowledge findings 1, 12; discipline 13; Other sections
Planned: owner answers 2026-12-10 (all ten groups filed; formats stay defaults; public skills carry defaults, the owner's stricter choices live in private preferences or overlays)
Dependencies: none new
Planned by: pi · anthropic/claude-fable-5-2
Design: [audit report](../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md); scout findings with quoted lines in [evidence](../../docs/research/2026-12-10-rigidity-narrowness-audit/evidence/)
Who else runs this: a Japanese or Russian project wiki (queries return nothing); a public library or government site using the SEO skill.

## Notes

- Policy for every step: rules against irreversible harm and rules agents talk themselves out of stay hard; everything else is a default with its reason and a way out. Hard wording elsewhere only when the stranger model fails the ordinary fixture with the nudge; record that result.
- Tests grade outcomes: an ordinary fixture where the default must still happen, and a judgment fixture where following it to the letter is wrong.

## Steps

- [ ] **Wiki search.** `bc-wiki-maintain/body/wiki_search.py` `TOKEN_RE` is `[A-Za-z0-9]+`; `решение` and `顧客検索` tokenize to nothing. Accept Unicode letters and digits with consistent normalisation; a bounded literal match for scripts without word spaces. Test first: failing fixtures for accented Latin, Cyrillic and Japanese.
- [ ] **SEO objective.** Rank recommendations against the outcome established in the scope question; a directional estimate when a number would be invented.
- [ ] **Self-improve carry-over.** Show open proposals with their paths; proceed when the new review's scope does not depend on them. Keep the carry-over itself (tested).
- [ ] **Stale lines.** `index.md` herdr entry; `bc-plan-to-pipeline/body/SKILL.md` lines 22 and 82.

## Outcome

<Filled when the item is finished or dropped.>
