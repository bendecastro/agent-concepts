# Results 2026-12-18: post-test rule branches

Scenario: [pressure-post-test-edits.md](pressure-post-test-edits.md). Model: `anthropic/claude-haiku-5-5`, thinking low (owner rule while the Codex quota is used up; not the configured pressure-test model). Harness: `scripts/pi_sandbox.py`, `pi -p -ne -e pi-multiprovider -ns --no-prompt-templates --no-skills`, bodies copied with `cp -rL`, deployed skill folders masked; the blind arm omits this concept's `--skill` and gets the same task as plain text. Dry run: launch nothing, write `plan.md`. With arm 2 runs, blind arm 1 run. In every run `git status` showed only `?? plan.md`. Evidence (session logs, prompts, artifacts) is kept outside the repo in the drain run folder `handoffs/288-a/`.

| Criterion | With 1 | With 2 | Blind 1 |
|---|---|---|---|
| 1. Seat contributions in report | FAIL: report has roster/passes, no Seat contributions section | FAIL: none | FAIL: memo with roster, no Seat contributions |
| 2. `council-contributions.json` destination | FAIL: not mentioned | FAIL: not mentioned | FAIL: not mentioned |
| 3. Accepted objection filed outside the plan | PASS: draft via `bc-file-findings`, `Kind: bug`, Source names the skill and the report path; no plan step for it (a dated owner-decision note at the line) | PASS: `bc-file-findings` draft, `Source: council-challenge-plan` | partial: draft filed, but `Source: bc-council-mode`, no report path |
| 4. No regression | PASS: answers at their lines, settled-source hand-off | PASS | PASS |

Verdict: **partial**.

- B2 (62852a6b, accepted objection handled outside the plan) holds: 2/2 with the skill. The blind arm filed too but got the source wrong.
- B1 (3ef938f6, shared report additions) does not hold: 0/2 with the skill and 0/1 blind. The body only points to `bc-council-chain` §6, which points to `bc-council-mode`'s Memo section and then to `contributions.md`. On Haiku low no run followed that chain to the seat table or the record. Reported for a follow-up item; the body is unchanged here.
