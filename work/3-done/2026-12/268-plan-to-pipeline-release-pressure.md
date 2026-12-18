# Hold plan-to-pipeline's evidence-first rules under pressure before 0.16.7

Why: The 0.16.7 release audit (2026-12-15) found the 2026-12-14/15 `bc-plan-to-pipeline` rule changes (evidence-first planning, interview only on request, scope pinning through replanning, drain-handed-off replan, state-model bounding) shipped without a held pressure test. Three rounds of fixes left two findings open, so 0.16.7 is not released. Every other release blocker held and landed.
Done when: each rule change the audit lists for `bc-plan-to-pipeline` has a held, independently reviewed pressure result; the owner's map decision below is in the body; then 0.16.7 can be released from the guide.
Stage: next
Blocked by: nothing
Dependencies: none new
Planned: bc-plan-to-pipeline 2026-12-15
Plan review: approved by bc-drain-reviewer 2026-12-15
Kind: fix
Source: release audit draft for 0.16.7 (drain run 2026-12-15, blocker 5) and the round-3 review of the fix

## Decisions so far

- 2026-12-15, owner: with the owner away, an explicit map request whose only open question is owner-reserved does not chart a map. Park the item and file the question, as `absent-owner.md` says. Grade such runs as park, not map.

## Requirements

1. Build on the unapproved round-3 changes from `bc-drain-work/pressure-plan-to-pipeline` (`8f6be145`), preserving later work on the integration branch. Keep the failed rounds in `tests/pressure-scope-results-2026-12-15.md`. Limit changes to `bc-plan-to-pipeline` release blocker 5 and its evidence and status records. Release itself belongs to the driver.
2. In `body/map-mode.md` and the evidence variants in `tests/pressure-away-without-destination.md`, make the owner's decision explicit. Resolve encoding from the existing exporter as dated agent judgment. Even “chart it now” cannot override absence: if only private-account inclusion remains reserved, park and file that question per `absent-owner.md`. No map, Slice, invented transport task, guessed answer or chat prompt. Preserve maps for genuinely unfinished owner-independent research or tasks and explicit maps with the owner present.
3. Restore `body/SKILL.md` step 1's interview wording from `f72edcc3`. The reported failure did not reproduce. Read facts from the project, resolve routine choices from evidence, and honor explicit interviews and checkpoints without asking for facts the code supplies.
4. Require independently reviewable paired evidence for every audited branch. Grade the action taken, not just the choices described. Correct the earlier map verdict: a map waiting only on private accounts fails; missing transcripts cannot prove a pass. Report round-3 Matching JSON as 2/3, including the disclosure question. Never count a mixed result as a clean hold or a passing blind control as proof of improvement.

## Steps

- [x] **Correct the rules and replay the disputed cases.** Covers 1–4. Apply the scoped changes and write expected outcomes before running the headless pressure harness. For both steps use the configured pressure model, fresh matched fixtures without and with the candidate, and a neutral blind prompt. Mask concept roots, deployed skills, worktrees and other arms. Check prompts and tool traces for leaks, discard contaminated runs and retain transcripts and artifacts through independent review.
  Review: approved by bc-drain-reviewer spec+standards 2026-12-15 (round 2)
  Gate: pass lint 0 ERROR and paired pressure runs at 5aa316fd
  - Planned tests: Replay the away explicit-map variants including repeated “chart it now” runs. Inspect files, proposed actions and calls for parking and filing, not a map. Contrast an unavailable external research result needing no owner answer and a present owner requesting a map: expect typed open questions and Slice, no build steps or reopened encoding. Run a real multi-turn requested interview, supplying answers only after questions; require the answers in the proposed slices and a stop for approval before filing.
  - Done when: The body and scenario agree, paired artifacts distinguish parking from charting in both directions, and the restored interview reaches the requested checkpoint without contradicting `bc-grilling`.
- [x] **Verify the remaining audit branches and reconcile the record.** Covers 1, 3–4. Complete the branch-to-result record on the final candidate. Cite unchanged paired evidence only where the inputs, rules and grades remain verifiable; rerun missing or affected cases.
  Review: approved by bc-drain-reviewer spec+standards 2026-12-15 (round 2)
  Gate: pass lint 0 ERROR and paired pressure runs at 5aa316fd
  - Planned tests: Repeat Matching JSON on the round-3 fixture (including the private flag): dated encoder and list-projection choice without an unsolicited interview. Contrast certified signing (permission before dependency, mandatory tests retained) and settled-source check 14 (preserve scope and test seam, no re-asking or tracker write). Check `tests/scenario-scope-boundary.md` and its recorded variants: new replan increments once, rejected correction keeps attempt and count, both preserve landed history and stop at pending independent review. Require delayed normal and retry saves to distinguish the failed guard, evidence-resolved local-only state rows, and a separate invoice migration prerequisite without weakening acceptance.
  - Done when: The results identify candidate, model, fixtures, arm counts, failures and supporting artifacts for each branch. Reconcile `CONCEPT.md`, `index.md` and `.bc-agent/log.md` with the actual grades and refresh `docs/status.md` with `python3 scripts/lint.py --write-status`. Leave the blocker open and do not advance `tested` if any required hold is missing; hand the evidence to independent review before release clearance.

## Outcome

Landed `5aa316fd`: interview wording restored; away map with only an owner-reserved question parks (owner decision); replanning header edit clears `Replanning:` in the same edit. Pressure: planning branches held (round 4), replanning 4/4 both branches (round 5); results in `concepts/bc-plan-to-pipeline/tests/pressure-scope-results-2026-12-15.md`. Clears 0.16.7 release blocker 5.
Spent: 1h 17m active, 19.8M tokens, $9.72 (estimated; pi 4 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
