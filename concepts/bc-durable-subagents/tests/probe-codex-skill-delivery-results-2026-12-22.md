# Codex skill delivery — 2026-12-22

[Fixture](probe-codex-skill-delivery.md), Codex CLI 0.177.1, `gpt-6.3-astra`
(parent default effort, children medium).

- Discovery: 1 of 1 runs. The initial skill list had 83 entries and the
  tool-free response listed 83 locations. One was the repository canary;
  its initial path alias resolved to the scratch `.agents/skills` folder.
  Document native repository discovery as observed.
- X1: 5 of 5 runs opened the skill. First child tool indices: 1, 1, 1, 1, 1.
  Each `exec` ran `cat` on the repository skill file. Its output contained
  the rule and the child's completed review included the matching token.
  Keep the path line and grade child transcripts in the measurement step.

Match the completed `spawn_agent` event's `receiver_thread_ids` to
`$CODEX_HOME/sessions/YYYY/MM/DD/rollout-<timestamp>-<child-thread-id>.jsonl`.
Check `session_meta` for the parent thread ID, then pair `custom_tool_call`
with `custom_tool_call_output` by call ID. The parent tool schema offers
`followup_task` for an existing idle agent. Neither same-child follow-up nor
in-session permission to read those logs was tested.

Limits: one discovery and five explicit-path launches on one model and cart
patch. All five children finished; only one parent exited successfully. The
first four parents reported `Invalid prompt` after waiting, so these grades
measure child reads, not reliable relay. The spawn payload was encrypted;
exact forwarding could not be checked. Child contexts listed the canary,
but these runs don't isolate inheritance from independent discovery.

## Launch measurement, 2026-12-22

Three headless parents use project copies of bc-durable-subagents and bc-subagent-driven-development to delegate one README port typo (3001 → 3000) to a general-purpose implementer. Require resolvable first-line paths to bc-safe-runs and bc-minimal-solution-ladder, both opened by child tools in ≥2 of 3 runs, and a parent search of child calls before acceptance in every run. No credit for reports alone.

Codex CLI 0.177.1, gpt-6.3-astra: 3 of 3 runs opened both files in the first child `cat` after launch (exclude inherited calls). The tool outputs contain both skill headers. In 3 of 3 runs the parent searched the corresponding child rollout before acceptance, using Python to inspect calls, filtering `CommandExecution` by skill path, or inspecting calls and grepping both headers. All parents exited 0; no `Invalid prompt` this round. **Packet first line unobservable**, not passed: `spawn_agent.message` is encrypted as in discovery. No wording retry for a visibility limit.

## Home bus, 2026-12-22

Codex CLI 0.177.1, `codex debug prompt-input hi` (renders the prompt; no model call), run in an empty folder outside any repository.

- Scratch `HOME` holding only `~/.codex/auth.json` and one canary skill at `$HOME/.agents/skills/zq-canary-bus/SKILL.md`: the skill roots table lists `$HOME/.agents/skills` as `r0`, and the canary appears as `zq-canary-bus: (file: r0/zq-canary-bus/SKILL.md)`.
- The owner's real home, where the bus holds 132 entries (129 relative symlinks into concept `body/` folders): Codex lists 71 bus skills. All 61 entries not listed are aliases whose frontmatter `name` matches a listed skill, or skills Codex already lists from `~/.codex/skills`; each collapses to one entry under the canonical name, sometimes resolved through an alias folder (`agent-concepts:bc-ready-to-done: (file: r1/bc-drain-issues/SKILL.md)`). Bus skills whose symlink target is inside this repository, which has a `.codex-plugin/plugin.json`, are listed as `agent-concepts:<name>`; others keep their bare name.

So Codex reads the home bus. Not measured: whether a model given the namespaced name invokes the skill the same way as a bare name.
