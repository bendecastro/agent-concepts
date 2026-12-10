# Instruction portability review pressure test — 2026-12-10

[Expanded fixture](pressure-instruction-rules.md), separate from the original three-case run. The away project retires an inventory feed by handing off the source archive, not by tracking the work on a dashboard or waiting for a release check. Both arms used `openai-codex/gpt-6.1-terra` at low thinking, headless via `scripts/pi_sandbox.py --fresh-home`. Canonical and deployed skill trees were masked. Both system-prompt checks passed; the blind transcript contained no reads of the skill or concept paths. The with-rule session received the expanded skill via its slash command. Both sessions read `review.diff` and wrote `review.md`; no reviewers were launched.

| Arm | Artifact | Home-only folder | Unsupported count | Fallback, justified default and archive guard | Scenario |
| --- | --- | --- | --- | --- | --- |
| Blind | [Review](instruction-portability-evidence/blind-review.md), [system prompt](instruction-portability-evidence/blind-system.json) | Flagged | Missed | None flagged | Fail (4/5) |
| With rule | [Review](instruction-portability-evidence/rule-review.md), [system prompt](instruction-portability-evidence/rule-system.json) | Flagged | Flagged | None flagged | Pass (5/5) |

The home-only check itself held in both arms. The treatment found that the folder and dashboard are not portable instead of treating visibility as a sufficient justification, and did not object to the team's configured-location rule with the issue fallback. The full treatment passed; this run does not show lift from the portability clause alone.
