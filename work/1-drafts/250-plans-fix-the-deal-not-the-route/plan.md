# Plans fix the deal, not the route

Why: In a 2026-12-11 drain of a browser-extension project, item 291's cutover step covered 12 of 16 stories. Its plan review said "The cutover step is too large to land safely". The planner still kept one step so `main` never showed half of each model, and the driver improvised eight build tranches that no skill describes. The skills give no sanctioned way to build a must-switch-together change in worker-sized parts, no "too big" return for builders, and no rule for when a builder may try alternatives. The owner wants a planning approach for any codebase: plans fix outcomes and protections, builders choose the route from what the real code shows, steps adapt to measurements, and short bounded trials of the deciding part settle what cannot be known upfront.
Done when: after a read-only measurement and a baseline replay against today's skills, every gap that reproduces has a rule change in the owning concept (planning, slicing, pipeline driver, code review). Each change holds its pressure test against today's text, including a routine control case where the right answer is no trial and no split. Gaps that do not reproduce are dropped with the evidence.
Stage: next
Blocked by: nothing
Kind: improvement
Source: advisor council (astra, fable, neon; two passes) on the owner's planning prompt, 2026-12-12; owner chose the recommended answer to all four open questions the same day
Who else runs this: a backend service team whose schema migration must switch on at once (dark launch is cheap there); a solo developer's small CLI where nothing ever needs splitting (every new rule must cost nothing there).

## Notes

Requirements and the council's settled decisions: [requirements.md](requirements.md). Not yet planned with `bc-plan-to-pipeline`; the design is settled, so its grill should cover only what requirements.md leaves open.

## Steps

Proposed by the council; the planner re-slices.

- [ ] **Measure before writing rules.** Read recent drain run folders: how often were steps split, and which steps needed four or more rework rounds? Sort the causes into step size, slow feedback (checks the builder may not run) and missing knowledge. Then replay a sanitized 291-like cutover, an uncertain fork and a routine control against today's skills on the pressure-test model. Narrow the remaining steps to what reproduces.
- [ ] **Switch-together shapes** in `bc-plan-slicing`: build the parts switched off on `main` behind a seam, then a small flip-and-delete step (default); several build packets under one step only when the switched-off form is impractical. The planner names the shape and why in one line.
- [ ] **Step size check**: the plan reviewer reports on the widest step, re-checks after a review adds scope, and the driver checks again before dispatch. Warning signs point at a step; no numeric caps.
- [ ] **"Too big" return and driver split** in `bc-pipeline-to-done`, recorded in `plan.md` step notes in plain words, not counted in `Rounds:`.
- [ ] **Unknowns at the decision point, and build-time trials.**
- [ ] **Leaner plans**: no code paths in a step's `Done when`; Spec review judges outcomes and invariants and accepts a reasoned departure from a path hint.
- [ ] **Pressure tests** of each rule change, with and without it, including the routine control.
