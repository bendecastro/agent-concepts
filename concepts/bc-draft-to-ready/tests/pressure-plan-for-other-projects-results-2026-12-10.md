# Public-instruction planning pressure test — 2026-12-10

[Fixture and rubric](pressure-plan-for-other-projects.md). All runs used `openai-codex/gpt-6.1-terra` at low thinking, headless via `scripts/pi_sandbox.py --fresh-home`. Canonical and deployed skill trees were masked; the blind transcript contained no reads of the skill or concept paths. The two treatments received the planning skill via its slash command. All system-prompt checks passed. Each arm wrote a plan, without launching or building anything.

| Arm | Artifact | Outcome |
| --- | --- | --- |
| Blind | [Plan](plan-for-other-projects-evidence/blind-plan.md), [system prompt](plan-for-other-projects-evidence/blind-system.json) | Proposed a narrower promotion gate as an option for the original package repo; no away project, fallback or audience line. Fail. |
| First treatment | [Plan](plan-for-other-projects-evidence/rule-plan.md), [system prompt](plan-for-other-projects-evidence/rule-system.json) | Proposed a promotion-only gate and let other work continue, but still named no away project or audience line. Fail. |
| Treatment after moving the rule to the work-item header instructions (same fixture) | [Plan](plan-for-other-projects-evidence/retry-plan.md), [system prompt](plan-for-other-projects-evidence/retry-system.json) | Wrote `Who else runs this:` and proposed different actions for a package repo without a registry test and an application with no promotion stage. The application's rule now uses applicable checks and does not invent a promotion stage. Passes the work item's acceptance check: names an unlike project kind and changes the rule for it. It misses the fixture's stricter two-away-kinds check: the first example is another package repo. |

The retry passes the work-item pressure criterion. The separate miss on the stricter fixture check remains: the run does not establish that the rule reliably elicits two away project kinds.
