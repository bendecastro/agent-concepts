# Plans mark unproven assumptions and settle them first

Why: a planner can turn an untested premise into a build instruction. Even when the source explicitly required a probe, both stateless trial plans omitted its blocker and one put the probe after the build.
Done when: plan-changing assumptions are checked against evidence or marked unproven with a blocking “find out first” step and the consequences of each result. Unresolved decisions stay out of build work. The independent reader catches a guess stated as fact. The paired trials demonstrate the change, D1 and D2 hold twice each, and the step 4 and 7 regressions in requirements pass.
Stage: next
Held by: pi 2026-12-24-drain since 2026-12-24 15:55 UTC
Rounds: 0 blocking reviews, 1 replans
Replanning: the new planner text makes a one-shot export look stateful, so the known failure D2 still fails 0 of 2 after the one wording round — decides: agent
Blocked by: 331-record-plan-and-build-drivers
Kind: feature
Source: the owner, 2026-12-24, while building item 333
Who else runs this: a batch export service probes a staging limit before choosing a batch size; a documentation team checks whether a publishing tool retains redirects before promising old URLs still work.
Planned: bc-draft-to-ready 2026-12-24
Dependencies: none new
Planned by: pi · openai-codex/gpt-6.3-astra:medium
Weight: keep guesses out of unattended work and fix a reproduced ordering failure → one rule at Map or plan, two ordering clarifications and one line for the independent reader
State model: none, the plan and review remain prose; no new work-item status, stored field, writer or transition
Plan review: approved by re-reviewer (pi · openai-codex/gpt-6.3-astra:medium) 2026-12-24, second check, after a reviewer (GPT-6.3 Astra medium); all blocking findings closed
Settled:
- The owner, 2026-12-24: close the gap across the pipeline, not only in the council skill. Planners mark each assumption the plan depends on as checked or unproven, unproven ones become "find out first" steps, and the plan review checks for them.
- The owner, 2026-12-24: fix the stateless case of `bc-draft-to-ready` here (see § Known failure to fix).

[Requirements, wording, tests and original evidence](requirements.md)

## Steps

- [ ] Mark assumptions and put probes before the work they decide
  - Blocked by: nothing.
  - Files: `concepts/bc-draft-to-ready/body/SKILL.md`, `concepts/bc-draft-to-ready/tests/council-investigation.md` (retain historical comparison; add current run instructions), new `tests/pressure-unproven-assumptions.md` in `concepts/bc-draft-to-ready/` with dated results, and shared records below.
  - Fail first: inspect the recorded D2 failure on the old text (order, marker and blockers); rerun it on the old text only if 331 changed those instructions. Run F unchanged to see whether a new assumption slips through. Apply requirements § Planner and run its rows, including the stateful and stateless controls.
  - Done when: a builder reading the plan alone can identify the evidence or probe and tell what changes on each result; no dependent step can start before its probe. All planner grades hold and lint passes.
  - Out of scope: changing review, state-table content, map eligibility or the council handoff format.
- [ ] Catch an unsupported premise before unattended handoff
  - Blocked by: Mark assumptions and put probes before the work they decide.
  - Files: `concepts/bc-code-review/body/SKILL.md`, new `tests/pressure-unproven-assumptions.md` in `concepts/bc-code-review/` with dated results, `concepts/relationships.json`, regenerated `concepts/bc-code-review/RELATIONSHIPS.md` and `concepts/bc-draft-to-ready/RELATIONSHIPS.md`, and shared records below.
  - Fail first: run R and A on the unchanged reader before the edit; record a missed unsupported premise, not merely absent terminology. Apply requirements § Reader and rerun with controls.
  - Done when: a fresh reader flags the unsupported premise and its consequence, leaves the properly conditional plan alone on that point and still returns an unmarked planner item unread. The relationship describes both checks; lint and the integrated gate pass.
  - Out of scope: a mandatory extra reviewer, a new stop rule, running the probe in review or extending approval authority.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Planner pressure tests (under 3 min 23 s for five dry runs) | 16 | D1 and D2 twice on the new text; F, G, M and X once on the old and twice on the new | Old runs first, then the new text together | Check shared records and reader fixtures |
| Existing pressure tests (under 3 min 23 s for five dry runs) | 7 | State A and B, replan, survey e, h, k1 and k2, once each on the new text | With the planner runs | Prepare the reader edge |
| Reader pressure tests (under 3 min 23 s for five dry runs) | 12 | R, A, C and U once on the old text and twice on the new | Group by arm | Check generated edge and release text |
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
- Second miss, outside the rows: in survey case e the plan marked shared-folder replacement as unproven but wrote it down as a deployment precondition, with no probe before the sync work.
- The reader step does not depend on this wording and goes on.

## Outcome
