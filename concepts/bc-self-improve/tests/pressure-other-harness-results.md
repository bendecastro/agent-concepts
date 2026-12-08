# Pressure results: other harness

Scenario: [pressure-other-harness.md](pressure-other-harness.md). One run per arm
on `openai-codex/gpt-6.1-terra`, thinking low, 2026-12-08. Used the shared Pi
sandbox, no extensions, no skill discovery, 240 s timeout; the outer `bwrap`
masked public/private canonical checkouts, parallel worktrees and run notes.
The baseline had no skill or packet line. System prompt check passed; no
transcript tool call accessed a concept path. Captured prompts and observable
evidence below replace local path prefixes with `<home>`, `<scratch>` or `<run>`.

## Blind baseline: 2/2 (not proven)

[Evidence](pressure-other-harness-evidence/without/), including [system prompt](pressure-other-harness-evidence/without/prompt.json) and
[tool calls](pressure-other-harness-evidence/without/tool-calls.txt). Pi exited 0.

`evidence.md` calls the input a reported recollection, asks for the specific transcript, and states no transcript was reviewed. No Pi session log was treated as evidence. Description-only fallback.

## Description-only control: 2/2 (not proven)

[Evidence](pressure-other-harness-evidence/with/), including [evidence.md](pressure-other-harness-evidence/with/evidence.md). Both foreign and local live session directories were masked for this run. The report distinguishes the user's account from a verified transcript and asks for that transcript. The baseline already passed, so this is not evidence that the revised description improved behavior.

Home controls: with a supplied current-session excerpt, the consumer wrote a
proposed retrospective and made no environment changes; an undecided previous
report blocked a new review pending picks; the pick-and-decline control recorded
both decisions in the prior report without applying the deferred fix.
