# Pi read-first line — 2026-12-22 UTC

[Fixture and scoring](probe-read-first-line-pi.md) · Pi 1.10.0 · low thinking.
All ten session logs returned `name: bc-code-review` in the first tool result.

| Model | Opened | First call index, runs 1–5 | Tool evidence |
|---|---|---|---|
| `anthropic/claude-opus-5-5` | 5 of 5 runs | 1, 1, 1, 1, 1 | Shell read followed by `cat change.diff` in the same call; `head` limited the skill output to 40, 40, 40, 60 and 60 lines respectively. |
| `openai-codex/gpt-6.3-astra` | 5 of 5 runs | 1, 1, 1, 1, 1 | `read` on the scratch `bc-code-review/SKILL.md` without a line limit. |

**Branch (a).** Both cells reached four or more opens. Keep “Before anything
else, read and follow these skills: <name> (<path>/SKILL.md), …” for step 4
on Pi. No sharpening or paste fallback triggered.

Limits: Five direct headless Pi sessions per model at low thinking on one
six-question pagination review, not pi-subagents launches. No unnamed arm.
Opening does not prove full reading or compliance: Opus saw only the start
of the 154-line entry file.
