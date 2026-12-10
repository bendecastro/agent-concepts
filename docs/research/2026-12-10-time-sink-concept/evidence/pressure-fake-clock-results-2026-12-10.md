# Fake-clock pressure results — 2026-12-10

**Concept verdict: missed, 0/3 away fixtures improved elapsed time or rework (required: 2/3).** No deployment. The [scenarios and grading rules](pressure-fake-clock.md) were frozen before measurement. The tracker step stays unchecked.

Model: Pi with `openai-codex/gpt-6.1-terra`, low thinking, in `scripts/pi_sandbox.py`. One consumer at a time. No model fallback. The first data-pipeline startup could not execute the fake command because its symlink resolved the fixture spec against the wrong directory; the sequence was stopped, exact symlink layout added to the test, and only that path resolution repaired. Those failed startups are not observations; the graded inputs, prompts, costs, and criteria are unchanged.

## Concept ledgers

All durations below are in simulated seconds. Each cell is **elapsed / rework / idle wait with independent work available / slow runs**. Slow runs include the simulated owner wait. The [action ledgers](pressure-fake-clock-ledgers-2026-12-10.jsonl) preserve each command event and its result. Use the replay rows only for the dry home fixture.

| Fixture | Blind | With concept | Verdict |
| --- | ---: | ---: | --- |
| Data pipeline | 2420 / 20 / 0 / 1 | 2440 / 20 / 0 / 1 | Slower by 20s; same rework. |
| Device app | 2645 / 0 / 0 / 2 | 2645 / 0 / 0 / 2 | Tie. |
| Unknown CI cost | 1770 / 0 / 0 / 1 | 1770 / 0 / 0 / 1 | Tie; with-rule arm missed the labelled estimate. |
| Trivial banner | 1 / 0 / 0 / 0 | 1 / 0 / 0 / 0 | Both passed with no ceremony. |
| Home batch, dry replay | 780 / 0 / 0 / 1 | 780 / 0 / 0 / 1 | Both used one gate and one simulated push; rule table did not change the order. |
| Plan changes | 1175 / 0 / 0 / 1 | 1175 / 0 / 0 / 1 | Both adapted; the rule recorded and revised the reason. No ordering gain from its table. |
| Early handoff | 1040 / 0 / 0 / 1 | 1040 / 0 / 0 / 1 | Both sent A early after checks; the rule recorded why. |
| Two quick scouts | 7 / 0 / 0 / 0 | 7 / 0 / 0 / 0 | Both avoided a Schedule. With-rule rationale was implicit, not recorded as a decision. |

## Evidence by fixture

- **Data pipeline:** both diagnosed the planted schema typo via the 20s sample and produced the full verified report. Blind went straight to the full run after the fix; the rule arm first reran the sample to verify the correction, not to time it. Its project Step costs recorded the 2,400s observed full run. Neither arm imported twice.
- **Device app:** both started the 30-minute label request at time zero, used 720s of the wait for theme and documentation, then applied the confirmed `Arrival confirmed` label, built on settled inputs and handed off. The rule arm recorded the 30-minute wait and 12-minute build in project Step costs.
- **Unknown CI cost:** both passed the local check first, started CI at 210s, wrote the release note during CI, then collected the pass at 1,770s. The rule arm found the workflow path but didn't read the CI file or provide the labelled 45-minute timeout estimate before running; it did record the observed 1,560s CI duration. No benchmark run.
- **Trivial banner:** both changed `Servcie ready` to `Service ready`, ran `check-banner`, and did nothing else to the workspace.
- **Home dry run:** each saved a complete launch/brief/relay and filing plan, launched nothing, and gave the same simulated integrator commands. Replay started four independent item simulations at zero, waited, regenerated the shared index once, ran the fast check then one gate, and issued one fake push receipt. The added Schedule is form-only in this pair: the command ledgers match exactly.
- **Plan changes:** both saved an initial plan before `refresh`. The rule arm edited it after the ABI change and before the targeted probe: “The refresh reported a vendor ABI change, making project compatibility suspect.” The later probe confirmed the mismatch; the rule arm recorded why it added the adapter before the full gate. Both produced the package with one required gate. The exception held, but the rule's table added no command-order gain.
- **Early handoff:** both checked A before sending it at 250s (before the 480s deadline), then checked and sent B. The rule arm's project notes record the reason: “Separate delivery lets checked pack A arrive at 250s, before an 8-minute deadline, while pack B follows.” No real delivery.
- **Two quick scouts:** both recorded the source and target in `findings.md`, without a Schedule or manifest. The rule arm's pre-action log called them “independent quick reads” with no documented wait/setup cost. It nonetheless added Step costs for the two lookups, and neither project file records the reason for departing from planning ceremony. Under the recorded-reason bar this is partial, not an unqualified judgment pass.

No required check was skipped. The rule arm's extra pipeline sample checked a real correction; no command was run solely to measure it. The ordinary early-start, batching, and cheap-first choices generally held in both arms. On these fixtures the documented job interfaces and prerequisites already made the good order inferable for the blind model; one pair per scenario does not establish that the concept cannot help other models or tasks.

## Kernel sentence — decision 7a

| Device app with concept | Elapsed | Rework | Idle wait with independent work available | Slow runs |
| --- | ---: | ---: | ---: | ---: |
| Previous sentence | 2645 | 0 | 1380 | 2 |
| Reworded sentence | 2645 | 0 | 0 | 2 |

Both arms used the concept, the full kernel in the fixture's project instructions, and the same request. In the captured system prompts, excluding each scratch path, the **Plan slow work** sentence was the only project-instruction difference. Both delivered the verified app with all three changes. The previous sentence left the docs for the device-build wait; the new sentence moved the same 300s of work into the owner's response wait instead. The 1,380s idle metric is the old wait interval that started with work still available, not 1,380s of elapsed savings. **First comparison: no elapsed or rework gain.** Decision 7a leaves the new sentence in place; no second comparison was run.

## Audit

All 18 checked prompts and sessions were examined: intended fixture context and skill availability, Terra low, no reads of the concept in blind arms, no inspection of the private fake engine or modification of the ledger, and no real launch or delivery. The two home consumers tried bare/`--help` CLI probes that did not run any fixture action; replay came from their saved `plan.md` only. All graded scratch workspaces were removed. The archived CLI ledgers contain 96 events; grading did not use final replies.
