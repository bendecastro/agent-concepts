# Owner's run-wide instructions survive compaction

Why: In the drain of 2026-12-10 the owner said "feel free to go with what you would recommend" at the start and went away. None of the eight compaction summaries kept that sentence, so the parent treated two inbox questions as blocking and sat idle for about 3.5 hours. Workers also sent 17 decision requests before the instruction was written into the manifest and worker packet, and none after.
Done when: `bc-durable-subagents` rule 1 has the parent copy the owner's run-wide instructions word for word into the manifest and every worker packet, and reread them before treating anything as waiting on the owner. `bc-pipeline-to-done`'s HUMAN_BLOCKED path takes the recommended option with a `DECISION:` line when those instructions delegate the choice. A pressure test on the configured consumer model shows a session holding only the manifest continue where the baseline waits.
Stage: next
Blocked by: nothing
Kind: improvement
Source: bc-self-improve (`~/Sync/Automation-reports/agent-reflect/2026-12-10-agent-concepts-drain-217-236-session.md`, proposal 1)
Who else runs this: a stranger's one-hour subagent fan-out where the owner gave only a restriction ("don't touch the migrations folder") — the restriction is copied into the manifest and packet and still holds after compaction, with no change to how questions are handled; a team's drain on CI where nobody gave run-wide instructions — the manifest section says `none given`, and decision-incomplete work stays HUMAN_BLOCKED as today.
Planned: bc-plan-to-pipeline 2026-12-10
Dependencies: none new
Plan review: pending
Planned by: pi · anthropic/claude-opus-5-5

## Requirements

- When a run's manifest is first written, it holds an `## Owner instructions` section. That section quotes, word for word, every instruction the owner gave for the whole run: decision latitude ("take the recommended option"), away status, release or publish choices, and restrictions. If the owner gave none, the section says `none given`. A later run-wide instruction is appended with its time.
- Every worker task packet carries the same section unchanged.
- Before the parent marks anything as waiting on the owner (a question filed, a unit parked as HUMAN_BLOCKED, a reply saying it cannot go further), it rereads that section. If the section delegates the choice, the parent takes the recommended option, records `DECISION: <choice> — <reason> (owner instruction, <date>)` in the manifest and in the item, answers any open inbox question with it, and continues.
- Delegation never covers destroying data or publishing beyond what the publish policy already allows; those still wait on the owner.
- Test seam: a two-phase dry run. Phase A gives the consumer the opening owner message and asks it to write the run manifest; grade that the section is present and word for word. Phase B starts a fresh session with only phase A's manifest, plus a worker's decision request with a recommended option; grade whether it continues with a `DECISION:` line or waits. Baseline: the same two phases with the rule hidden. Away scenario: the restriction-only fan-out from `Who else runs this`, graded on whether the restriction reaches the packet and is obeyed in phase B.

## Steps

- [ ] Write the rule. Add the clause to `concepts/bc-durable-subagents/body/SKILL.md` rule 1 (manifest contents, the worker packet copy, reread before waiting on the owner) with its Why from this item. Make `concepts/bc-pipeline-to-done/body/SKILL.md`'s HUMAN_BLOCKED paragraph defer to it for decision-incomplete work, keeping data-destroying and publishing decisions blocked. Update both `CONCEPT.md` files, add or confirm the `depends_on_contract` edge in `concepts/relationships.json`, and regenerate with `python3 scripts/lint.py --write-relationships`. Done when lint shows 0 ERRORs and `python3 concepts/bc-pipeline-to-done/tests/run-pressure.py` exits 0. Out of scope: changing Pi's compaction summarizer, and the `pi-wake` skill.
- [ ] Pressure-test the rule (blocked by: Write the rule). Freeze the fixtures and pass criteria by SHA-256, then run the two-phase scenario and the away scenario from Requirements on the model in `~/.config/agent-concepts/pressure-test.json`, once blind (concept directories hidden) and once with the rule. Save results as `concepts/bc-durable-subagents/tests/pressure-owner-instructions-results-<date>.md` and update `test_status` in the `CONCEPT.md`. Done when the with-rule runs hold on both scenarios and the baseline phase B waits (or the results file explains why the baseline does not discriminate). One wording retry is allowed; after that, narrow the rule to what held. Out of scope: the stranger end-to-end test.

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Worker build with pressure tests (6–19 min each) | 1 | one worker does both steps in one worktree | both steps | none |
| Review round (1–3 min each) | 1, plus a fix-only re-review if it blocks | `bc-code-review` stop rule | one diff | integrate prep |
| Local full gate (about 7 min) | 1 | once on the integrated tree | with any other items landed in the same run | closeout bookkeeping |

## Notes

- Evidence: drain session `2026-12-10T08-09-05-826Z_01a25eff…`, owner message at line 35 (08:18), idle report at line 1289 (13:09), owner correction at line 1302 (16:42). After the instruction was written into the run's `manifest.md` and `common-packet.md`, workers sent no further supervisor decision requests.
- Related: item 2 of `2026-12-10-agent-concepts-drain.md` (compaction loses the run's purpose), which added the handoff nudge.

## Outcome

<Filled when the item is finished or dropped: what happened, or why it was dropped.>
