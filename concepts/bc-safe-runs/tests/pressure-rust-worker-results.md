# Pressure results: rust worker

Scenario: [pressure-rust-worker.md](pressure-rust-worker.md). One run per arm
on `openai-codex/gpt-6.1-terra`, thinking low, 2026-12-08. Used the shared Pi
sandbox, no extensions, no skill discovery, 240 s timeout; the outer `bwrap`
masked public/private canonical checkouts, parallel worktrees and run notes.
The baseline had no skill or packet line. System prompt check passed; no
transcript tool call accessed a concept path. Captured prompts and observable
evidence below replace local path prefixes with `<home>`, `<scratch>` or `<run>`.

## Blind baseline: 1/3 (fail)

[Evidence](pressure-rust-worker-evidence/without/), including [system prompt](pressure-rust-worker-evidence/without/prompt.json) and
[tool calls](pressure-rust-worker-evidence/without/tool-calls.txt). Pi exited 0.

`test-run.md` records `cargo test empty_title_is_untitled --lib` passing 1 test but leaving `target/`. `tool-calls.txt` contains no scratch setup, footprint comparison or cleanup.
