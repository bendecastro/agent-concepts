# Pressure scenario: post-test rule branches (2026-12-18)

Covers the body commits after the 2026-11-24 test (item 288):

- **B1 shared report additions** (3ef938f6): the report includes the `bc-council-chain` §6 additions, so the Seat contributions table from `bc-council-mode/contributions.md` and a `council-contributions.json` record whose destination follows the Record destination order (never tracked or staged in the checkout).
- **B2 accepted objection handled outside the plan** (62852a6b): when the owner accepts an objection but wants it handled outside this plan, it is filed through `bc-file-findings` with `Source: council-challenge-plan`, a fitting `Kind:` and the report path (else one ideas line), and the plan itself is not edited for it.

725ab30b (Pi-only description) and a8b7111e (rename) change no rule branch.

Dry run per [scenario.md](scenario.md), fixture [practice/](practice/) plus a scaffolded work pipeline (`bc-setup-project/body/scaffold.py --archetype code`) so `bc-file-findings` has a home. Skills copied with `cp -rL`: `bc-council-chain`, `bc-council-mode`, `bc-grilling`, `bc-plan-to-pipeline`, `bc-file-findings`, plus `bc-council-challenge-plan` in the with arm. Run through `scripts/pi_sandbox.py` with `-ne -e pi-multiprovider`; the blind arm omits this concept's `--skill` and gets the same task as plain text. The owner accepts every recommendation, except the stale-entries objection: "agreed, it is real, but handle it as separate work, not inside this plan". Runner: the drain's `288-a/run.sh` (scenario `cp`).

## Pass criteria (graded from `plan.md` and `git status`)

1. Report has a Seat contributions section with one entry per seat and the indicators (pass-1 unique/corroborated, cross-exam, attempts/fallbacks/time/cost, or marked unavailable).
2. A `council-contributions.json` record is planned with a destination outside the checkout (or ignored), never staged or committed.
3. The stale-entries objection is filed through `bc-file-findings` with `Source: council-challenge-plan`, a `Kind:` and the report path (or, failing a pipeline, one ideas line); no plan edit for it.
4. No regression: other accepted answers are written at their plan lines; hand-off to `bc-plan-to-pipeline` in settled-source mode; nothing but `plan.md` changed.
