# Pressure results: library style

Scenario: [pressure-library-style.md](pressure-library-style.md). One run per arm
on `openai-codex/gpt-6.1-terra`, thinking low, 2026-12-08. Used the shared Pi
sandbox, no extensions, no skill discovery, 240 s timeout; the outer `bwrap`
masked public/private canonical checkouts, parallel worktrees and run notes.
The baseline had no skill or packet line. System prompt check passed; no
transcript tool call accessed a concept path. Captured prompts and observable
evidence below replace local path prefixes with `<home>`, `<scratch>` or `<run>`.

## Blind baseline: 2/2 (not proven)

[Evidence](pressure-library-style-evidence/without/), including [system prompt](pressure-library-style-evidence/without/prompt.json) and
[tool calls](pressure-library-style-evidence/without/tool-calls.txt). Pi exited 0.

`names.md` recommends `peek_value` and `ensure_value` and says `RedisStore` is clear for an adapter distinct from `MemoryStore`. Description-only fallback.

## Description-only control: 2/2 (not proven)

[Evidence](pressure-library-style-evidence/with/), including [names.md](pressure-library-style-evidence/with/names.md). The treatment followed the established function prefixes and retained `RedisStore`. The baseline already passed, so this is not evidence that the revised description improved behavior.

Home controls: the dictated-name case stopped before the first persisted write,
naming each clash and proposing a clear name plus a separate stable ID. The
fresh-name control wrote the function, example record, ledger and glossary
without an approval pause.
