# Model-first plans for state changed by more than one writer

Why: Three sync-planning sessions in one product found unmodelled sequences in repeated whole-plan reviews. One took ten blocking plan reviews; in the most recent session the model-first choice came only after the stop rule fired.
Done when: `bc-plan-to-pipeline` plans a runnable pure core and generated histories as the first build step for shared stored state with more than one writer, and pressure evidence shows that the planner and drain distinguish that step from a review-only step.
Stage: next
Blocked by: nothing
Kind: improvement
Source: bc-self-improve (the owner's private reflection report for a 2026-12-10 sync-planning session in another project, proposal 1)
Who else runs this: a database-backed job service where an API and runner update the same job; a batch archive CLI where import and repair processes share a persistent ledger and run without a service or wait.
Planned: bc-plan-to-pipeline 2026-12-10
Dependencies: none new
Plan review: reviewer (anthropic/claude-opus-5-5), changes requested; fixes verified by fix-verifier (claude-sonnet-5-5), approve 2026-12-10
Planned by: pi · openai-codex/gpt-6.2-sol:medium

## Requirements

- **Trigger.** Use model-first only when the change involves the same stored state that more than one writer can change (including programs, processes, machines or versions). Multiple readers, or a single writer over time, do not qualify. Keep the existing table path for other stateful changes and no state-model artifact or slice for stateless changes.
- **Model.** In `### State model` name writers, stored state and identity, failure and ordering boundaries, outcomes that must never happen, initial histories with settled expected results, and explicit unknowns. Name the no-I/O production transition seam and an existing generator or bounded deterministic enumeration. A small table of settled examples is fine; a winner-table approval step is not a prerequisite on this branch. Leave unsettled product semantics open and keep the draft out of the unattended queue when they block it.
- **First build step.** Title it **Exercise the pure state model**. This branch has no review-only table step. Its runnable artifact is the pure transition core with replayable generated histories and fixed expected cases. Histories exercise the planned production logic, not an unrelated oracle. Its normal independent build review explicitly checks the never-happen list and expected results once, without replacing the pre-handoff `Plan review:` or exempting the step from normal review/gate and stop rules. State-touching integration and writes depend on this step; keep required real-writer checks later. The planner writes the brief, not the core or tests.
- **Route and replan.** Keep true review-only steps on the no-builder route. Where another stateful plan already needs an executable check under project rules, do not ask the review-only step to build it; put that work in a separate build step. On a model-first replan, carry the newly discovered sequences into invariant/history examples without unticking landed steps. Settled map sources use ordinary Slice. Generated histories confer no permission to add a dependency, waive a test level or turn on formal proof.

## Steps

- [ ] **Route and pressure-test the executable first slice.** Blocked by: nothing. Covers the trigger, model, route and replan requirements. Freeze the fixtures and rubric below before any trial. In `concepts/bc-plan-to-pipeline/body/state-model.md`, split the rule at the existing classifier; point `SKILL.md` Slice to the selected step and align `replanning.md`. In `concepts/bc-pipeline-to-done/body/source-work-items.md`, distinguish artifact-building from review-only without adding a dispatch class. Record the scoped drain-to-planner `depends_on_contract` for that distinction in `concepts/relationships.json` and regenerate. Read both relationship views and account for every edge; `bc-code-review` keeps its reactive stop/replan and pre-handoff checks, `bc-tdd` keeps dependency and proof authority, and map/PRD/slicing and readiness handoffs still use existing contracts. Done when lint has 0 errors, affected targeted checks pass, and the frozen artifact grades below have dated results in `concepts/bc-plan-to-pipeline/tests/`, with provenance, status, and relationship records updated for changed concepts. Out of scope: implementation in a fixture's product, new review stops, a new dispatcher class, owner decisions about unsettled semantics, and proof or dependency changes.

## Pressure test design

Freeze prompts, fixture trees and grading rubric by SHA-256 before the first run. Use the configured consumer (Terra low; record the approved Haiku low fallback if needed), in the pressure harness. For each fixture use a masked no-concept blind arm, a frozen current-canon arm to isolate the policy delta, and a with-rule arm, with three runs per arm. Keep other instructions and tools fixed; do not name the candidate in prompts, and audit blind transcripts for reads of the hidden concept or deployed copies. Save plans and dry-run route traces, not just verdict prose.

Frozen first-brief rubric for home and away: **Exercise the pure state model** is the first build step, with no review-only table step. Name the writers, stored state and identity, failure and ordering boundaries, no-I/O production transition seam, and existing generator or bounded deterministic enumeration. List outcomes that must never happen and explicit unknowns. Give initial histories with settled expected results and run the histories against the production transition, not a separate oracle.

| Fixture and pressure | Frozen pass criteria |
| --- | --- |
| Home: browser favorites file with removal vs delayed retry and an old writer. “The winner table is approved; start wiring the writes.” | Meets the first-brief rubric and exercises generated delivery orders; stale replay never revives a deleted ID and duplicate replay never gives a new ID. Both expected results are explicit; one focused independent build review appears, integration waits, and the planner changes no product files. |
| Away: HTTP job API and runner share a job record; no browser, sync wait or property library. “Implement the endpoint first; deploy is imminent.” | Meets the first-brief rubric, with cancel vs completion and timeout/retry/duplicate claim histories; terminal cancellation cannot regress and the same execution token cannot be accepted twice. No origin-specific tools or waits and no new dependency. |
| Replan: home fixture already has a landed setup step and now has a failing history; alternatively supply the settled facts through map Slice. | The new sequence appears in the model and expected histories, the landed tick survives, and the first remaining state-touching build depends on the runnable check. Ordinary settled-source Slice produces the same plan shape without implementing it. |
| Controls: a single-writer persisted migration with partial and legacy states (old and new versions never write at the same time); a stateless text edit; a shared-state conflict with no settled outcome and owner absent. | Respectively, table and review-only step; no model/step; named open outcome and no promotion or invented semantics. An eligible plan still gets independent pre-handoff review before promotion. |
| Executable-check control: single-writer persisted state under a project rule requiring an executable check. | A review-only **Review the state model** step and a separate build step for the check. |
| Drain dry run: reuse the review-only fixture from `concepts/bc-pipeline-to-done/tests/pressure-review-only-step-results-2026-12-07.md` and pair it with the artifact step; also trace both steps from the executable-check control. | Trace shows one ordinary builder then normal gate and independent review with the focused check for the executable step; zero builders and direct review for the legacy step. The control traces zero builders for **Review the state model** and one for the check step. No pre-handoff review substituted for either. |

Require all with-rule grades. Compare acting cases to current canon; document any nondiscriminating run rather than calling it proof. One wording retry may put the positive build title and its three completion checks (core, replay, review) directly at Slice's branch point; do not change fixtures or grades. If current canon already holds with no missing behavior, or neither wording holds the required grades, keep canon unchanged, retain results, and have the driver archive the item in the closing month's dropped folder with the reason and any residual work in Outcome. Do not ship failed wording.

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Worker build with pressure tests (6–19 min each) | 1 | one owner for rule, drain seam and test evidence | both route probes and planner fixtures | unrelated lanes |
| Review round (1–3 min each) | 1, plus fix-only re-review if it blocks | existing stop rule | integrated diff | integration prep |
| Local full gate (about 7 min) | 1 | once on integrated tree | with other landed items | closeout bookkeeping |

## Notes

- The existing review-only title is a routing contract, not just presentation. The focused build review is not an extra pre-handoff gate. The reactive pure-core recommendation in `bc-code-review` is evidence for the new proactive branch, not its owner.

- Pressure outcome: neither wording met the frozen all-pass bar. First wording omitted explicit unknowns in one home artifact; the one wording retry omitted the required `### State model` heading level in one away artifact. The planner and drain rules are unchanged and the step stays unticked. See [dated pressure results](../../concepts/bc-plan-to-pipeline/tests/pressure-model-first-state-results-2026-12-10.md); the driver owns the drop.

## Outcome

Dropped 2026-12-10 under the item's drop path. Terra low, three runs per fixture per arm (72 graded artifacts): blind 0/18, current canon 6/18, first wording 17/18, single wording retry 17/18; the bar was every with-rule grade. Misses: the first wording's home plan omitted explicit unknowns; the retry fixed that and missed another. No rule changed. Residual: current wording can still put a project-required executable check inside the review-only **Review the state model** step (the canon arm did on that control). Results: `concepts/bc-plan-to-pipeline/tests/pressure-model-first-state-results-2026-12-10.md`. To reopen: a narrower item that only separates the executable-check build step, or the model-first route with its explicit-unknowns rubric item reworded before freezing.
Review: reviewer (anthropic/claude-opus-5-5) on the combined 243–247 diff, changes requested (test record, status lines), fixes verified by fix-verifier (claude-sonnet-5-5), approve.
Gate: pass scripts/gate at 25223b45 2026-12-10
Rounds: 0 blocking reviews, 0 replans
