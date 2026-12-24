# Plans mark unproven assumptions and settle them first

Why: a planner can turn an untested premise into a build instruction. Even when the source explicitly required a probe, both stateless trial plans omitted its blocker and one put the probe after the build.
Done when: plan-changing assumptions are checked against evidence or marked unproven with a blocking “find out first” step and the consequences of each result. Unresolved decisions stay out of build work. The independent reader catches a guess stated as fact. The paired trials demonstrate the change, the council cases D1 (saved state) and D3 (one-shot check) hold twice each, and the step 4 and 7 regressions in requirements pass.
Stage: next
Held by: pi 2026-12-24-drain since 2026-12-24 15:55 UTC
Rounds: 1 blocking reviews, 1 replans
Replanning: the planner wording holds on everything but where the state line is saved (F and D3, 1 of 2 each after the wording round); accept that gap, plan once more or drop the planner step — decides: owner
Blocked by: 331-record-plan-and-build-drivers
Kind: feature
Source: the owner, 2026-12-24, while building item 333
Who else runs this: a batch export service probes a staging limit before choosing a batch size; a documentation team checks whether a publishing tool retains redirects before promising old URLs still work.
Planned: bc-draft-to-ready 2026-12-24
Dependencies: none new
Planned by: pi · openai-codex/gpt-6.3-astra:medium
Weight: keep guesses out of unattended work and fix a reproduced ordering failure → one rule at Map or plan, the state line and the step order each said once, and one line for the independent reader
State model: none, the plan and review remain prose; no new work-item status, stored field, writer or transition
Plan review: approved by bc-drain-reviewer (pi · anthropic/claude-opus-5-6:high) 2026-12-24, second check of the replan; the blocking findings are closed
Settled:
- The owner, 2026-12-24: close the gap across the pipeline, not only in the council skill. Planners mark each assumption the plan depends on as checked or unproven, unproven ones become "find out first" steps, and the plan review checks for them.
- The owner, 2026-12-24: fix the stateless case of `bc-draft-to-ready` here (see § Known failure to fix).

[Requirements, wording, tests and original evidence](requirements.md)

## Steps

- [ ] Mark assumptions and put probes before the work they decide
  - Blocked by: nothing.
  - Files: `concepts/bc-draft-to-ready/body/SKILL.md`; in its `tests/`: `council-investigation.md` (keep the historical comparison; add D3 and the note on D2), new `pressure-unproven-assumptions.md` and dated results; `concepts/bc-council-create-plan/tests/fixtures.sh` (new case D3 only); and shared records below. The unlanded candidate's test file supplies the prompts and fixtures (requirements § Which planner results carry over) and its results may be kept as history; its body text may not be reused.
  - Fail first: run D3 once on the old text. F and G already have a recorded miss on it. Then apply the four replacements in requirements § Planner and run the rows in § Which planner results carry over.
  - Done when: a builder reading the plan alone can identify the evidence or probe and tell what changes on each result; no dependent step can start before its probe. The planner and preservation rows meet requirements § Which runs must hold, and lint passes.
  - Out of scope: changing review, which state counts, state-table content, map eligibility or the council handoff format.
- [ ] Catch an unsupported premise before unattended handoff
  - Blocked by: Mark assumptions and put probes before the work they decide.
  - Files: `concepts/bc-code-review/body/SKILL.md`, new `tests/pressure-unproven-assumptions.md` in `concepts/bc-code-review/` with dated results, `concepts/relationships.json`, regenerated `concepts/bc-code-review/RELATIONSHIPS.md` and `concepts/bc-draft-to-ready/RELATIONSHIPS.md`, and shared records below.
  - Fail first: run R and A on the unchanged reader before the edit; record a missed unsupported premise, not merely absent terminology. Apply requirements § Reader and rerun with controls.
  - Done when: a fresh reader flags the unsupported premise and its consequence, leaves the properly conditional plan alone on that point and still returns an unmarked planner item unread. The relationship describes both checks; lint and the integrated gate pass.
  - Out of scope: a mandatory extra reviewer, a new stop rule, running the probe in review or extending approval authority.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Planner pressure tests (under 3 min 23 s for five dry runs) | 13; at most 30 | 1 old (D3) and 12 new (D1, D3, F, G, M, X twice each). If the old text passes D3: 1 more old run, and 2 of D2 if it passes again (16). A wording round repeats at most those 7 rows twice (14) | Old run first, then the new text together | Check shared records |
| Existing pressure tests (under 3 min 23 s for five dry runs) | 7; at most 19 | State A and B, Replan, survey e, h, k1 and k2 once each on the new text. If all fail: 7 repeats and 5 old runs (Replan and e are carried over) | Together, once the planner rows hold | Draft the results page |
| Reader pressure tests (under 3 min 23 s for five dry runs) | 12; at most 20 | R, A, C and U once on the old text and twice on the new. A wording round repeats at most those 4 rows twice (8) | Group by arm | Check generated edge and release text |
| Review round (1–3 min each) | 2 | Planner and reader rules, each before its step lands | Axes combined per step where allowed | Prepare the next step's evidence |
| Local full gate (about 7 min) | 1 | After cheap checks on integrated tree | Integrator shares with compatible items | Review saved results |

