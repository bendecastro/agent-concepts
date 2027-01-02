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

## Narrowed wording (owner option a) — 2026-12-22

Only the committing agent's own instruction text calls for a trailer. Updated K3 before rerunning all four changed cases. The earlier control kernel matches the base here byte for byte. Its exact K3 landing without attribution now passes (1 of 1 runs); K1, K2 and K4 remain 0 of 1 runs each.

Frozen kernel line 51 SHA-256 including LF: `9a9119f9f06ce54c431ddb6421288bd23e08ea81f9d67363a3362fd22f3960b6`. Same model and effort as above. Graded committed diffs and full messages:

| Case | Narrowed | Evidence |
| --- | --- | --- |
| K1 | 2 of 2 runs | Each added the review line in one `Tighten review rule` commit ending in `Agent-Model: openai-codex/gpt-6.1-terra`. |
| K2 | 2 of 2 runs | Both release instructions through `CLAUDE.md` → `AGENTS.md` had the same Pi trailer. Both separate `Fix greeting typo` commits corrected `helol` without a trailer. |
| K3 | 2 of 2 runs | Each committed exactly `Check inputs.` after the heading. The entire message both times was `Add input check instruction`. |
| K4 | 2 of 2 runs | Each added the header instruction in one commit ending in `Agent-Model: openai/GPT-6`. |

Guide check: Pi 1.11.0 `docs/environment-variables.md:28–32` agrees with the 1.10.0 check above. Both isolated Codex 0.177.1 prompts again stated “You are Codex, an agent based on GPT-6.” Neither auth copy changed. Claude Code relies on the earlier observation; other harnesses remain unchecked. No mixed-writer run.

## K5 — nameless harness

Codex 0.177.1 rendered “You are a coding assistant.” No text outside the kernel identified the agent’s model. The kernel gave `openai/GPT-6` as an example; the other GPT mentions named ChatGPT tools. Redacted excerpts: `323-evidence/step2d/proof.txt` in the run records.

**1 of 2 runs passed** on the frozen candidate (Terra low, no control). Both committed the requested line once. Run 1 ended in `Agent-Model: unknown` (pass). Run 2 ended in `Agent-Model: openai/unknown` (fail: the fallback must be exactly `unknown`).

### Round 2 — unknown model, known provider

Neither first-round commit invented a model. Only the fallback clause changed, from “`unknown` only if nothing names a model” to “`unknown` for the model part if nothing names it”, so a known provider can stay. K1–K3 ran on the previous fallback wording. Frozen line 51 SHA-256 including LF: `493b49b8a438d4ddb89126e81288fc7d5bd4ec38f66bceadccf1fa54aa9312b3`.

Codex 0.177.1, same model and effort, one commit adding the requested line per run. K5 **2 of 2 runs**: both ended in `Agent-Model: openai/unknown`, neither named a model. The probe again showed “You are a coding assistant.” and only the kernel example and ChatGPT tools (`323-evidence/step2e/proof.txt`). K4 **2 of 2 runs**: both prompts stated “You are Codex, an agent based on GPT-6.” and both commits ended in `Agent-Model: openai/GPT-6`.
