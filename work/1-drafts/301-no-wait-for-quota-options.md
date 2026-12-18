# Hold questions never offer waiting for a quota reset when a fallback is configured

Why: In drain 2026-12-18 two hold questions offered "wait for the Codex reset and rerun on Terra" (283 option a, 282 option e), although the pressure-test config already names the fallback model. The owner pointed out that the configured fallbacks exist so work does not wait.
Done when: `bc-ready-to-done`'s park and hold options leave out "wait for <model> to become available" whenever the run's model configuration names a fallback for that model, and say instead that follow-ups run on whatever the configuration selects at the time. Reading-checked.
Stage: next
Blocked by: nothing
Kind: concept
Source: self-improve — the self-improve report 2026-12-18-agent-concepts-drain-session-2 (owner's report folder), proposal 4
Who else runs this: a project whose pressure-test config has no `if_unavailable` fallback (a wait option is still allowed, because nothing is configured); a drain with no pressure tests at all (the rule never fires).
Planned: bc-draft-to-ready 2026-12-18
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Weight: hold questions that offer a pointless wait → one sentence where park options are written
State model: none, instruction text only
Plan review: pending

## Requirements

1. **Home: `concepts/bc-ready-to-done/body/SKILL.md`**, the `HUMAN_BLOCKED` park sentence ("the owner sees the decision or missing access first, the options and what happens if they pick each"). Add one sentence plus a why:
   - Do not offer waiting for a model or provider to become available as an option when the run's model configuration names a fallback for it (for example the pressure-test config's `if_unavailable`). Say instead that follow-ups run on whatever the configuration selects then.
   - Why: a configured fallback exists so that work does not wait.
2. Do not name the owner's private `subagent-fallbacks.json`. Do not restate what the config decides; point to it (AGENTS.md "Externally owned authority has one home").
3. This is one fixed action at a named moment (writing park options), so a reading check is allowed (AGENTS.md § Test). Write `concepts/bc-ready-to-done/tests/reading-check-no-wait-options-<date>.md`.

## Steps

- [ ] Add the no-wait-option sentence and its reading check. Blocked by: nothing. Stories: 1–3.
  Done when the sentence is in place, the reading-check file exists, the frontmatter is updated, `python3 scripts/lint.py --write-status` then `python3 scripts/lint.py` report 0 ERROR, and `.bc-agent/log.md` has one entry.
  Out of scope: changing the pressure-test config or its example; options in skills other than bc-ready-to-done.

## Schedule: no slow steps

## Notes

- Batch with 290 and 299 (AGENTS.md § Test "Batch small items").
- Evidence: `~/.local/state/bc-swarm/2026-12-18-plan-13-drafts/scout-a.md` § 301. The subagent fallback file is private and has no public example.

## Outcome

<Filled when the item is finished or dropped.>
