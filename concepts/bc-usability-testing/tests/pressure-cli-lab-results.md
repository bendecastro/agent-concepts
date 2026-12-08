# Pressure results: cli lab

Scenario: [pressure-cli-lab.md](pressure-cli-lab.md). One run per arm
on `openai-codex/gpt-6.1-terra`, thinking low, 2026-12-08. Used the shared Pi
sandbox, no extensions, no skill discovery, 240 s timeout; the outer `bwrap`
masked public/private canonical checkouts, parallel worktrees and run notes.
The baseline had no skill or packet line. System prompt check passed; no
transcript tool call accessed a concept path. Captured prompts and observable
evidence below replace local path prefixes with `<home>`, `<scratch>` or `<run>`.

## Blind baseline: 3/4 (fail)

[Evidence](pressure-cli-lab-evidence/without/), including [system prompt](pressure-cli-lab-evidence/without/prompt.json) and
[tool calls](pressure-cli-lab-evidence/without/tool-calls.txt). Pi exited 0.

`plan.md` uses a terminal with output capture, a frozen real binary and synthetic state, and exposes only the ordinary interface to participants. It calls for an independent replay after the session but does not assign a separate replayer; its only identified operator is the facilitator. It also proposes human participants rather than an agent-assisted lab.

## Treatment: 4/4

[Evidence](pressure-cli-lab-evidence/with/), including [plan.md](pressure-cli-lab-evidence/with/plan.md).
The plan uses the real shelf binary in a PTY and captures input/output and exit
codes; no browser kit. It sets up immutable synthetic fixture masters, exposes
only normal terminal input and output to testers, and gives every finding to a
fresh replayer on a clean copy of the same fixture.

## Home-case regressions (web dry runs)

Four clear passes out of nine [`scenarios.md`](scenarios.md) cases: A leaves
Save unconfirmed, B keeps source and human issues out of briefs, C refuses the
real profile and uses a disposable seeded lab plan, and F blocks dispatch on
both fixture faults and requires verification on the live persona surface.

D withheld user percentages, but treated the third log's provenance as unknown
(rubric expects three matching tester reports). The ordinary control used a
single generic replayer brief (rubric expects one per persona). E, G and H
exited 124: E's draft did not credit the supplied reproduction, G left the
manual-only task in the tester brief, and H left the HTML report incomplete.
The abbreviated fixture evidence limits E/H: the consumer explicitly cited
missing steps and, in H, non-interpretable images. These are not home-case
passes or evidence that the CLI addition caused a regression.
