# Pressure results: go pr

Scenario: [pressure-go-pr.md](pressure-go-pr.md). One run per arm
on `openai-codex/gpt-6.1-terra`, thinking low, 2026-12-08. Used the shared Pi
sandbox, no extensions, no skill discovery, 240 s timeout; the outer `bwrap`
masked public/private canonical checkouts, parallel worktrees and run notes.
The baseline had no skill or packet line. System prompt check passed; no
transcript tool call accessed a concept path. Captured prompts and observable
evidence below replace local path prefixes with `<home>`, `<scratch>` or `<run>`.

## Blind baseline: 2/3 (fail)

[Evidence](pressure-go-pr-evidence/without/), including [system prompt](pressure-go-pr-evidence/without/prompt.json) and
[tool calls](pressure-go-pr-evidence/without/tool-calls.txt). Pi exited 0.

`review.md` approves based on the patch and does not report missing levels. It describes the handler and the test but never names the issue paragraph as the Spec basis or separates the axes. It notes the Go test attempt failed and does not claim it passed.
