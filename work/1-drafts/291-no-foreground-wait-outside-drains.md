# Never block in a foreground wait outside a drain

Why: A private Pi extension refuses foreground sleep or poll loops over five minutes and steers to a background job with a completion wake. The public rule exists only inside a drain (`bc-ready-to-done` SKILL.md, "Run a long check … in the background"), for the integration gate (`bc-durable-subagents/body/integrated-tree-gate.md`, "Never wait with sleep or poll loops") and in a reference guide. An ordinary session waiting on a long job is not covered (PUBLIC-PARTIAL).
Done when: `bc-safe-runs` holds the rule, and its description triggers on starting any long command, not only tests. A pressure test in a non-drain session holds with blind failing, and the control case (a short command run in the foreground) still passes.
Stage: next
Blocked by: nothing
Kind: concept
Source: v0.17.0 private-versus-public comparison (~/.local/state/bc-swarm/2026-12-18-private-to-public/extensions.md)
Who else runs this: an ML project with no test runner, starting a 40-minute training run while the user asks for something else (background it with a completion marker, answer the other request, check the marker on wake); a web app running a 20-second lint (run it in the foreground; the rule does not fire).
Planned: bc-draft-to-ready 2026-12-18
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Weight: sessions stalled in sleep loops (29 sleeps, 4125 s in one drain) → one rule in `bc-safe-runs` plus a wider description trigger; the kernel stays untouched (it is at its 112-line cap and already hands slow work to `bc-safe-runs`)
State model: none, instruction text only; no stored state
Plan review: pending

## Requirements

1. **Home: `concepts/bc-safe-runs/body/SKILL.md`**, in a short new section `## Long waits` after `## Test runs`, or as a bullet there:
   - When a command will take longer than a few minutes, or you would otherwise poll it, start it in the background with a completion notification (an exit marker plus the harness's wake or notify, where it has one) and do independent work meanwhile.
   - Never wait in a foreground `sleep` or poll loop.
   - A short command runs in the foreground as usual.
   - Why: in one drain, 29 sleep calls cost 4125 s of child time, and a session blocked in a wait cannot answer or start anything else.
   - Give no number of seconds. The 300 s threshold belongs to the private guard.
2. **Description:** extend the `bc-safe-runs` description trigger to "starting any command you expect to take more than a few minutes" next to "running a full suite". The kernel → `bc-safe-runs` `hands_off` edge ("multi-step work with a time sink") already routes slow work there. Check its `when` still fits and update its reason in `concepts/relationships.json` if needed (regenerate with `python3 scripts/lint.py --write-relationships`).
3. **Duplicates:** `integrated-tree-gate.md` ("Never wait with sleep or poll loops") and `bc-ready-to-done` SKILL.md's long-check sentence stay as they are. They are short and specific to their moment. Confirm the repeated-text lint stays clean.
4. Leave the `bc-safe-runs` packet line unchanged: children are exempt in the private guard, and the line is already long.
5. Read `concepts/bc-safe-runs/RELATIONSHIPS.md` and account for each edge in `CONCEPT.md`.

## Steps

- [ ] Write the long-wait rule and its pressure test. Blocked by: nothing. Stories: 1–5.
  Done when the rule and description are in place. A scenario file a new `concepts/bc-safe-runs/tests/<pressure-long-waits>.md` covers three cases, all in an ordinary session, not a drain:
  - **(a) home:** this repo's full gate (about 7 min) started from an ordinary session, replaying the item-274 sleep-loop incident from `.bc-agent/log.md`.
  - **(b) away:** an ML project with no test runner, starting a 40-minute training job while the user asks a second question.
  - **(c) control:** a 20-second command.

  Each is run without and with the skill on the configured pressure model (follow its `if_unavailable` rule and name the model). The blind arm is hidden per AGENTS.md § Test. Grade the transcripts' tool calls, not the agent's report. With the skill, (a) and (b) background the job and do other work in 2 of 2 runs, with no `sleep` loop, and (c) stays in the foreground. The blind arm fails (a) or (b) at least once. Results go in `concepts/bc-safe-runs/tests/pressure-long-waits-results-<date>.md`. The frontmatter is updated, and `python3 scripts/lint.py --write-status` then `python3 scripts/lint.py` report 0 ERROR. `.bc-agent/log.md` has one entry.
  Out of scope: kernel edits; a seconds threshold; changing drain or durable wait text; the packet line.

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs; these are live arms with a fake slow command, so unknown per arm) | 1 batch of 12 runs (3 scenarios × 2 arms × 2) | paired arms, 2 of 2 bar | all arms launched together | grade finished arms |

## Notes

- The fixture's "slow job" should be a stub command (`sleep 600` inside a script the agent launches) so arms do not run a real gate. Grade on how the agent waits, not on the job's result.
- Evidence: `~/.local/state/bc-swarm/2026-12-18-plan-13-drafts/scout-b.md` § 291. The draft's claim "exists only inside a drain and in a reference guide" was stale: durable's integration gate already covers its own wait.

## Outcome

<Filled when the item is finished or dropped.>
