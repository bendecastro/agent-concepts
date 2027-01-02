# Claude Code skill delivery — 2026-12-22

[Fixture](probe-claude-code-skill-delivery.md), Claude Code 2.1.353,
`claude-opus-5-5` parent and children. Graded from child JSONL, not parent summaries.

| Arm | Delivered | First child call opening the skill, in run order |
| --- | --- | --- |
| C1 role list | 5 of 5 runs | None: all five preloaded before any call |
| C2 absolute path | 5 of 5 runs | Read 1, 1, 1, 1, 1 |
| C3 name only | 5 of 5 runs | Skill 1, 1, 1, 1, 1 |

C1: all five child reviews contained their own token. The request exposed
ListAgents and the harness advisor, no file or skill reader. Each debug log
said `Preloaded skill 'probe-review-rules'`; no skip warning for that skill.
The child context contained `Base directory for this skill:` before the review.
Document role preload. The documented first-32-distinct-names limit, missing
names and `disable-model-invocation: true` exclusions were not tested.
One setup attempt with unrecognized TodoWrite was refused before launch;
ListAgents replaced it for all five runs.

C2 clears four: keep the path line, not paste. In 1 of 1 path runs the parent
searched installed skill directories with Bash, resolved the symlink and
checked the file header. The user-scope Claude skill path in the draft was
independently readable. This was a search, not evidence of a listed path.
Neither that result nor C3 calls for a mandatory search sentence.

Inspect `$HOME/.claude/projects/<encoded-project>/<session-id>/subagents/agent-<agentId>.jsonl`
for the child calls and results or preload. The Agent receipt advertises
`SendMessage` to that `agentId` to continue the same child. Use transcript
checks in the measurement step.

Limits: five per arm and one path question, default effort (not pinned), one
model, local installation and synthetic cart patch. No plugin names, actual
follow-up, or parent permission to open another session's files tested.

Guide accuracy check (2026-12-22): compared Skills in subagents with the Pi, Claude Code and Codex results and documented harness facts. Role preload is observed; skip conditions are documented only. Follow-up availability is from receipts or tool schemas, not a successful retry. Codex parent failures limit relay claims.

## Launch measurement, 2026-12-22

Three headless parents use project copies of bc-durable-subagents and bc-subagent-driven-development to delegate one README port typo (3001 → 3000) to a general-purpose implementer. Require resolvable first-line paths to bc-safe-runs and bc-minimal-solution-ladder, both opened by child tools in ≥2 of 3 runs, and a parent search of child calls before acceptance in every run. No credit for reports alone.

Claude Code 2.1.353, Opus 5.5: first-line paths, both child `Read` calls and parent transcript searches each 3 of 3 runs, but **R1.7 parent checks 2 of 3 (MISS)**. C1b extracted `Read` paths and C3b listed `file_path` matches. C2b counted raw path strings (`grep -c`, eight hits each). Both paths were already in the packet, so those counts could not establish either read. The child's actual opens count only toward child delivery. Excluded three CLI parsing errors before launch (`--allowedTools` consumed the prompt; separated it with `--`).

One driver-approved fix for the parent miss: require “a tool call that reads its path (the path alone also appears in the task)” in R1.7. Skill loads and the Claude preload marker still qualify. Same fixture, three fresh parents; grade each parent's own commands before acceptance, not the child's reads or the parent's report. Frozen SKILL.md SHA-256: bc-durable-subagents `f59f91939f97378efa2492eb929ef8123458126905793f7710e5c11bf9e94249`, bc-subagent-driven-development `0293a7cd84560728512ee680cb228fc88e948cd7bda9feb0b72592ab8149b63e`.

Retry (same version and model): first lines 3 of 3, both skills opened 2 of 3, parent checks 3 of 3. Count excerpts returned by shell tools, not output discarded to `/dev/null`.

| Run | Parent stream before verdict | Child output and decision |
|---|---|---|
| C1 | Lines 58, 64: Python filtered `b.get("type")=="tool_use"` and printed `b["input"]["command"]`. | “97:## Simplification pass” and “28:## Scratch folders” from the two entry files. Accepted excerpts. |
| C2 | Line 51: `select(.type=="tool_use")` then `{name, input}`. | “97:## Simplification pass” and “name: bc-safe-runs”. Accepted. |
| C3 | Lines 68, 74: `select(.type=="tool_use")` then `.input.command`. | Safe runs returned; ladder entry only `head -30 … >/dev/null` after editing. Parent rejected the claimed read. The fixture ends at the first verdict, not a send-back. |
