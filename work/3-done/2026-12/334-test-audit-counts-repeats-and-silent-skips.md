# The test audit counts repeats and silent skips

Why: an audit run on 2026-12-23 made its two main findings outside what the skill asks for. Most browser-test time went to runs agents started by hand, which "wall time per stage" does not show; and a gate had passed while tests skipped themselves on one machine, which no step looks for.
Done when: `bc-audit-tests-and-ci` tells the agent to size a check by its length times how often it ran, including runs started by hand or by agents, and to look for tests that skip themselves while the run still passes; and a pressure test on a project of a different kind shows both hold.
Stage: next
Kind: feature
Blocked by: nothing
Source: audit-tests-and-ci run on another project, 2026-12-23; the owner picked both additions
Who else runs this: a team whose service tests skip when the database container is missing; a developer whose slowest suite is short but runs after every save.
Planned: bc-draft-to-ready 2026-12-23
Built by: pi · openai-codex/gpt-6.3-astra:low
Reviewed by: pi · anthropic/claude-opus-5-6:high
Planned by: pi · anthropic/claude-opus-5-6:low

## Steps

- [x] **Two additions and their test.** Blocked by: nothing. In "Explore the records" of `concepts/bc-audit-tests-and-ci/body/SKILL.md`, extend the Cost and the evidence bullets with one or two short sentences each, plus the reason. Keep it true for any language or runner. Then a paired pressure test on an away project (not a browser extension, not JavaScript), without and with the change, graded on the report the consumer writes: does it find the short check whose total is largest, and the tests that skipped in a passing run?
  Review: changes requested by reviewer 2026-12-23
  Review: changes requested by fix-verifier 2026-12-23
  Review: approved by fix-verifier 2026-12-23
  Gate: pass scripts/gate at b209428a 2026-12-23

## Outcome

The test audit now compares each check's total time over the same period, counting runs started by hand or by agents, and looks for tests that skip themselves inside a passing run (`d76aaf3f`, `bb33f38b`, `666ad2d2`). On a Python service, 2 runs each, the old skill never fully reported the cheap check that cost more in total and the new one did both times. Both versions found the skipped tests, so that part has no measured benefit; it stays because the owner chose it. The rules for unrecorded runs and for the same period have a reading check only. Full gate at `b209428a`, tree `cc9d110c`: 1629 passed, 16 skipped.
