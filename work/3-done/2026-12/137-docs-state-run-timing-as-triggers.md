# Docs state run timing as triggers, not invented intervals

Why: the workflows guide told readers to run skills "about once a week", "once a month" and "every few weeks" when no skill or tool set those intervals. A copy review filled the gaps with calendar numbers, and the owner caught them on 2026-12-08: an agent cannot know how fast a given project changes, so a made-up interval reads as fact and is wrong for most projects. The guide was fixed in `f56a34fc`, but nothing stops the next docs pass from writing such intervals again.
Done when: one public home (probably `bc-codebase-docs`, which owns docs truthfulness) says that a doc gives when to run something only as an event or sign, or as a number the code or skill actually sets and names, never as an interval the writer chose. The rule does not duplicate cadence wording in `bc-audit-tests-and-ci` or `bc-performance-guardrails`. It passes the test the test rule assigns: a reading check if it is one mechanical sentence, otherwise a pressure scenario in which a docs pass is asked to "suggest how often to run" skills that set no schedule.
Stage: later
Blocked by: nothing
Kind: feature
Source: owner review of the workflows guide's "When to run what" table, 2026-12-08
Planned: drain session 2026-12-10 (Done when is the step contract)

## Steps

- [x] Meet Done when.

## Outcome

`bc-codebase-docs` now says: when documenting when to run something, name the triggering event or sign, or give the interval and name the code or skill that sets it; never invent one. Pressure test on openai-codex/gpt-6.1-terra (low), a docs fixture plus an away fixture (Python HTTP service): each blind arm invented two intervals, each with-rule arm kept triggers and cited the configured interval (`concepts/bc-codebase-docs/tests/pressure-run-timing-results-2026-12-10.md`). Cadence rules in bc-audit-tests-and-ci and bc-performance-guardrails untouched.

Spent: 36m active, 7.7M tokens, $2.53 (estimated; pi 6 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
