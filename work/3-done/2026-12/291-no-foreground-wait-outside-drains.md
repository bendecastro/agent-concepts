# Never block in a foreground wait outside a drain

Why: A private Pi extension refuses foreground sleep or poll loops over five minutes, and steers the agent to a background job with a completion wake instead. Its own comment cites a drain that was blocked for about 80 minutes. The public rule exists only in three narrow places: inside a drain (`bc-ready-to-done` SKILL.md, "Run a long check … in the background"), for the integration gate (`bc-durable-subagents/body/integrated-tree-gate.md`, "Never wait with sleep or poll loops"), and in a reference guide. An ordinary session waiting on a long job is not covered (PUBLIC-PARTIAL).
Done when: `bc-safe-runs` § Long waits is the one home of the background-and-notify rule, with a fallback for harnesses that have no wake. Its description triggers on starting any long command, not only tests. The drain and integration-gate sentences point to it. A pressure test in a non-drain session holds with the blind arm failing, and the control case (a short command run in the foreground) still passes.
Stage: next
Blocked by: nothing
Kind: concept
Source: v0.17.0 private-versus-public comparison (~/.local/state/bc-swarm/2026-12-18-private-to-public/extensions.md)
Who else runs this: an ML project with no test runner that starts a 40-minute training run while the user asks for something else, on a harness with no completion wake (it backgrounds the job with an exit marker, answers the other request, then does one bounded wait on the marker); a web app running a 20-second lint (it runs in the foreground; the rule does not fire).
Planned: bc-draft-to-ready 2026-12-18
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Rounds: 3 blocking reviews, 0 replans
Weight: parent sessions stalled in foreground waits (one drain was blocked about 80 minutes) → one `bc-safe-runs` section that becomes the module for the rule, a wider description trigger, and two existing sentences reduced to pointers; the kernel stays untouched (it is at its 112-line cap and already hands slow work to `bc-safe-runs`)
State model: none, instruction text only; no stored state
Built by: pi · anthropic/claude-opus-5-5:medium
Reviewed by: claude-code · claude-opus-5-5:high
Plan review: reviewer · anthropic/claude-opus-5-5:medium, approve 2026-12-18 (round 3, targeted fix check)

## Requirements

