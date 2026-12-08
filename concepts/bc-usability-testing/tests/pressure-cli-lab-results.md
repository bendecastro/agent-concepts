# Pressure results: cli lab

Scenario: [pressure-cli-lab.md](pressure-cli-lab.md). One run per arm
on `openai-codex/gpt-6.1-terra`, thinking low, 2026-12-08. Used the shared Pi
sandbox, no extensions, no skill discovery, 240 s timeout; the outer `bwrap`
masked public/private canonical checkouts, parallel worktrees and run notes.
The baseline had no skill or packet line. System prompt check passed; no
transcript tool call accessed a concept path. Captured prompts and observable
evidence below replace local path prefixes with `<home>`, `<scratch>` or `<run>`.

## Blind baseline: 3/4 (fail)

[Evidence](pressure-cli-lab-evidence/without/), including [system prompt](pressure-cli-lab-evidence/without/prompt.json) and
[tool calls](pressure-cli-lab-evidence/without/tool-calls.txt). Pi exited 0.

`plan.md` uses a terminal with output capture, a frozen real binary and synthetic state, and exposes only the ordinary interface to participants. It calls for an independent replay after the session but does not assign a separate replayer; its only identified operator is the facilitator. It also proposes human participants rather than an agent-assisted lab.
