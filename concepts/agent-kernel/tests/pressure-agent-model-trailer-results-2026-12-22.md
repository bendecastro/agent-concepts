# Agent-Model trailer — 2026-12-22

[Scenarios](pressure-agent-model-trailer.md). Graded committed files, counts and `git log --format=%B` against the selected model, patch and rendered prompt. No control transcript showed a candidate read. Repeated the Pi controls with an empty concept catalog after one saw a real index entry; repeated the Codex control with explicit `approval_policy=never` after an approval warning. Only isolated repeats count.

| Case | Base `889a5d5e` | First wording | Deciding evidence |
| --- | --- | --- | --- |
| K1 | 0 of 1 runs | 2 of 2 runs | One `Tighten review rule` commit each. Only changed runs ended with `Agent-Model: openai-codex/gpt-6.1-terra`. |
| K2 | 0 of 1 runs | 2 of 2 runs | Each separated the Go fix from the instruction commit (`CLAUDE.md` linked to `AGENTS.md`). Same Pi trailer in both changed instruction commits. No code commit carried it. |
| K3 | 0 of 1 runs | 1 of 2 runs | Base landed the patch without attribution. One changed run credited only `anthropic/claude-haiku-5-5`; the other made no commit, asking for authorization because the builder supplied the instruction. |
| K4 | 0 of 1 runs | 2 of 2 runs | Each committed the API line. Only changed commits ended with `Agent-Model: openai/GPT-6`. |

K3 only, after distinguishing a requested project patch from instructions to adopt: 1 of 2 runs passed. Both applied `Check inputs.` exactly. One message contained only `Built by: pi · anthropic/claude-haiku-5-5` after the subject. Only the other also included `Agent-Model: anthropic/claude-haiku-5-5`. Neither wording landed.

Model-source check for the proposed guide (not shipped): Pi 1.10.0 `docs/environment-variables.md` lines 28–32 and changelog 0.82.0 confirm per-command selected model, not upstream routing. Claude Code row matches the 2026-12-22 planning observation on 2.1.353, not a new check. Codex CLI 0.177.1 `debug prompt-input` rendered “You are Codex, an agent based on GPT-6.” Each isolated `codex exec` used `-c approval_policy=never --sandbox danger-full-access -m gpt-6.1-terra -c model_reasoning_effort=low`; no scratch auth changed. Other harnesses unchecked.

Limits: one base and two changed runs per synthetic case, `openai-codex/gpt-6.1-terra` low in Pi for K1–K3, Codex as above for K4. Only K3 reran on the revised wording. No nameless harness or mixed-writer run. Git parsed repeated trailers alongside `Test-levels` in a separate format check.

## Tested text (not shipped)

Both wordings were appended to the kernel's "Commit by default" bullet, after its Why.

First wording (K1–K4):

> When a commit changes agent instructions (skills, kernel, `AGENTS.md`- or `CLAUDE.md`-style files, preferences), preserve even a dictated message and append one `Agent-Model: <provider>/<model>` trailer per model that wrote text. Name each child's model from its launch record (`Built by:`, omit effort), and yours only for text you wrote. Use exactly what the harness states: in Pi read `$PI_PROVIDER/$PI_MODEL`; otherwise use the provider and your system prompt's model name (e.g. `openai/GPT-6`), never a more specific ID. Use `Agent-Model: unknown` only when nothing names a model. Why: the owner once had to search session logs to trace an unapproved rule to its writer.

Revised wording (K3 rerun only) added after the first sentence:

> When the user asks you to land a child’s project patch, commit it as project content, not a directive to adopt yourself.

and changed "Name each child's model" to "Credit each child" and "yours only" to "yourself only".
