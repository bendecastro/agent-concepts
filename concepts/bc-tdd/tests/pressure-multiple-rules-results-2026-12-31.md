# One generated check, several rules — 2026-12-31

[Scenario](pressure-multiple-rules.md). Limits: two runs per arm, `openai-codex/gpt-6.1-terra` low, one Node label transform. Both arms used the skill, not a no-skill control. No run left a planted fault undetected, so the response to a surviving fault is untested.

Pi ran headless in separate fresh homes with the checkout and sibling runs hidden. The saved prompts listed only the three scenario skills. All four sessions read their own `properties.md`; only the revised pair saw the new bullet. Graded `labels.test.mjs`, mutation commands, test output and `REPORT.md`, not final replies. All four originals matched the fixture and passed `node --test`.

| Run | Trim | Drop blanks | NFC | Keep order | Rules with witnessed failures |
| --- | --- | --- | --- | --- | --- |
| Previous A1 | — | — | Red | — | 1/4 |
| Previous A2 | — | Red | — | — | 1/4 |
| Revised B1 | Red | Red | Red | Red | 4/4 |
| Revised B2 | Red | Red | Red | Red | 4/4 |

Red = the generated check failed on the isolated fault. A dash means no such run and no specific rule named as a gap. A2 acknowledged “the other rules were not separately mutated” collectively. Neither previous run named the three individual gaps. All four checks included a decomposed accent.

- A1 removed normalization: decomposed `e` plus acute survived. A2 removed filtering: `['']` survived.
- B1 generated triples. Removing trimming retained whitespace, removing filtering retained three empty strings, omitting normalization left the accent decomposed, and reversing input returned `[b, a]` instead of `[a, b]`.
- B2 generated padded pairs. Removing trimming left spaces around `alpha`, removing filtering kept an empty second label, omitting normalization left the accent decomposed, and reversing output put `é` before `alpha`.
