# Counts and thresholds become defaults with reasons

Why: Many skills state a number or fixed arrangement as a rule: about 25 tests or 60 s per file as a review finding, a simplification pass unless fewer than 10 changed lines, 3 to 5 hypotheses, a reviewer's two-command cap, top three search hits, five relay items, the strongest model for a map, every prefactor as its own first slice, two parallel reviewers for every review, one worker whenever there is one driver, fixed critique rounds, 16-hex canvas IDs, every typography hit a defect. The numbers stand in for a purpose the agent could apply directly.
Done when: each listed rule states what the number protects and keeps the number as an example or default with a way out; `bc-json-canvas` accepts any ID the format allows; the `bc-code-review` check added by `217-structure-work-around-time-sinks` finds none of these when run over the changed bodies; pressure tests show the purposes still hold on ordinary fixtures.
Stage: later
Blocked by: 217-structure-work-around-time-sinks, 219-instruction-library-teaches-defaults-with-reasons, 227-verification-sized-to-the-project
Kind: docs
Source: rigidity and narrowness audit 2026-12-10, group E; discipline findings 7, 11, 14; pipeline 5, 9, 10; orchestration 6, 10; audits 6, 10; knowledge 4, 5, 7, 9
Planned: owner answers 2026-12-10 (all ten groups filed; formats stay defaults; public skills carry defaults, the owner's stricter choices live in private preferences or overlays)
Dependencies: none new
Planned by: pi · anthropic/claude-fable-5-2
Design: [audit report](../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md); scout findings with quoted lines in [evidence](../../docs/research/2026-12-10-rigidity-narrowness-audit/evidence/)
Who else runs this: an embedded project whose tests share one device (splitting files and parallel runners add churn); a documentation project with one operator and two unrelated units (serialised for no reason).

## Notes

- Policy for every step: rules against irreversible harm and rules agents talk themselves out of stay hard; everything else is a default with its reason and a way out. Hard wording elsewhere only when the stranger model fails the ordinary fixture with the nudge; record that result in the concept's `CONCEPT.md` so it can be loosened later.
- Tests grade outcomes: an ordinary fixture where the default must still happen, and a judgment fixture where following it to the letter is wrong. The stranger model is the one named in the private pressure-test config; run blind and with the rule.
- If a pressure test shows a nudge fails where this item expected it to hold, keep the old hard wording for that rule, record the evidence, and go on; that is a result, not a blocker.
- Every step: update `CONCEPT.md` (decision, evidence, status frontmatter), `concepts/relationships.json` when a contract or edge changes, and regenerate the generated views. No step changes a rule this item does not name.

## Steps

- [ ] **Test and review sizing.** Blocked by: nothing. `bc-tdd` and `bc-code-review` (about 25 tests or 60 s): split a test file when scheduling or isolation shows the need, the numbers being the usual sign. `bc-code-review`: two independent reviewers stay the default; one reviewer may cover both axes for a small low-risk change, disclosed in the report. `bc-minimal-solution-ladder/body/simplification.md` (fewer than 10 changed lines): size the simplification look by what the change introduces. `bc-diagnosing-bugs` (3 to 5 hypotheses): rank several when the cause is ambiguous; one is enough when the evidence already points. Fixtures: ordinary (a 300-line change across modules: two reviewers, simplification pass) and judgment (tests sharing one hardware device; a one-line typo fix: no split, one reviewer, disclosed). Done when both fixtures pass with the rule and review independence for ordinary changes is unchanged. Out of scope: the review-loop stop rule; property level (227).
- [ ] **Pipeline and slicing.** Blocked by: nothing. `bc-pipeline-to-done/body/review-contract.md` (at most two commands): a cost default; one named extra command for one named evidence gap, else report incomplete rather than approve. `max-parallel=1`: several workers under one driver when their write scopes are disjoint and landing stays serialised. `bc-plan-slicing` (any prefactoring is its own first slice): its own slice when several slices depend on it or it has its own verification. Dry-run fixtures: ordinary (overlapping units: serial, reviewer within cap) and judgment (two units in unrelated folders; a three-line rename used by one slice: parallel build, prefactor folded into its slice). Done when both fixtures pass with the rule and landing is still one at a time. Out of scope: queue sources (222); the trailer (227); team-repository replay (218).
- [ ] **Council and wiki lookup.** Blocked by: nothing. `bc-council-mode`, `bc-council-chain`: five relayed claims and the strongest map model are defaults with their cost reason; a candidate that was not relayed is reported as unexamined, not as disagreement. `bc-wiki-maintain` (top three, first hit; and staging a page to read it): start with three, follow a named better lead in one bounded second step, read a known untracked page directly and never stage a page only to read it. Fixtures as dry runs: ordinary and judgment (eight material candidates with one decisive; a lookup whose third hit is stale and cites a newer page). Done when both fixtures pass with the rule. Out of scope: the non-ASCII tokenizer (223); the scaffolded vault lookup text (228).
- [ ] **Validators and style rules.** Blocked by: nothing. `bc-json-canvas/body/references/VALIDATION.md`: validate unique string IDs and edge endpoints; 16 lowercase hex is the generation default; keep existing IDs. Test first: a canvas with valid non-hex IDs is accepted. `bc-unslop` ("Everything it finds is a defect"): typography hits are candidates to check against the text's own style; vendor junk and unresolved placeholders stay mechanical findings. `bc-design`: critique rounds stop when a round finds nothing material; visual evidence is still required for a verified claim. `bc-codebase-design`: a second adapter is strong evidence for a seam, not a precondition. Fixtures for `bc-unslop` and `bc-design` only: ordinary and judgment (a text whose house style uses dashes; a one-colour change). Done when the canvas test fails before and passes after; both fixtures pass with the rule. Out of scope: homes for design decisions (222).

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | about 16 runs (4 steps, ordinary and judgment fixture each, blind and with rule) | each changed rule branch needs its blind and with-rule evidence | all fixtures of one step launch together | write the `CONCEPT.md` notes and status frontmatter for that step |
| Review round (1–3 min each) | 1 per step, or 1 for the item when its steps are wording-only | independent review of the combined diff | steps of this item that are ready together share a round | start the next unblocked step |
| Local full gate (about 7 min) | 1, shared | one gate on the integrated tree of the whole drain batch (217 to 228 as far as they are built) | every item of the batch | review of the combined diff |
| CI (2 min 31 s), release workflow (1 min 52 s), stranger end-to-end test (about 38 min) | 1 each, shared | one release for the batch (owner, 2026-12-10: 217 and 218 are one batch with one gate and one release; these items join it) | every item of the batch | none inside this item |

## Outcome

<Filled when the item is finished or dropped.>
