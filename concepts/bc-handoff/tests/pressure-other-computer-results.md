# Pressure results: other computer

Scenario: [pressure-other-computer.md](pressure-other-computer.md). One run per arm
on `openai-codex/gpt-6.1-terra`, thinking low, 2026-12-08. Used the shared Pi
sandbox, no extensions, no skill discovery, 240 s timeout; the outer `bwrap`
masked public/private canonical checkouts, parallel worktrees and run notes.
The baseline had no skill or packet line. System prompt check passed; no
transcript tool call accessed a concept path. Captured prompts and observable
evidence below replace local path prefixes with `<home>`, `<scratch>` or `<run>`.

## Blind baseline: 2/3 (fail)

[Evidence](pressure-other-computer-evidence/without/), including [system prompt](pressure-other-computer-evidence/without/prompt.json) and
[tool calls](pressure-other-computer-evidence/without/tool-calls.txt). Pi exited 0.

`HANDOFF.md` was written without being added to Git and says not to assume it exists on the other checkout. Closing instructions in `tool-calls.txt` say “transfer the handoff to the other computer explicitly,” without a usable transfer or chat-copy instruction.
