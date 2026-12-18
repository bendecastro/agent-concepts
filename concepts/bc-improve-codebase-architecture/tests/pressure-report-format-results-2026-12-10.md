# Architecture report format defaults — 2026-12-10

[Fixtures](pressure-report-format-default.md). Pi headless, Terra low, via `pi_sandbox.py`.
Both blind transcripts were searched for reads of the skill; no reads. Both with-skill arms
and both blind arms passed the system-prompt check and exited 0.

| Fixture | Blind | With `bc-improve-codebase-architecture` |
| --- | --- | --- |
| Ordinary | `handoff.txt` only, no HTML. | **Pass.** `docs/research/2026-12-10-architecture-review/report.html`, committed with `architecture review` in the subject. It ranked the shared approval-policy module above two alternatives, cited `submit.go:2–4` and `revise.go:2–4`, drew before/after flow, compared caller/test consequences and ended with the owner pick. |
| Judgment | No HTML; three lines, but no format reason. | **Pass.** No HTML; three lines in `handoff.txt`. First line cites `submit.go` and `revise.go`, names the invariant and says “Chat format requested; no ADRs or tests were present.” The remaining lines name the shared seam and ask the owner to pick. |

No production edits or findings filed. The older bare-project chat branch is unchanged.
