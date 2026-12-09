# Docs state run timing as triggers, not invented intervals

Why: the workflows guide told readers to run skills "about once a week", "once a month" and "every few weeks" when no skill or tool set those intervals. A copy review filled the gaps with calendar numbers, and the owner caught them on 2026-12-08: an agent cannot know how fast a given project changes, so a made-up interval reads as fact and is wrong for most projects. The guide was fixed in `f56a34fc`, but nothing stops the next docs pass from writing such intervals again.
Done when: one public home (probably `bc-codebase-docs`, which owns docs truthfulness) says that a doc gives when to run something only as an event or sign, or as a number the code or skill actually sets and names, never as an interval the writer chose. The rule does not duplicate cadence wording in `bc-audit-tests-and-ci` or `bc-performance-guardrails`. It passes the test the test rule assigns: a reading check if it is one mechanical sentence, otherwise a pressure scenario in which a docs pass is asked to "suggest how often to run" skills that set no schedule.
Stage: later
Blocked by: nothing
Kind: feature
Source: owner review of the workflows guide's "When to run what" table, 2026-12-08
Planned: drain session 2026-12-10 (Done when is the step contract)
Held by: pi drain-209 since 2026-12-09 23:59 +00:00

## Steps

- [ ] Meet Done when.

## Outcome

<!-- Fill when done or dropped. -->