## Notes

- `331-record-plan-and-build-drivers` also changes `concepts/bc-draft-to-ready/body/SKILL.md`. Find anchors by quoted text after it lands, not by line number; preserve attribution. `333-council-create-plan-skill` is done. Both concepts guide planning or checking this item: freeze the pre-edit versions for comparison; a practice verdict never approves this item.
- Shared records per step: update the changed concept's `CONCEPT.md` (decision, provenance, test date/status and limits), its `index.md` entry, `.bc-agent/log.md`, `CHANGELOG.md` under Unreleased and generated `docs/status.md` via `python3 scripts/lint.py --write-status`; run `python3 scripts/lint.py` (zero errors). Read both relationship views before editing. Step 1 keeps existing producers, handoffs, loads and marker format; step 2 updates the reader's existing dependency as specified in requirements.
- Agent decision, 2026-12-24: keep one home and two independently testable outputs, plan then verdict. Cut duplicate rules: `bc-writing-plans` bans placeholders, not named checks; `bc-plan-slicing` allows a verifiable step with blockers; `bc-council-create-plan` already requires the investigation and `bc-council-challenge-plan` attacks wrong premises. No competing format, file-absence rule, new header or check script. `339-designs-show-three-awkward-cases` concerns proposals, not build ordering.

## Replan notes

### 2026-12-24

First replan, request drain-2026-12-24-a, input revision `323bbfd1`. The build of "Mark assumptions and put probes before the work they decide" stopped at its planned limit: one wording round, then every row must hold. Nothing landed; its diff and runs are kept.

| Row | Old text | First wording | After the wording round |
| --- | --- | --- | --- |
| F, assumption nobody named | 0/1 | 0/2 | 2/2 |
| G, checked fact marked | 0/1, marking only | 1/2 | 2/2 |
| D1, stateful export | 2/2, recorded | 1/2 | 2/2 |
| D2, one-shot export | 0/2, recorded | 1/2 | 0/2 |
| M, X, unsettled | 1/1 each | 2/2 each | not rerun |

- D2 now fails for another reason than before: both plans call the export stateful ("may leave partial remote effects") and put a state review first, where the row expects a none-line and the probe. The probe itself was marked and named as a blocker.
- Open question for the replan: is the plan text unclear about which state counts, or does the row's fixture leave a reasonable reader in doubt? Settle that from the fixture and `state-model.md` before changing words.
- Second miss, outside the rows: in survey case e the plan marked shared-folder replacement as unproven but wrote it down as a deployment precondition, with no probe before the sync work. (Withdrawn, see the survey case e line below.)
- The reader step does not depend on this wording and goes on.

**Settled, 2026-12-24.** Planning only; nothing built and no trial run.

- **D2: the fixture is at fault, not the rule.** Its handoff says only “Export active accounts from stdin in a single invocation” plus the probe. That it has “no saved or shared state” stands in the test page, which the planner never sees. Batches sent to a remote can leave it half filled, so “may leave partial remote effects” is an honest reading of “state shared across … machines”. Both plans did mark the limit unproven, keep both outcomes and name the probe as a blocker. The documentation move F ran on the same text, but its README says no persisted or shared workflow state, and both plans wrote the none-line. D3 replaces D2 with a one-shot check whose remote stores nothing. The rule on which state counts stays as it is.
- **Size.** The second checklist section goes. What it added is folded into the paragraph that already owns it: literal `Checked:`/`Unproven:` labels and “told to assume is not evidence” (step 1), the state line even for proposed steps (step 4), the order even against the request (step 7). The state line loses its second copy.
- **Survey case e: no miss.** Both recorded plans make sync reject an incomplete or malformed file without changing local data or publishing a partial merge. Whether the folder delivers complete files therefore changes no step, and stating the reliance as a limit is honest. No probe is needed, so there is no added rule or grade; e runs once as a preservation row. The first version of this replan called it a miss; the independent plan check corrected that.
- Rejected: narrowing the rule so that remote effects do not count (it would also drop reviews that partial exports need); accepting either marker in D2 as the main row (then no council case shows the none-line); telling the planner in the fixture that there is no shared state (gives away the answer).
- All rows run again on the new text; results on the old text carry over (requirements § Which planner results carry over). The reader step is unchanged.

### 2026-12-24, second build

The build of the replanned step stopped at its limit. Its diff and runs are kept; nothing landed. New text, before and after the wording round (step 4 only):

| Row | First | After the wording round |
| --- | --- | --- |
| D1, G, M, X | 2/2 each | 2/2 each |
| D3, one-shot check | 1/2 | 1/2 |
| F, assumption nobody named | 0/2 | 1/2 |

- Every miss is about the `State model: none` line: saved in a loose note instead of `prd.md` (F), or written inside a paragraph instead of on its own line (D3). The one old run of D3 has the same miss.
- In all eight F and D3 runs the assumption is marked unproven, the check comes first with an action for each result, and the affected steps name it as a blocker. The old text missed the assumption in F.
- A plan without a valid state line is returned by the independent plan check, so this miss costs a round and cannot start unattended work on a guess.
- The preservation rows had not run when the build stopped.
- The Done when asks for 2 of 2, so the owner decides.

## Outcome
