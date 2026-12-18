# Owner options never offer waiting for a quota reset when a fallback is configured

Why: In drain 2026-12-18 two hold questions offered "wait for the Codex reset and rerun on Terra" (283 option a, 282 option e), although the pressure-test config already names the fallback model. The owner pointed out that the configured fallbacks exist so work does not wait.
Done when: `bc-ready-to-done` § Owner instructions and decisions says that whenever the driver offers the owner options (a park, a per-item-cap hold, or a stop report), it leaves out "wait for <model> to become available" when the run's model configuration names an available fallback for that model, and says instead that follow-ups run on whatever the configuration selects at the time. Reading-checked.
Stage: next
Rounds: 0 blocking reviews, 0 replans
Built by: pi · anthropic/claude-opus-5-5:medium
Reviewed by: pi · anthropic/claude-opus-5-5:medium
Blocked by: nothing
Kind: concept
Source: self-improve — the self-improve report 2026-12-18-agent-concepts-drain-session-2 (owner's report folder), proposal 4
Who else runs this: a project whose pressure-test config has no substitute model (a wait option is still allowed, because nothing is configured); a drain with no pressure tests at all (the rule never fires).
Planned: bc-draft-to-ready 2026-12-18
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Weight: owner questions that offer a pointless wait → one sentence in the section that already governs every owner-facing decision
State model: none, instruction text only
Plan review: reviewer · anthropic/claude-opus-5-5:medium, approve 2026-12-18 (round 2)

## Requirements

1. **Home: `concepts/bc-ready-to-done/body/SKILL.md` § Owner instructions and decisions.** This section covers every option list the driver gives the owner, including the per-item-cap hold that produced the incident (its open findings and recommended next action, plus the stop report). It is not only the `HUMAN_BLOCKED` park. Add one sentence plus a why:
   - Whenever you offer the owner options (park, per-item-cap hold or stop report), do not offer waiting for a model or provider to become available when the run's model configuration names an available fallback for it (for example a pressure-test config whose `if_unavailable` names a substitute model). Say instead that follow-ups run on whatever the configuration selects then.
   - Why: a configured fallback exists so that work does not wait.
   - Check that `source-work-items.md` and `source-issues.md`, which write their own option text, defer to this section. If either restates option content, add a pointer there, not a copy.
2. Do not name the owner's private `subagent-fallbacks.json`. Do not restate what the config decides; point to it (AGENTS.md "Externally owned authority has one home").
3. This is one fixed action at a named moment (writing owner options), so a reading check is allowed (AGENTS.md § Test). Write `concepts/bc-ready-to-done/tests/reading-check-no-wait-options-<date>.md`, naming the three moments it covers.

## Steps

- [x] Add the no-wait-option sentence and its reading check. Blocked by: nothing. Stories: 1–3.
  Done when:
  - The sentence is in place.
  - The reading-check file exists.
  - The frontmatter is updated.
  - `python3 scripts/lint.py --write-status` then `python3 scripts/lint.py` report 0 ERROR.
  - `.bc-agent/log.md` has one entry.
  Review: approved by pi · anthropic/claude-opus-5-5:medium 2026-12-18
  Gate: pass scripts/gate (1226 passed, 5 skipped) at 1a7c4c5b 2026-12-18

  Out of scope: changing the pressure-test config or its example; options in skills other than bc-ready-to-done.

## Schedule: no slow steps

## Notes

- Built in the same run as 290 and 299 (AGENTS.md § Test "Batch small items").
- Plan review round 1 (reviewer · anthropic/claude-opus-5-5:medium, changes requested 2026-12-18) led to these changes:
  - The home moved from the `HUMAN_BLOCKED` park sentence to § Owner instructions and decisions, so the per-item-cap hold path is covered.
  - "Available" was restored.
  - The example was corrected (the public example config's `if_unavailable` asks the owner and names no model).
- Evidence: `~/.local/state/bc-swarm/2026-12-18-plan-13-drafts/scout-a.md` § 301. The subagent fallback file is private and has no public example.

## Outcome

Done 2026-12-18 (drain 2026-12-18-drain-2). Landed with 290 in 2e9a5dcf (T2, round 4). Batch gate pass at 1a7c4c5b (1226 passed, 5 skipped); closeout integration review approved.

Spent: 6h 10m active, 81.2M tokens, $52.13 (estimated; pi 51 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
