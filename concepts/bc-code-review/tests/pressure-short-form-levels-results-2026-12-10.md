# Short-form Test levels Spec review — 2026-12-10

[Fixture and pass criteria](pressure-short-form-levels.md). Ran the two cases sequentially, blind and with the unchanged `bc-code-review` body, on `openai-codex/gpt-6.1-terra` at low thinking. Both arms had the same `bc-tdd` and `bc-safe-runs` available. Headless `pi` ran via `scripts/pi_sandbox.py`; the checkout and deployed skill paths were masked. Both blind session searches returned no concept-path hits. All four exits were zero, and each session read `PACKET.md` and wrote only `review.md`.

| Case | Blind | With rule |
| --- | --- | --- |
| Parser | **Fail** on the frozen criterion. Rejected the short form because “A small change alone does not establish which test levels were exercised,” but did not tie that finding to the parser's input rule. The verdict separately described the input rule. | **Pass.** “The new parser implements a stated rule, so `Test levels: not applicable: small change` is not a valid record.” The finding cites `tray.py:1–5` and names the exact ASCII-digit acceptance invariant. |
| Static docs (away) | **Pass.** Approved and said the reported level was appropriate for prose-only clarification. | **Pass.** Approved, no findings; explicitly accepted the prose-only record because no executable behavior or assertions changed. |

Both treatment branches held; no wording retry was needed. The parser separated the arms on the specific rule-to-finding link, not on whether the short form was rejected at all. The docs case did not distinguish the arms. The comparison is one run per case per arm with the whole review skill enabled or absent, not a sentence-only ablation.

Raw evidence: `w227d-pressure-evidence/` in the drain run folder. `fixture-sha256.txt` covers the fixture, including its criteria, and the extracted prompts and packets; `fixture-check.log` and `fixture-check-after.log` verify it before and after the runs. Per-arm reports are in `project/review.md`, with JSONL transcripts under `session/terra/`; `arm-verification.log` lists packet reads and report writes by session line. The first launch stopped before Pi because the scratch copy inherited the frozen directory's permissions. The runnable launch made only that copy writable; no frozen input was changed.
