# A skill is tested outside the project it came from

Why: eight skills turned out narrower than their descriptions because each was drawn from one project or harness and then pressure-tested on a fixture shaped like that same project, so the tests could not see the narrowness.
Done when: the workspace manual requires, for a new or changed skill, a description that states its limits and at least one pressure scenario on a different kind of project from the one it came from, and the pressure-test guide says how.
Blocked by: nothing
Stage: next
Kind: docs
Source: owner decision in chat, 2026-12-08 (narrowness recon of all skills)
Planned: bc-plan-to-pipeline 2026-12-08
Dependencies: none new
Planned by: pi · anthropic/claude-fable-5-2
Built by: pi · anthropic/claude-opus-5-5 · default
Review: pass (independent reviewer on the integrated ready-wave diff, 0 blocking).
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (859 passed, 5 skipped) on tree b1028764, 2026-12-08.
Rounds: 0 blocking reviews
Reviewed by: pi · anthropic/claude-opus-5-5:medium
Ready for agent: yes

## Requirements

1. In `AGENTS.md` § Operations, **Test**, add after the blind-baseline paragraph: "Test a skill away from home. A skill drawn from one project, language or harness gets at least one scenario on a different kind (a network service for a skill born in a browser extension, a project without the usual test runner, another harness). Its description says what it does not cover, and when the away scenario fails the fix is to handle the case or to narrow the description. Why: a fixture shaped like the skill's origin cannot show that the skill is narrower than it claims; a 2026-12-08 recon found eight such skills." A skill whose description already limits it to its origin (one tool, one format, "Pi only") needs no away scenario.
2. In **Implement/Update**, one clause where the description is written: it names the limits.
3. `docs/guides/pressure-test-harness.md`: a short section on choosing the away fixture (smallest runnable project of another kind, generated data, throwaway folder).
4. Applies to skills created or changed from now on; existing skills are covered by `118-audit-performance-measures-first`, `123-performance-skills-ask-for-target` and `124-skills-narrower-than-they-claim`.
5. Not a lint check: whether a description states its limits needs judgment.

### Testing decisions

The manual is not a deployed skill: a reading check that the three texts agree and that `python3 scripts/lint.py` exits 0.

## Steps

- [x] Add the rule to the manual and the guide
  Done when: requirements 1 to 3 are in place, `.bc-agent/log.md` has the entry, and `python3 scripts/lint.py` exits 0.

## Outcome

Added the away-from-home paragraph to the Test operation and the description-limits clause to Implement/Update in `AGENTS.md`, and a "Choosing the away fixture" section to `docs/guides/pressure-test-harness.md`, linked from the manual. Reading check: the three texts agree (away scenario, description states limits, fix is handle-or-narrow; exemption for origin-limited descriptions); lint exit 0.
