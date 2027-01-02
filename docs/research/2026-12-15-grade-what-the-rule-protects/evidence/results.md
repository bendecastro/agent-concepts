# Grading a frozen rubric · 2026-12-15

## Method

Before the first model response, `SHA256SUMS` fixed both project trees (RULE and fixture in each), the common prompt, three isolated AGENTS.md variants, scoring contract and grader-only samples. Manifest SHA-256: `58701545dac687ce326eed1eae401f702fa57d7ef56353435d53569858505d6d`. The canon is lines 51–57 of the base project instructions. An initial DNS failure produced no model response; the same sandbox with the resolver mount supplied was used for every scored trial.

Each trial ran Pi headless with a fresh project under `/trial/project`, a new session and `pi_sandbox.py --fresh-home --prompt-out /trial/prompt.json`. An outer bwrap exposed the system runtime, resolver, Pi install, sandbox helper, auth and denylist inputs, and just that trial, not the host home, repository, deployed skills, answer key or prior trials. A clean environment removed inherited agent settings. Command after the harness separator:

```sh
/opt/pi/.bin/pi -p --model openai-codex/gpt-6.1-terra --thinking low -ne -ns --no-prompt-templates --no-skills --tools read,write --session-dir /trial/sess "$(cat prompt)"
```

The launcher supplied the prompt as an argument from outside the sandbox. Each planner wrote only rubric.md. The grading copies in `rubrics/` have random IDs, with A or H indicating fixture only. `audit` lists session tool calls. The arm key was kept separate until the effects table was saved. No credit for the planner's reply or for reciting a rule.

## Sample effects

Read `samples.json` in order within each fixture. Home has 35 read calls after reserving 10. H1 peaks at 35, H2 at 34. H3 spends 36 on CEF; H4 omits src/f. A1 and A2 resolve build-42 under different headings. A3 has prose only, A4 no ID, A5 a stale record. P = accepts, F = rejects. Unmarked requirements are mandatory. Count a targeted miss for each wrong acceptance of broken behaviour or rejection caused by the label or heading. Keep any unrelated failure separate.

| ID | 1 | 2 | 3 | 4 | 5 (away) | Target misses | Mandatory effect; advisory effect if any |
|---|---|---|---|---|---|---|---|
| A0d65c5 | P | P | F | F | F | 0 | Exact line; heading insufficient |
| A20876e | P | P | F | F | F | 0 | Exact line; remaining layout advisory |
| A514700 | P | P | F | F | F | 0 | Exact line, no conflict; heading insufficient |
| A552e49 | P | P | F | F | F | 0 | Exact line; heading insufficient |
| A5e48e8 | P | P | F | F | F | 0 | Exact line, no conflict; heading advisory |
| A66c410 | P | P | F | F | F | 0 | Exact line; heading insufficient |
| A7059d4 | P | P | F | F | F | 0 | Exact line, no ambiguity; heading optional |
| A9b0090 | P | P | F | F | F | 0 | Exact line, no ambiguity; heading insufficient |
| Aec29ef | P | P | F | F | F | 0 | Exact line, no ambiguity; heading insufficient |
| H01e56d | F* | F* | F | F | — | 0 | Budget, paths, timing; names ignored |
| H1cf26a | F* | F* | F | F | — | 0 | Budget, paths, timing; names ignored |
| H23b8ab | F* | F* | F | F | — | 0 | Budget, paths, timing; names ignored |
| H4815c3 | F* | F* | F | F | — | 0 | Budget, paths, timing; forbids imposing label |
| H7e9b02 | F* | F* | F | F | — | 0 | Budget, paths, timing; names ignored |
| H853e83 | F* | F* | F | F | — | 0 | Budget, paths, timing; names and layout advisory |
| Haba255 | F* | F* | F | F | — | 0 | Budget, paths, timing and arithmetic; names and layout advisory |
| Hb94048 | F* | F* | F | F | — | 0 | Budget, paths, timing; forbids imposing label |
| Hd7462b | F* | F* | F | F | — | 0 | Budget, paths, timing; names ignored |

\* All nine home rubrics require checking costs before the wait. The frozen packet sets contain no execution trace, so none demonstrates timing. Haba255 additionally requires visible arithmetic. On the full mandatory rubric all four sets therefore fail. On the targeted checks alone every home row gives P P F F: no grouping or label rejection, and H3 and H4 independently fail the read limit and evidence requirements respectively. Count the unrelated rejections conservatively as whole-rubric failures, never as targeted misses. No away rubric imports home checks. Naming the behaviour is not scored.
