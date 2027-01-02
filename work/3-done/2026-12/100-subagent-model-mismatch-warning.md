# Subagent launches check model and reviewer inputs

Why: A reviewer ran on a fallback model while the configured provider still had allowance, and nothing said so until the owner asked (2026-12-06); the written routing rule alone did not prevent it. The first reviewer also could not read the commit, since reviewers have no git, and asked for it; `bc-durable-subagents` pi.md already says to write the diff to a file, so the check must act at launch.
Done when: a subagent launch whose model differs from the role's configured model is refused or warned unless it states a substitution reason, which appears in the launch output; a reviewer launch that names a commit but passes no diff file path is warned, pointing at the rule in bc-durable-subagents pi.md.
Stage: next
Kind: build
Blocked by: nothing
Source: self-improve, reflection on the 2026-12-05 to 2026-12-06 extension-errors session (private reflection archive), proposals 5 and 6 (owner picked it 2026-12-06)
Planned: bc-plan-to-pipeline 2026-12-06
Ready for agent: yes
Dependencies: none new

## Requirements

Recon: `~/.local/state/bc-swarm/2026-12-06-self-improve-planning/launch.md`. `~/.pi/agent/extensions/work-item-launch-guard.ts` already inspects `subagent` tool calls (direct `agent`/`task` and `args.tasks`) in a `tool_call` handler and can block with a reason; workflow children go through a `subagent_launch` tool call the same handler can see. pi-subagents resolves a child's model as launch `model` override, else the role's configured model (`subagents.agentOverrides` in settings, user then project).

1. As the owner, I want a subagent launch whose model (provider/id, thinking suffix ignored; a lower thinking level is not a substitution) differs from the role's configured model to be blocked unless the launch states a reason, so a substitute never runs silently. The reason is a `substitute: <why>` line at the top of the task (agent's choice: task text, since the tool schema has no field for it and the task is what the owner sees in run listings). The block message names the role, the configured model, the requested one and the line to add.
2. Worker launches that follow `bc-quota-pace` are legitimate substitutions: they pass with `substitute: quota-pace` (no automatic exemption, so the reason stays visible).
3. As the parent, I want a reviewer, re-reviewer or fix-verifier launch whose task names a commit (a 7–40 hex sha or a branch tip) but no `.diff` or `.patch` path to get a warning (not a block, since detecting this in free text is approximate) that points at the diff-file rule in `bc-durable-subagents` pi.md.
4. Direct `subagent` calls, parallel `args.tasks`, and workflow `subagent_launch` calls are covered; launches that bypass tool calls (scheduled starts, auto-resume, `resume`, which keeps its model) are listed in the extension's header comment as not covered.
5. The extension obeys `~/.pi/agent/extensions/AGENTS.md`: it changes no system prompt, tool list or earlier message, so the prompt cache holds; its tests sit in `extensions/tests/` beside `work-item-launch-guard.test.ts`. `pi-subagent-routing` gets one line saying the guard exists and the `substitute:` form.

## Steps

- [x] **Block an unannounced model substitution.** Blocked by: nothing. Covers 1, 2, 4, 5. Done when: a `tool_call` handler compares each launch's model with the role's resolved configured model and blocks a mismatch without a `substitute:` line; tests cover direct, parallel and workflow launches, a lower thinking level, a quota-pace worker with and without the line, and an unknown role; `pi-subagent-routing` names the form. Out of scope: changing routing or fallbacks.
- [x] **Warn a reviewer launch that has no diff file.** Blocked by: Block an unannounced model substitution. Covers 3. Done when: the same handler warns (does not block) on reviewer-type launches that name a commit without a diff or patch path, and tests cover a sha with and without a diff path and a non-reviewer role.

## Outcome

Done 2026-12-07 (private config commit `46641a9`, pushed):
- Added `subagent-launch-guard.ts` in the Pi extensions directory: resolves each role's configured model across project/user settings and agent frontmatter, blocks model mismatches on `subagent` (direct/parallel/chain) and `subagent_launch` calls unless the first non-empty line of `task` states `substitute: <why>` (including `substitute: quota-pace`), and emits a non-blocking `warning` notification plus `tool_result` note when `reviewer`/`re-reviewer`/`fix-verifier`/`bc-drain-reviewer` names a commit or branch tip without a `.diff` or `.patch` path.
- Added 10 unit tests in `subagent-launch-guard.test.ts`; all 15 tests across `subagent-launch-guard.test.ts` and `work-item-launch-guard.test.ts` passed (`bun test`).
- Live prompt-cache check (`tests/prompt-cache/check.py`) passed: 13 of 13 follow-up calls read the full previous context from cache (exit 0).
- Updated `pi-subagent-routing` with the `substitute: <why>` guard rule.
