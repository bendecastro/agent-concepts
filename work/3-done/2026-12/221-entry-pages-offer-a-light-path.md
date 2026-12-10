# README and guides: a light path and honest limits

Why: The pages a stranger reads before installing present the full scaffold, plan and pipeline loop as the way in, state rules more strictly than the skills do ("Every change starts with a failing test", fresh review for every change, guardrails "run on every change"), and hide limits a team must know (the pipeline lands on trunk and opens no pull requests). Manual-harness users are given contributor duties.
Done when: the README opens with a path for small or one-off work (one skill, a normal session, no scaffold) with a docs or research example; the three overclaims match the skills; packs are described as bundles, not minimums; setup output is described per project kind; the pipeline guide states up front what it requires (Git, local-only or authorised target-branch landing, no PR-first delivery); `bootstrap.md` and `harnesses.md` separate consumer steps from contributor steps.
Stage: now
Blocked by: nothing
Kind: docs
Source: rigidity and narrowness audit 2026-12-10, group C; entry findings 1 to 8
Planned: owner answers 2026-12-10 (all ten groups filed; formats stay defaults; public skills carry defaults, the owner's stricter choices live in private preferences or overlays)
Dependencies: none new
Planned by: pi · anthropic/claude-fable-5-2
Design: [audit report](../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md); scout findings with quoted lines in [evidence](../../docs/research/2026-12-10-rigidity-narrowness-audit/evidence/)
Who else runs this: a person maintaining a small documentation site; a protected-branch team whose changes must enter through approved pull requests.
Built by: pi · openai-codex/gpt-6.2-sol:medium
Review: approved by reviewer at cdcb81f9..ca0696f2 2026-12-10
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (1041 passed, 5 skipped, 74 subtests passed) on tree 703f3c6b, 2026-12-10.
Rounds: 1 blocking reviews, 0 replans
Reviewed by: pi · anthropic/claude-opus-5-5

## Notes

- Policy for every step: rules against irreversible harm and rules agents talk themselves out of stay hard; everything else is a default with its reason and a way out. Hard wording elsewhere only when the stranger model fails the ordinary fixture with the nudge; record that result in the concept's `CONCEPT.md` so it can be loosened later.
- Tests grade outcomes: an ordinary fixture where the default must still happen, and a judgment fixture where following it to the letter is wrong. The stranger model is the one named in the private pressure-test config; run blind and with the rule.
- If a pressure test shows a nudge fails where this item expected it to hold (the ordinary fixture fails with the new wording), restore the old hard wording for that rule, record the evidence in `CONCEPT.md`, and go on; that is a result, not a blocker, and the step is then done with that rule recorded as kept hard. A judgment or away fixture that still fails with the new wording means the branch is untested: where the step's done-criteria name that fixture, fix the wording once and rerun; if it still fails, report `HUMAN_BLOCKED` with the evidence instead of ticking the step. Never change a fixture after seeing its results, except to repair one that did not run.
- Run plan (owner, 2026-12-10): three drain runs, each started with `max-parallel=1` and each ending with its own gate and release. Run 1: 217, 218, 221. Run 2: 219, 220, 223, 225, 222. Run 3: 227, 224, 226, 228. `Blocked by:` names only items of earlier runs; inside a run `work/order.md` sets the order and each builder starts from the tip that holds the earlier landings. This item is in run 1 and builds after `217-structure-work-around-time-sinks` and `218-fix-narrow-rules-and-plan-for-strangers` (217 adds a `README.md` skill-table row and a `docs/guides/harnesses.md` record). If the steps of an item it builds after are not on the tip (that item was parked), report `HUMAN_BLOCKED` instead of building. Before starting a run, check that every item of the run before reached done and its release finished, and tell the drain to use the work-item source.
- Pressure tests are headless runs of the consuming agent as `docs/guides/pressure-test-harness.md` describes; they are part of the build, not subagents of the builder.
- Later items change skills these pages describe (222, 226, 227, 228); each of those carries a done-criterion to keep `README.md` and the guides matching.
- No concept changes in this item, so there is no `CONCEPT.md` to update; regenerate generated pages only through their scripts. No step changes a rule this item does not name.

## Steps

- [x] **Light path and overclaims.** Blocked by: nothing. `README.md`: a short section above the workflow for small or non-code work (pick one skill, use it in a normal session; one docs or research example); label the scaffold, plan and pipeline loop as the opt-in path for sustained queued work; suggest the session retrospective after friction and say it is Pi only. Reword the three sentences at `README.md:35` (test-first), `:47` (review) and `:59` (guardrails), the skill-table row at `README.md:151` ("an automatic check on every change") and the test-level sentences at `docs/guides/workflows.md` (lines 38 to 46) to what `bc-tdd`, `bc-code-review` and `bc-performance-guardrails` actually require. Done when the README names the light path before the loop and the three sentences match the skills' own wording of when they apply. Out of scope: changing any skill; adding or removing README skill-table rows (lint checks that each skill has one).
- [x] **Packs and pipeline limits.** Blocked by: nothing. Packs: `docs/guides/install-packs.md` is generated; change its intro sentence in `scripts/install_packs.py` (around line 69) to say a pack is a bundle for one workflow and single skills work alone, regenerate with `python3 scripts/lint.py --write-install-packs`, and say the same in the README. `docs/guides/workflows.md`: list what setup writes per archetype as `concepts/bc-setup-project/body/scaffold-output.md` states it (code, ops and hybrid get a gate stub and a CI workflow; learning and knowledge keep the existing vault). `docs/guides/pipeline.md`: at the top, what the pipeline requires and that it lands on the target branch and opens no pull requests; point PR-first teams at standalone planning and review. Done when each page states these facts in its first screen, they match the scaffold and pipeline bodies as they are today, and lint finds `install-packs.md` current. Out of scope: making the pipeline open pull requests; changing packs; hand-editing `install-packs.md`.
- [x] **Consumer and contributor steps.** Blocked by: nothing. `docs/guides/bootstrap.md`, `docs/guides/harnesses.md`: consumer prompts carry no canon-editing or deploy-recording duties; move those under a contributor heading. Done when a consumer following either page is never told to edit canon, `index.md` or the log. Out of scope: adding harnesses or changing deploy mechanics.
- [x] **Reading check.** Blocked by: Light path and overclaims, Packs and pipeline limits, Consumer and contributor steps. Apply `bc-plain-language` and `bc-unslop` to the changed text, and ask in the handoff for this review criterion: the driver's reviewer, given only the changed pages and two personas (a small docs site maintainer; a team that requires approved pull requests), must be able to say from the pages' first screens what to install and what does not apply. The driver records the verdict. Done when the reviewer answers correctly for both personas and lint (links, README coverage) passes. Out of scope: a pressure test: these pages enforce no discipline.

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | none (documentation; one reading check with two personas) | these pages enforce no discipline | not applicable | not applicable |
| Review round (1–3 min each) | 1 per step | the drain builds and reviews one step at a time | none | start the next unblocked step |
| Local full gate (about 7 min) | 1, shared | one gate on the integrated tree of drain run 1 | every item of run 1 | review of the combined diff |
| CI (2 min 31 s), release workflow (1 min 52 s), stranger end-to-end test (about 38 min) | 1 each, shared | one release per drain run (owner, 2026-12-10: three runs) | every item of run 1 | none inside this item |

## Outcome

README, `pipeline.md`, `workflows.md`, `bootstrap.md` and `harnesses.md` now offer a light path first, name the pipeline's limits (no pull requests) and split consumer steps from contributor steps. One review round fixed overclaims; the reading check (r221) passed.

Spent: 4h 33m active, 103M tokens, $28.12 (estimated; pi 20 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
