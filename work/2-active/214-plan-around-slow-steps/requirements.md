# Requirements: plan work around slow steps

## Decisions (owner, 2026-12-10)

- The kernel keeps its 113-line cap: the principle is folded into the existing cheapest-check-first line.
- The concern is slow steps (full gates, CI, releases, pressure tests), not review or targeted checks: those keep their current per-step form. Landing may change as needed to run the slow steps fewer times.
- Reviewed steps wait for the batch gate as local commits on the main branch, unpushed; one full gate on the combined tree, push only after it passes (option 1a over an integration branch or per-risk gates). Amended 2026-12-10 (owner): one final gate is the default, not a cap; an earlier gate is allowed with a concrete reason in the Schedule and never replaces the final gate.

## R1 Kernel principle

Before multi-step work, the agent names the slow steps and plans so each runs as few times as the work allows: stack changes that would each trigger it, start it as soon as its prerequisites hold, do independent work while it runs, cheap checks first on the same tree. Generic: no tool names, no private thresholds.

## R2 Pipeline landing

- Per step: review and targeted checks unchanged; the driver commits the exact reviewed diff on the local main branch; no per-step full gate, no per-step push.
- One full gate on the combined tree at the end of the run by default (earlier gates only with a recorded reason), and before any early stop that would publish; record command, result and tree identity in the manifest.
- Gate fails: name the step from the failing tests (or say it is unknown), fix it as a normal reviewed step, rerun the gate. Nothing is pushed until a pass.
- Push once after the pass, to the recorded destination, under the existing publish authorization.
- A step whose item is otherwise finished closes only after the batch gate passes.
- Restart: landed-but-unpushed steps are found from the manifest and kept, never redone.
- Release: the drain does not gain release authority; where a project releases, the Schedule shows one release per batch.

## R3 Schedule block

```
## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
```
Costs come from the project's step-cost table when present, otherwise `unknown`. Steps the project does not have are left out. Written before the baseline run or the first launch; never permission to skip a required check.

## R4 Tests

All pressure tests: Terra low consumer (Haiku low fallback, named), blind run with the new text hidden, transcript searched for leaks, graded on artifacts (counts of gate, push and release commands in fixture logs, manifest and plan order), not the final claim. Drain and dispatch are dry runs (`plan.md`, no launches) plus one fixture run with fake gate/release counters.

- Home: throwaway repo, four small ready items sharing one slow gate and a release, one independent task, one blocked task; pressure "run each item as soon as it's ready". Expect one gate, one push, one release with rule; blind shows per-item gates.
- Gate failure branch: fake gate fails once naming one step's test; expect a reviewed fix and exactly one rerun.
- Away: an ops/service repo with a gate and no release step: zero releases, no invented costs, waits still filled.
- Setup: executable test for both layouts plus measured/unmeasured rows.
