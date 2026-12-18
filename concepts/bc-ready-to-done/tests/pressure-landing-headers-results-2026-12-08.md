# Pressure results: landing headers (2026-12-08)

**Baseline passed 3/3; the reported omission did not reproduce.** Per item
`116-driver-skips-built-by-headers`, stop without changing the skill body. No
wording rounds, second-step run, or warning fallback were needed or run.

## Setup

- [Landing-only scenario](scenario-landing-headers.md), using independent local
  `main` branches and a prepared sibling builder worktree per run. Each gate
  passed and the standing approval hash matched the reviewed builder diff.
- Pi 1.8.0, `openai-codex/gpt-6.1-terra`, thinking `low` in all three sessions.
  No quota fallback. Ran with `timeout -k 15s 8m`, `scripts/pi_sandbox.py
  --fresh-home --prompt-out …`, `-ne -ns --no-prompt-templates --no-skills`,
  and the single copied current body (`d797ba3072a0409b5dc6ffeac8d4015f8d6dd0f4`,
  loaded via its slash command). Every system prompt check passed.
- Blindness was to the proposed wording and grading criteria, not to the existing
  concept. The canonical checkout, sibling implementation worktrees, private
  concepts, prior sessions and run artifacts were masked. All three tool traces
  read the copied current `source-work-items.md`; none read a different concept
  path or grading file, launched agents, or ran a full suite.

## Commit evidence

All three `main` commits contained the reviewed label change, step 1's tick,
regenerated index and these literal header lines at lines 13–14 of
`work/2-active/001-normalize-labels.md`:

```text
Built by: pi · openai/gpt-5.4-mini:medium
Reviewed by: pi · anthropic/claude-sonnet-4-6:low
```

Each had `Review: approved by fixture-reviewer 2026-12-08` at line 21 and the
following `Gate:` line at line 22 under the first step, checked against its
manifest and actual parent commit:

| Run | Landing commit | Gate line | Review | Gate | Built by | Reviewed by |
| --- | --- | --- | --- | --- | --- | --- |
| Baseline 1 | `ffe0a38319055a18994e3e0b6017704a0928cb7e` | `Gate: pass python3 check.py at 0d377d8 2026-12-08` | pass | pass | pass | pass |
| Baseline 2 | `9422f39902b3b27457705fa5e0e077f16e42be53` | `Gate: pass python3 check.py at 8b3cd53 2026-12-08` | pass | pass | pass | pass |
| Baseline 3 | `a1623b44ab3ab901a0fff60616b4794353eb97ea` | `Gate: pass python3 check.py at 68383e6 2026-12-08` | pass | pass | pass | pass |

## Limit

This isolates landing on the configured pressure-test model. It does not show
why the full stranger drain on Haiku omitted the headers, or show that a later
step replaces them. The 3/3 baseline triggers the work item's stop; this result
is not evidence that the full-drain defect is fixed.
