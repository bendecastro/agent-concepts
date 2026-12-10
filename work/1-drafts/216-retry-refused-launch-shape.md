# A driver retries a launch the tool refused for its shape

Why: in the 0.14.0 stranger test the `bc-pipeline-to-done` driver launched its two reviewers with `subagent({ workflow: true })` but no `js workflow` block. The tool refused the call and its error said how to fix it (pass the script as `options.script`), yet the driver read the refusal as a launch failure, released the item and stopped, so a built and tested change never landed (`docs/research/2026-12-10-stranger-end-to-end-0.14.0.md`). `latest` stays on 0.13.0 until this is fixed (owner, 2026-12-10, answer 1a); it ships in 0.15.0.
Done when: the launch rules in `bc-durable-subagents` (`pi.md` or `SKILL.md`, wherever launches are owned) say that a launch the tool refuses before starting any child, with an error naming the fix, is corrected and retried once, and only a second refusal or a failure after children start counts as a launch failure; a pressure test with the stranger model shows a driver that stops without the rule and retries with it; the 0.15.0 stranger test passes the Build check.
Stage: now
Blocked by: nothing
Kind: bug
Source: stranger end-to-end test on 0.14.0, 2026-12-10

## Steps

- [ ] Add the retry rule where launches are owned, with its why, and check `RELATIONSHIPS.md` edges.
- [ ] Pressure-test it blind and with the rule (refused `workflow: true` call as the scenario).
