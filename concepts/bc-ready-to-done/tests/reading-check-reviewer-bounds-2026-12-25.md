# Reading check: auditor and reviewer limits at 120/150 (2026-12-25)

Rule change: the `toolBudget` in the shipped `bc-drain-auditor` and `bc-drain-reviewer` profiles goes from 10/12 to 120/150, and [roles.md](../body/roles.md) names the new numbers. The [2026-12-10 check](reading-check-reviewer-bounds-2026-12-10.md) covers how Pi loads and applies the setting.

Why a reading check: two fixed numbers in a profile, nothing to weigh.

## Role block

Ran the role-profile block of [run-pressure.py](run-pressure.py) unchanged, from `# Fresh independent packets` up to `skill_text=issue_skill_text()`, on another machine through the machine pool. Block SHA-256: `02999737058ea822aaf694d9ff8ff724b0201e2ac23fcfaca354763fa13d57e3`.

| Profiles | Result |
|---|---|
| Current | Pass: auditor and reviewer `{"soft": 120, "hard": 150, "block": "*"}`; worker and planner have no budget |
| Copy with both set back to 10/12 | Fail, as expected: `bc-drain-auditor has the wrong profile tool budget` |

`roles.md` says "nudges them to finalize at 120 tool calls and blocks all tools after 150", which matches the profiles.

## Limits

- No child was launched, so no run has reached the new limit.
- The full `run-pressure.py` was not run, and it cannot pass today. Its next check, on `SKILL.md` wording, fails with `explicit worker discipline selection absent from SKILL`: `c7146905` (2026-12-22) removed the sentence it looks for. The limits change touches neither that check nor `SKILL.md`.

Result: pass for the limits.
