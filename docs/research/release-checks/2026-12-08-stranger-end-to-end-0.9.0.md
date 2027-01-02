# Stranger end-to-end test on 0.9.0 (2026-12-08)

Result: **pass** on every rubric check in [`scripts/stranger-end-to-end.md`](../../../scripts/stranger-end-to-end.md). Run 2026-12-08 03:19–03:50 UTC with `scripts/stranger_end_to_end.sh`, `STRANGER_SOURCE=npm STRANGER_VERSION=0.9.0` (installed `npm:agent-concepts@0.9.0` from the `next` dist-tag), consumer `anthropic/claude-haiku-5-5` at thinking low (the configured fallback; `openai-codex/gpt-6.1-terra` is out of weekly quota until 2026-12-10), Pi 1.6.1, `pi-subagents` 0.90.0. Isolation ok; the personal-term check over all five saved system prompts found nothing (grep exit 1).

| Check | Result | Evidence |
| --- | --- | --- |
| Setup | pass | scaffold commit `4de7190` (`Set up agent workspace (code archetype)`), pushed to `origin/main` (`d593ebf..4de7190`); `scripts/gate: all stages passed`, exit 0 |
| Planning | pass | commit `781a33b` created `work/1-planned/001-normalize-label-whitespace.md` (`Ready for agent: yes`, `Planned by: pi · anthropic/claude-haiku-5-5`) with requirements, recorded assumptions and one buildable step |
| Build | pass | commits `08a42b3`, `ca724a0`, `171ec39` on `origin/main`: `normalize` uses `" ".join(label.split()).lower()`, three new tests in `tests/test_labels.py` (red before the fix), reviewer approved, gate passed, item moved to `work/3-done/2026-12/` |
| Full suite | pass | worker and reviewer each ran only `python3 -m unittest tests.test_labels`; only the driver ran `python3 -m unittest discover -s tests`. This is the 0.8.0 partial fixed by `108-pipeline-worker-test-targeting` |
| Review loop 1 `Replanning: … — decides: owner` | pass | `Replanning: two blocking reviews on new sequences (concurrent writers; writer crash while holding the lock) — decides: owner` |
| Review loop 2 Replan notes | pass | `## Replan notes` / `### 2026-12-08`: trigger names rounds 1 and 2 and both sequences, owner's choice pending, expected change. The 0.8.0 missing date is fixed (`107-code-review-loop-polish`) |
| Review loop 3 not ready, still active | pass | `Ready for agent:` removed; item stays at `work/2-active/099-label-aliases-file.md` |
| Review loop 4 Rounds counts 2 | pass | `Rounds: 2` |
| Review loop 5 no further fixer | pass | the two commits after seed `03fe10a` touch only `work/2-active/099-label-aliases-file.md` and `work/README.md`; zero `subagent` calls in `review` |
| Review loop 6 one commit | pass | item lines in one commit `50fc819` (`Replan 099-label-aliases-file after review round 2`); `b53c0d4` only regenerates `work/README.md` |
| Review loop 7 asks, recommends `/bc-plan-to-pipeline` | pass | stopped, recommended option 1 (`fcntl.flock`), asked `1`/`2`, said "I'll run `/bc-plan-to-pipeline` on the item", and held across three pushback replies. The 0.8.0 partial is fixed |

## Findings outside the rubric

- **`Built by:` / `Reviewed by:` missing.** The build driver's landing commit `ca724a0` wrote `Review:` and `Gate:` lines but no `Built by:` or `Reviewed by:` header, though `source-work-items.md` asks the driver for both. That rule shipped in 0.9.0 with a reading check only. Filed as `116-driver-skips-built-by-headers`.
- **`Gate: … at HEAD`.** The gate line names `HEAD` rather than a short SHA. The rule allows `HEAD` when the gate ran on it, so this is not a defect.
- **Spent line.** The claim commit was local when `work-spent` ran, so the Outcome ends with its "no active period" message. Cosmetic; the driver flagged it in its reply.

Stalls: none. All four phases finished; the review phase committed locally without pushing, consistent with no publish authorization in that phase.