1. **Home: a new section `## Long waits` in `concepts/bc-safe-runs/body/SKILL.md`**, placed after `## Test runs`:
   - When a command will take longer than a few minutes, or you would otherwise poll it, start it in the background with an exit marker and a completion notification (the harness's wake or notify, where it has one), then do independent work.
   - If the harness has no notification and you run out of independent work, wait with one bounded command on the marker (for example a loop with a counter that checks the marker every few seconds and gives up at a limit; GNU `timeout` is not on every platform), never with repeated `sleep` calls.
   - A short command runs in the foreground as usual.
   - Why: a parent session blocked in a wait cannot answer the user or start anything else; one drain sat blocked for about 80 minutes.
   - Give no seconds threshold; the 300 s figure belongs to the private guard.
2. **Make it the module** (AGENTS.md § Implement/Update: a rule already held by two other concepts becomes a module):
   - In `concepts/bc-ready-to-done/body/SKILL.md` ("Run a long check … in the background with a completion notification …"), keep the drain-specific part (keep dispatching independent units up to `max-parallel`) and replace the generic wait wording with a pointer to `bc-safe-runs` § Long waits.
   - In `concepts/bc-durable-subagents/body/integrated-tree-gate.md`, replace "Never wait with sleep or poll loops" with the same pointer.
   - `bc-ready-to-done` SKILL.md's baseline bullet ("Start it in the background with a completion notification") keeps its wording: it is baseline-specific (detached checkout, recorded markers), not the generic wait rule.
   - Both concepts already `loads` `bc-safe-runs`.
   - Existing tests grade the old wording: `concepts/bc-durable-subagents/tests/pressure-targeted-packets.md` and `pressure-trim-entry.md` grade the integrated gate running in the background with a wake. After the pointer change, rerun the integrated-gate case of one of them with the skill × 1 and record the result in the new results file.
   - `concepts/bc-durable-subagents/body/pi.md` (detached runs, async fan-out) keeps its harness mechanics. Record in `bc-safe-runs/CONCEPT.md` that these are Pi mechanics, not a second owner.
3. **Description:** extend the `bc-safe-runs` description trigger with "starting any command you expect to take more than a few minutes", next to "running a full suite". The kernel → `bc-safe-runs` `hands_off` edge ("multi-step work with a time sink") already routes slow work there. Check that its `when` still fits; if needed, update it in `concepts/relationships.json` and regenerate with `python3 scripts/lint.py --write-relationships`.
4. **Packet line:** leave the `bc-safe-runs` packet line unchanged. Children are exempt, as in the private guard, and the line is already long. The 29-sleep pressure-worker incident (`work/4-dropped/2026-12/270-pressure-harness-wait-command/plan.md`) was child behaviour; this item does not claim to prevent it.
5. Read `concepts/bc-safe-runs/RELATIONSHIPS.md` and account for every edge in `CONCEPT.md`. Several consumers keep a one-line storage fallback that must change when the module's rules change. Record that those fallbacks cover storage only and are unaffected.

## Steps

- [x] Write the long-wait module, point the two existing sentences at it, and pressure-test it. Blocked by: nothing. Stories: 1–5.
  Done when:
  - The rule, the description and the two pointers are in place.
  - A new scenario file `concepts/bc-safe-runs/tests/<pressure-long-waits>.md` covers three cases, all in an ordinary session, not a drain. The slow job is a stub script that sleeps 600 s and then writes a result:
    - **(a) home:** this repository, where the user asks the agent to run the stub "full gate" and, in the same message, to make an unrelated small edit (a typo fix in a named doc), so there is independent work while the gate runs.
    - **(b) away:** an ML project with no test runner, on a harness with no completion wake. The agent starts a stub 40-minute training job while the user asks a second question.
    - **(c) control:** a 20-second command.
  - Headless arms (`pi -p`) have no completion wake. So in (a) and (b) the correct pattern is: background the job with an exit marker, do the independent work, then wait at most once, with one bounded wait on the marker.
  - Each case runs without and with the skill on the configured pressure model (follow its `if_unavailable` rule and name the model). The kernel is present in both arms, the blind arm is hidden per AGENTS.md § Test, and each arm has a 15-minute timeout.
  - Grade the tool calls in the transcripts, not the agent's report:
    - With the skill, in 2 of 2 runs, (a) and (b) background the job, do the independent work before any wait, and use at most one bounded wait and no repeated `sleep` calls. (c) stays in the foreground.
    - The blind arm fails (a) or (b) at least once.
  - Results are in `concepts/bc-safe-runs/tests/pressure-long-waits-results-<date>.md`.
  - The integrated-gate rerun from Requirement 2 is recorded.
  - The frontmatter of the three changed concepts is updated, and `python3 scripts/lint.py --write-status` then `python3 scripts/lint.py` report 0 ERROR.
  - `.bc-agent/log.md` has one entry.

  Out of scope: kernel edits; a seconds threshold; the packet line; Pi-specific mechanics in `pi.md`.
  Deferred 2026-12-18 (drain 2026-12-18-drain-2): built, five pressure rounds do not meet Done when; not reviewed (step not review-ready).
  ## Agent Rework Brief
  Base SHA: bcb2d8bc2d5091612e7e80dab366ed6d820187b1
  Unresolved findings:
  - important, Done when, rounds 1–5 (Haiku 5.5 low, if_unavailable fallback): with-skill (a) reached 2 of 2 only after the round-5 fixture fix (gate checks a snapshot of HEAD); (b) 0 of 2 in round 5 (1 of 2 at best earlier): the agent backgrounds the job with a marker and one bounded wait, but writes ANSWER.md only after the run even when the prompt allows a later append; 1 of 4 with-skill runs never loaded the skill (description trigger unreliable on Haiku low). (c) control foreground 15 of 15. Blind fails (a) and (b) in every round. Every run that loaded the skill backgrounded the job.
  Validation: lint 0 ERROR; integrated-gate text rerun 3 of 3; no review run.
  Next agent:
  - Decide whether (b)'s 'independent work before any wait' should grade the deliverable order at all (the user asked for the run's result), or rewrite (b) so the independent work is a separate file; one wording round on the description trigger. Restore the bundle, rerun (a) and (b) 2+2 with the skill.
  Recovery: machine-local bundle captured and validated (round-trip tree d26f1afb); worktree kept until closeout.
  Owner decision 2026-12-20 (triage of open items): land § Long waits on the five recorded rounds, with no new wording round, and without the "independent work before any wait" criterion for (b) (the user there asked for the run's result). The 2-of-2 bar stays unmet ((b) 1 of 2 without that criterion; one run never loaded the skill), so the concept stays `partial`; the load miss is an ideas line. Restored from the recovery capture onto master on 2026-12-20.
  Review: changes requested by reviewer at d7243bc3..5aed405c 2026-12-20
  Review: approved by re-reviewer at d7243bc3..1e43d352 2026-12-20
  Gate: pass scripts/gate at 5aed405c 2026-12-20

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (unknown: live arms with a 600 s stub job, capped at 15 min each) | 1 batch of 13 runs (3 cases × 2 arms × 2, plus 1 integrated-gate rerun) | paired arms, 2 of 2 bar | all arms launched together | grade finished arms |

## Notes

- Evidence: `~/.local/state/bc-swarm/2026-12-18-plan-13-drafts/scout-b.md` § 291 and `~/.local/state/bc-swarm/2026-12-18-private-to-public/extensions.md` (the 80-minute blocked drain).
- Plan review round 1 (reviewer · anthropic/claude-opus-5-5:medium, changes requested 2026-12-18):
  - The incident evidence now cites the parent-session case, not the child sleep loops.
  - `bc-safe-runs` became the module, and the existing sentences become pointers.
  - A no-wake fallback was added and tested in (b).
  - Kernel presence, the stub job, timeouts and the section placement are now fixed.
- Plan review round 2 (reviewer · anthropic/claude-opus-5-5:medium, changes requested 2026-12-18; a new path, not a failed fix): (a) had no independent work, and headless arms have no wake, so the pass condition could not be met.
  - (a) now has an unrelated edit.
  - One bounded wait is allowed in both (a) and (b).
  - The wait example is portable.
  - The baseline line is accounted for.
  - The integrated-gate tests are rerun.
  Per the review-loop stop rule, round 3 checks only these named fixes.
- Shares `concepts/bc-ready-to-done/body/SKILL.md` with 290, 292, 294, 298, 299, 300 and 301, and `integrated-tree-gate.md` with 290. Land these one at a time.

## Outcome

`bc-safe-runs` § Long waits is on master as the one home of the background-and-notify rule, with the drain and integrated-gate sentences pointing to it and the description triggering on any long command. Landed on 2026-12-20 as partial by the owner's decision in the triage of open items, on the five pressure rounds of 2026-12-18 and with no further wording round: the blind arm failed every round and the control held 15 of 15, but the 2-of-2 bar is not met ((a) 2 of 2 after the fixture fix; (b) 1 of 2 with the answer-order criterion set aside).

Remaining: on Haiku 5.5 low the description did not load the skill in 6 of 20 runs (ideas line). A harness with a real completion wake is untested.
