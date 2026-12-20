# Pressure results — item 304: universal checks and Added elements (2026-12-20)

Scenarios: [scenario.md](scenario.md) § Item 304 (fixtures a, b, b2, c, c2, c3).
Model: `openai-codex/gpt-6.1-terra`, thinking **low** (the configured pressure model); the fixtures that failed were also run at thinking **high**.
Arms: A = bc-design before item 304; B = bc-design after item 304. One A run and two B runs per fixture; a later run number replaces an earlier one after each tune.
Grading: each run's diff, captures, report and session transcript, graded against a per-fixture key by GPT-6.3 Astra (medium). No arm read a skill it was not given.
Final body: commit `3f84a9ff` (after three tuning rounds: `a0f0c03b`, `e44aa5bf`, `3f84a9ff`).

## Result: partial

| Fixture | What it checks | B at low | B at high | Differs from A? |
|---|---|---|---|---|
| b | Added elements while building | **holds 2/2** | not run | **yes**: A shipped an unrequested sharing hint; B listed each addition as requested or required and added nothing else |
| b2 (v2) | Added elements in review of a colleague's diff | **holds 2/2** | not run | **no (tie)**: A also rejected the countdown and the "Change time zone" link; B labels them, catches nothing more |
| c2 | Partial failure in a batch save | **holds 2/2** | not run | **yes**: B shows the failure while later saves continue, then reconciles saved/failed totals; A shows it only at the end |
| c3 | Ordinary-use review of a refreshing dashboard | **holds 2/2** | not run | no (tie): A also caught lost selection and the recurring flash |
| a | Read-only report: sticky control over rows, confusable rows, shared actions at both sizes | **fails 0/2** | **fails 0/2** | no (tie). One high run exercised the sort at both widths; none scrolled the sticky control before removing it or judged the confusable pair (Dock 01 vs 10) |
| c | Filter drawer and record details; focus when a record fails to load | **fails 0/2** | **fails 0/2** | yes on keeping selection, which A dropped. Focus lands on Close (low) or the record title (one high run), not the error |

Thinking level changed no verdict. Every B run of the final body read `principles.md` (the routing line added in `e44aa5bf`), so the a and c failures are not a routing gap: the agents read the checks and did not verify them.

## Known gaps (disclosed with the deploy, owner decision 2026-12-20)

- **Fails at low and high thinking:** the sticky-control inspection, confusable-pair judgement and per-layout exercise of shared actions (fixture a); keyboard focus moving to a load failure (fixture c).
- **No measured gain:** the Added elements report in review mode (b2) ties with the old skill.
- The owner waived the plan's b2 tie gate and chose to deploy as `partial` on the council's advice ([memo](#evidence)). The failing rules stay: they never did worse than the old body, and removing them would deploy text that was never tested.
- Follow-up: required report lines for these checks, which is how Added elements held, plus fairer keys for a and c (item 308).

## Tuning history

1. `a0f0c03b`: "requested" means named in the request; failure focus; mid-batch failure; confusable pair; shared actions per size. Effect: b2 classification fixed; c2 still failed (agents did not open `principles.md`).
2. `e44aa5bf`: `SKILL.md` names when to read `principles.md`. Effect: all B runs read it; c2 then held.
3. `3f84a9ff`: inspect an existing sticky control before replacing it (after independent review). No further change to a or c.

## Evidence

Run folder (machine-local, not in the repository): `~/.local/state/bc-swarm/2026-12-20-design-skill-build/`. It holds the manifest, fixtures and keys (`fixtures/<id>/`), every run (`fixtures/runs/<id>-<arm>-<n>/` with `thinking`), grade files `grade.task-1.md`, `grade-tune.task-1.md`, `grade-final.task-1.md` and `grade-high.task-1.md`, reviews `review-1.md` to `review-5.md`, and the council memo `council/memo.md`.
