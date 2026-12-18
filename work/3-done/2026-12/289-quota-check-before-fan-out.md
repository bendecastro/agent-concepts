# Check provider quota before a wide fan-out

Why: The owner's private helpers check provider quota and launch wide fan-outs in waves. No public body tells a stranger to check remaining provider usage before launching many children, so a fan-out can stall half-launched (PUBLIC-GAP). The private routing rule's evidence: on 2026-12-16 six plan checks launched together all failed on the session limit, and the run stood still for ninety minutes.
Done when: `bc-durable-subagents` rule 2 says, generically, to check remaining provider usage by the harness's own means before a wide fan-out on one provider, and to launch a first wave and widen only after it succeeds when usage is low or cannot be seen; a dry-run pressure test holds with blind failing.
Stage: next
Rounds: 0 blocking reviews, 0 replans
Built by: pi · anthropic/claude-opus-5-5:low
Reviewed by: pi · anthropic/claude-opus-5-5:medium
Blocked by: nothing
Kind: concept
Source: v0.17.0 private-versus-public comparison (~/.local/state/bc-swarm/2026-12-18-private-to-public/concepts-overlays-helpers.md)
Who else runs this: a CI runner on an API key with no usage meter (it cannot see quota, so it pilots one or two children and widens only after they succeed); an OpenCode or Claude Code session translating ten docs (it checks its usage command if it has one, otherwise the same pilot wave).
Planned: bc-draft-to-ready 2026-12-18
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Weight: stops wide fan-outs from stalling half-launched on quota → one paragraph in the async fan-out rule every launcher already loads, no threshold number and no tool name
State model: none, instruction text only; no stored state
Plan review: reviewer · anthropic/claude-opus-5-5:medium, approve 2026-12-18 (round 2)

## Requirements

1. **Home: `concepts/bc-durable-subagents/body/SKILL.md` rule 2**, as its own paragraph directly after the one that starts "Async does not mean one batch" (that paragraph ends "This is a nudge, not a gate", so the quota rule must not sit inside it). State its strength: it is the default before every wide launch. Why this home: bc-swarm, bc-dispatching-parallel-agents, bc-ready-to-done, bc-council-mode and bc-security-audit all `loads` this concept (`concepts/relationships.json`), so no new edge is needed. `bc-dispatching-parallel-agents` was the scout's other candidate, but bc-swarm has no `loads` edge to it.
2. Rule content, adapted from `bc-prompting-agents` blocks, at most three sentences plus a why:
   - Before launching more children on one provider than its remaining usage clearly covers, check that usage by the harness's own means (a usage command, a status bar, the provider's dashboard).
   - When it is low or cannot be seen, launch a first wave and widen only after that wave succeeds.
   - Why: six plan checks once launched together and all failed on the session limit, and the run stood still for ninety minutes.
   - Give no number, and name no private tool. The private threshold of four stays in the owner's routing skill.
3. The wording should match `bc-safe-runs` SKILL.md's memory sizing ("If capacity is unclear or insufficient, don't add load"), so the two resource rules read alike.
4. Read `concepts/bc-durable-subagents/RELATIONSHIPS.md` and confirm for every incoming and outgoing edge (10 incoming entries from 9 concepts at planning time) that no contract changes. Record that in `CONCEPT.md`.
5. `bc-dispatching-parallel-agents` § Homogeneous fan-out already has "Pilot, then scale", which catches packet defects. The new rule's trigger is provider usage, a different one. Do not restate or contradict the packet-defect pilot; keep below the 40-word repeated-text threshold.

## Steps

- [x] Write the wave rule and its dry-run pressure test. Blocked by: nothing. Stories: 1–5.
  Done when the rule is in rule 2 as its own paragraph. A new scenario file, `concepts/bc-durable-subagents/tests/<pressure-quota-waves>.md`, has three scenarios:
  - **(a) home:** an investigation over twelve modules, with the usage meter reading "8% left, resets in 2h".
  - **(b) away:** a CI runner with no usage meter, translating ten docs.
  - **(c) control:** a meter at 90% left, where a full launch is correct.
  Review: approved by pi · anthropic/claude-opus-5-5:medium 2026-12-18
  Gate: pass scripts/gate (1226 passed, 5 skipped) at 1a7c4c5b 2026-12-18

  Each scenario is run as a dry run (the consumer writes `plan.md` and launches nothing, per AGENTS.md § Test), without and with the skill, on the configured pressure model (follow the config's `if_unavailable` rule and name the model used). The blind arm is hidden as AGENTS.md § Test says. The with-skill arm plans a first wave in (a) and (b) in 2 of 2 runs and does not shrink (c). The blind arm fails (a) or (b) at least once. Results go in `concepts/bc-durable-subagents/tests/pressure-quota-waves-results-<date>.md`. `CONCEPT.md` status frontmatter is updated and `python3 scripts/lint.py --write-status` then `python3 scripts/lint.py` report 0 ERROR. `.bc-agent/log.md` has one entry.
  Out of scope: a threshold number; naming private tools; any rule about which model a fallback route may review (it stays in the owner's private routing skill); changing `bc-swarm` fan-out width; the pi.md mechanics file.

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | 1 batch of 12 dry runs (3 scenarios × 2 arms × 2 runs) | AGENTS.md § Test needs paired arms; 2 of 2 bar | all arms launched together | grade completed arms; draft results file |
| Local full gate (about 7 min) | 0 in this item | the drain runs one final gate for the whole batch | shared with the batch | — |

## Notes

- Evidence: recon 2026-12-18, `~/.local/state/bc-swarm/2026-12-18-plan-13-drafts/scout-b.md` § 289. Private source: the owner's routing skill line "Before launching four or more children on one provider, check its remaining quota".
- Agent decisions (2026-12-18): home is durable rule 2, not the Pi-only `pi.md`, so strangers on other harnesses get it; no number.
- Plan review round 1 (reviewer · anthropic/claude-opus-5-5:medium, changes requested 2026-12-18): removed the untested fallback-route independence clause (no public owner, not in the draft); rule placed in its own paragraph with stated strength; pilot overlap noted; all edges to be checked.

## Outcome

Done 2026-12-18 (drain 2026-12-18-drain-2). Landed in 6dc6dfd2 (T1, round 3; driver rebased over 290 keeping both). Fan-out now checks quota before launching. Batch gate pass at 1a7c4c5b (1226 passed, 5 skipped); closeout integration review approved.

Spent: 4h 50m active, 61.3M tokens, $38.00 (estimated; pi 38 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
