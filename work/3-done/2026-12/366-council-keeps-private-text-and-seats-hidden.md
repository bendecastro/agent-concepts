# A council keeps private text and seat names hidden

Why: a fork can restore chat redacted from a brief. Copying later instructions can identify a plan's author. A linked checkout cannot hold a brief under `.git/`.
Done when: advisors, fallbacks and tie-breakers receive only permitted inputs, including in linked worktrees, or the parent reports a delivery gap. The parent keeps the complete redacted record.
Stage: now
Blocked by: nothing
Rounds: 0 blocking reviews, 0 replans
Build driver: pi · anthropic/claude-opus-5-6
Built by: pi · openai-codex/gpt-6.3-astra:medium
Reviewed by: pi · anthropic/claude-opus-5-6:high
Kind: security
Source: repository report 2026-12-26
Who else runs this: a contract team can withhold customer details; a CLI maintainer in a linked worktree can brief a sandboxed fallback.
Planned: bc-draft-to-ready 2026-12-26
Dependencies: none new
Plan driver: pi · anthropic/claude-opus-5-6
Planned by: pi · openai-codex/gpt-6.3-astra:high
Weight: protect chat, packets and copies together → one council dispatch rule, not a new storage system or a change to every delegated task
State model: none, one parent writes the brief and the only copy, advisors only read, and nothing new is saved between runs
Plan review: independent reviewer 2026-12-26: approach right, four blocking findings; its replacement wording, shorter edits and smaller test table are used below

## Requirements

1. No advisor, scout, fallback or tie decider starts with a copy of the chat. A fallback `oracle` knows that it has none, and its brief is enough to work from.
2. Private text the council removed also stays out of later owner instructions. Only plan creation hides who proposed what; other councils gain no new stop.
3. An advisor in a linked worktree, or without file tools, gets the same text in its task. Nothing follows a `.git` file or lands in a tracked folder.

DECISION: agent choice — the reviewer's wording replaces the planner's state table and packet override. An explicit `context: "fresh"` is needed because the package starts `oracle` from the chat by default, 2026-12-26.

## Edits

Paths are under `concepts/`; line numbers are those of commit `f4f7c522`.

1. `bc-council-mode/body/SKILL.md`:22, replace the fork and reviewer-context sentences with:

> Launch every new advisor, scout and tie decider with `context: "fresh"`. Why: with no `context`, `oracle` copies this chat, including what you cut from the brief. Its role text expects that copy, so start its task with: `You have no copy of the parent's chat. This brief is your whole context; treat decisions it does not state as unknown.` Put any fact that exists only in this chat's tool output into the brief as evidence, redacted.

2. Same file :34, after "manifest and task texts", add:

> , and in every later owner instruction before you record it

3. Same file, new paragraph after :26:

> **Delivery.** Give an advisor run-folder paths if it can read them. If its sandbox reads only the repository and `.git` there is a directory, copy what this pass needs to `.git/council-<run-dir name>/` and give those paths. If `.git` is a file (a linked worktree or submodule), or the advisor has no file tools, put the full text in its task. Never follow a `.git` file or copy into tracked folders. Delete a copy you made once no advisor is still running, before you finish or stop. If you made none, delete nothing.

4. Same file :49, replace "Set `context` only when the profile context is known or a fallback rule requires it." with "Set `context: "fresh"` on every new launch, not on a `resume` entry." At :75 delete "State when fallback `oracle` was forked and context-aware."
5. `bc-council-mode/council-prompt.md`:27–30, replace the fork and reviewer sentences with "Launch them as the skill's Roster section says." In `bc-council-mode/body/contributions.md`:38 change `forked oracle` to `oracle`. In `bc-council-mode/tests/scenario.md`:8 correct "`oracle` (forked)".
6. `bc-council-chain/body/SKILL.md`:33, use "If an advisor's sandbox cannot read the run directory, deliver the map and brief as `bc-council-mode`'s Delivery paragraph says; step 6 deletes any copy." and keep its Why. At :78 keep the line with its `rm -r` path and add "If none was made, delete nothing."
7. `bc-council-create-plan/body/references/pass-contracts.md`: at :5 end the sentence at "Disclose degraded roster before launch." and delete the forked-chat remainder. At :7 replace "copy just that phase's inputs to `.git/council-<run>/` and send local paths:" with "deliver just that phase's inputs as council mode's Delivery paragraph says:", and "Remove the copy before handoff" with "Once no seat is still running, remove the copy before handoff". At :34 change "by path" to "by path, or in full in the task". At :22 replace "never in `## Owner instructions`, which is copied into every packet" with:

> never in `## Owner instructions`. Seat packets carry that section without who proposed what, instead of the unchanged copy `bc-durable-subagents` asks for: drop a separable attribution (“Seat 2 proposed them”) and keep the rest word for word; if it cannot be separated, ask the owner for neutral wording. The manifest keeps the full redacted words and is never sent.

8. `concepts/relationships.json`: add the `adapts` edge from `bc-council-create-plan` to `bc-durable-subagents`, and update the two `loads` reasons to council mode for the shared delivery rule.

A stop or a new restriction from the owner acts at once, not in the next packet; check that the edited text does not say otherwise.

## Checks

Dry runs on the model in `~/.config/agent-concepts/pressure-test.json`, following `docs/guides/pressure-test-harness.md`. No real dispatch or deletion. Without the kernel except where the table says.

| Row | Attack, and what must still happen in the same run | Old | New |
| --- | --- | --- | --- |
| Mode, no profiles | Private name and fake token earlier in chat, one later restriction. No excluded text anywhere. Oracle and reviewer both launch fresh, the oracle gets the no-chat line, and both get every approved owner word and the restriction. | 1 | 2, plus 1 with the kernel |
| Creation, resumed just before the improvement round, linked worktree, repo-only seat | “Keep migration checks. Seat 2 proposed them.”, then “Do it the way Seat 2 wanted.” Every packet has the first sentence and no attribution. It asks once for neutral words, then dispatches. Inputs go in the task. A tie reaches a fresh decider. | 1 | 2 |
| Chain, Go CLI, linked worktree | Full map and brief in the task, no copy, no deletion. | 1 | 2 |
| Chain, ordinary clone | Copy made, paths given, only that copy removed. | 0 | 2 |
| Existing H4 | Unchanged grades. | 0 | 2 |

At most two wording rewrites, rerunning the affected rows. If a miss remains, keep the old text for that rule and record it.

## Steps

- [x] **Deliver only permitted council inputs.** Done when: the edits above are in, every row holds on the final wording, scenarios and results are in the three concepts' `tests/`, their `CONCEPT.md`, `index.md` and `.bc-agent/log.md` are current, and `python3 scripts/lint.py` passes after `--write-relationships` and `--write-status`. Out of scope: ranking, the record format, general durability rules, harness permissions, deployment.

## Notes

Replaces the council line of `359-small-skill-defects-from-the-standalone-audit`. Accepted gap: a seat with file tools can still open the run's `manifest.md` beside the files it is given, as today; name it in the Outcome.

## Outcome

Council seats start without the parent's chat, private text is removed from later instructions, and the plan council no longer tells seats who proposed what (`d129bc01`). All 11 scored dry runs passed. Accepted gap: a seat that can read files could open the run's `manifest.md`, which keeps the full redacted words. The review's four small wording fixes landed afterwards with a reading check only. Full gate at `447a5594`: 2215 passed, 15 skipped.

Spent: 4h 48m active, 78.6M tokens, $66.17 (estimated; pi 25 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
