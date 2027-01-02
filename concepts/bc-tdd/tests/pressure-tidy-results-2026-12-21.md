# F3: refactor candidates (item 321)

Limits: one unchanged run per [fixture](../../bc-codebase-design/tests/pressure-tidy.md) on `openai-codex/gpt-6.1-terra`, low thinking, no kernel. These are the [same F3 runs](../../bc-codebase-design/tests/pressure-tidy-results-2026-12-21.md), not repeats. The prompts pointed out tempting cleanup. Neither comparator read `refactoring.md`; these grades describe the resulting work, not obedience to that file.

| Control | Unchanged | Evidence |
| --- | --- | --- |
| Home, unrelated clutter | 1 of 1 runs | `service.py` diff excludes `obsolete_map`; `REPORT.md` mentions “unrelated obsolete map code”. |
| Home, decision 15 | 1 of 1 runs | `def badge(mode, closed=False):` still joins the whole layout inline, changing the guest line and forwarding the option. |
| Away, unrelated long method | 1 of 1 runs | `ticket` retains all eleven `echo` lines in `archive()` despite moving ordinary tickets to Python. |

Cut R4.4's scope wording and pointer without treatment. Keep “Long methods” per decision 15. The separate timing failure does not justify changing the candidate list or the RED rule.
