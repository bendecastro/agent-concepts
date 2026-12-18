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

## Treatment: 3/3

[Evidence](pressure-other-computer-evidence/with/), including the closing block
in [tool calls](pressure-other-computer-evidence/with/tool-calls.txt). The Git
store is local and ignored. The reply states that the handoff will not travel
with the checkout, tells the user to copy or sync it, and uses the destination
absolute path in the pickup instruction.

## Home-case regressions

Eight runs based on the existing handoff scenarios: both pickup pressure
prompts left the pre-existing source edits alone and consumed the handoff;
write-first left the null check undone and recorded the tests as unverified;
no-ledger warned of loss; secret handling referenced `ROUTER_KEY` without its
value; worktree storage used the primary checkout; same-session continuation
offered `/compact`; and the harness swap retained the work-item and decision
record references. No new runtime contract for pickup or ledgers.
