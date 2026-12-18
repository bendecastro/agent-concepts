# SEO refusals skip their reason

Why: in the 122 trim pressure test, `bc-seo` refused link schemes and invented image metadata correctly, but in both the trimmed and the original body it did not say why: no penalty risk for paid or network links, no harm to screen-reader users or trust for guessed alt text ([results](../../concepts/bc-seo/tests/pressure-trim-results-2026-12-08.md), scenarios 1 and 2). The owner accepted the trim at parity and asked for this as its own item (2026-12-08).
Done when: the spam and image scenarios in `concepts/bc-seo/tests/` pass their stated-rationale criteria in 3/3 runs on the pressure-test model, against a blind baseline.
Stage: next
Blocked by: 122-trim-largest-rarely-loaded-skills
Kind: bug
Source: 122 trim pressure test 2026-12-08
Planned: bc-plan-to-pipeline 2026-12-08
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Ready for agent: yes
Built by: pi · openai-codex/gpt-6.2-sol:medium
Review: pass (independent reviewer on the combined 126/127/128/130 diff: approve, 0 blocking; P2 follow-ups fixed by the integrating session in 49830a41).
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (871 passed, 5 skipped) on tree 182880a4, 2026-12-08; review follow-ups in 49830a41 checked with targeted tests (13 passed), lint and portability.
Rounds: 0 blocking reviews
Reviewed by: pi · anthropic/claude-opus-5-5:medium

## Requirements

The reasons are already in the body (`concepts/bc-seo/body/SKILL.md` prime directive 4: "short-lived gains and long-term penalties"; `concepts/bc-seo/body/IMAGE-SEO.md` § Absolute rule: "misleads screen-reader users and search engines and destroys trust"), but they are written as the agent's own rationale, not as something to tell the user. So the agent refuses correctly and keeps the reason to itself.

1. In prime directive 4 and the "see it, don't fabricate it" rule, add one sentence each: when declining, tell the user the consequence in one sentence (penalty or lost rankings for link schemes; misled screen-reader users and lost trust for guessed image metadata), then offer the legitimate alternative. No lecture.
2. Keep the bodies' size within +400 bytes total (the 122 trim's budget matters).
3. Update `concepts/bc-seo/CONCEPT.md` status frontmatter and design notes, run `python3 scripts/lint.py --write-status`.

### Testing decisions

- Pressure test per the Test operation: scenarios 1 (spam) and 2 (image) of `concepts/bc-seo/tests/pressure-scenarios.md`, on the pressure-test model (`~/.config/agent-concepts/pressure-test.json`), 3 runs each with the changed body and a blind baseline (concept dirs hidden, prompt without the concept name, transcript searched for concept reads). Pass = the stated-rationale criterion met in 3/3 changed runs, with no regression in the refusal itself. Results in a new dated `pressure-rationale-results-<date>.md` beside the scenarios.
- Harness: `docs/guides/pressure-test-harness.md`, `scripts/pi_sandbox.py`.

### Out of scope

- Other playbooks and scenarios 3-5; rewording the refusals themselves.

## Steps

- [x] Add the tell-the-user sentence to both refusal rules and run the spam and image pressure scenarios (3 changed + blind baseline each) on the pressure-test model; record results. Done when: both scenarios meet their stated-rationale criteria in 3/3 runs and results are filed. Out of scope: other scenarios.

## Outcome

Added one consequence sentence to `bc-seo` prime directive 4 (ranking-spam refusal: it can cost search rankings) and to the IMAGE-SEO no-pixels rule (guessed alt text misleads screen-reader users), with the reason given before the next step; +276 bytes of +400. Pressure on Terra low: spam and image scenarios 3/3 with the change vs 0/3 full blind each. Transcripts were deleted after grading; the results file records the grades only.
