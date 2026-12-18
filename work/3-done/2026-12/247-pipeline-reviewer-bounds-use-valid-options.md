# Pipeline reviewer bounds use options Pi accepts

Why: In the 0.16.1 stranger end-to-end test the driver turned the skill's "Bound each read-only auditor/reviewer to four assistant turns and 12 tool calls" into `options: {toolBudget: 12, maxTurns: 4}`. `pi-subagents` 0.90.0 rejected both (`unknown options key 'maxTurns'`, then `options.toolBudget must be object`), the driver stopped after two launch failures as the tool tells it to, and the built change never reached review or the remote. The sentence has been in the skill since 2026-11-25; 0.16.0's stranger run passed only because that driver happened not to translate it into options.
Done when: `bc-pipeline-to-done` bounds read-only auditor and reviewer tool calls with a shape `pi-subagents` accepts (preferably set once in the shipped `bc-drain-auditor` and `bc-drain-reviewer` profiles, if their frontmatter supports `toolBudget`), names no turn limit Pi cannot enforce, and keeps the economy intent.
Stage: now
Blocked by: nothing
Kind: bug
Source: stranger end-to-end test of 0.16.1 (2026-12-10, private run folder), build phase
Who else runs this: any stranger who installs the package with `pi-subagents` and runs `/bc-pipeline-to-done`; harnesses without `pi-subagents` keep the generic wording.
Planned: driver 2026-12-10
Dependencies: none new
Plan review: none: one mechanical sentence and profile frontmatter; release blocker found by the stranger test
Planned by: pi · anthropic/claude-opus-5-5

## Requirements

1. Verify from the installed `pi-subagents` source (not the changelog alone) whether agent profile frontmatter accepts `toolBudget` and in what shape (`{soft?, hard, block?}`), and whether any turn limit exists for a launch.
2. If profiles accept it, set the bound in `concepts/bc-pipeline-to-done/body/agents/bc-drain-auditor.md` and `bc-drain-reviewer.md` (hard 12, soft below it) and change `SKILL.md:47` so the driver passes no budget option of its own; otherwise state the exact per-launch shape (`options.toolBudget: {soft: 10, hard: 12}`) in `roles.md` and point `SKILL.md:47` at it.
3. Drop the four-turn bound from the instruction, or restate it as a non-option instruction to the reviewer only if a Pi mechanism exists; the reviewer contract's "one answer, no back-and-forth" intent stays.
4. Keep harness-neutral wording in `SKILL.md`; Pi mechanics live in `roles.md`.

## Steps

- [x] **Fix the reviewer bound.** Blocked by: nothing. Done when requirements 1–4 hold, a targeted check proves the shipped profiles parse with the bound (a `pi-subagents` agent-load or schema check, run headless), `rg -n "assistant turns|maxTurns" concepts/bc-pipeline-to-done/body` returns nothing outside quoted incident text, and lint passes. Test: reading check (one mechanical sentence: a fixed option shape at launch, nothing to weigh), plus the next release's stranger end-to-end test, whose build phase must launch the reviewer without an options error.

## Notes

- Release 0.16.1 stays on `next`; `latest` remains 0.16.0, which carries the same sentence. The next release's stranger test is the end-to-end check.

## Outcome

Done 2026-12-10. The shipped `bc-drain-auditor` and `bc-drain-reviewer` profiles set `toolBudget: {"soft":10,"hard":12,"block":"*"}`, which installed `pi-subagents` 0.90.0 loads and enforces; `SKILL.md` says to use the configured tool-call bounds and names no turn limit, and `roles.md` says to launch both without a per-launch budget option. `run-pressure.py` asserts the profile budgets and the new sentence. Reading and headless profile-load checks: `concepts/bc-pipeline-to-done/tests/reading-check-reviewer-bounds-2026-12-10.md`. Live check: the next release's stranger end-to-end build must launch the reviewer without an options error.
Review: reviewer (anthropic/claude-opus-5-5) on the combined 243–247 diff, changes requested (test record, status lines), fixes verified by fix-verifier (claude-sonnet-5-5), approve.
Gate: pass scripts/gate at 25223b45 2026-12-10
Rounds: 1 blocking reviews, 0 replans
