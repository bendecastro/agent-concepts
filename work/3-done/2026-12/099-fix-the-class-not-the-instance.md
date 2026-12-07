# A fix round fixes the whole class a failure shows

Why: A fix round fixed only the error sites a failing test named although the same error came from every site of that kind, and the next 40-minute gate failed on four more (2026-12-05).
Done when: bc-code-review's review-loop rules say a failure that shows a class of error is fixed for the class, with the specs that share the failing mechanism run before the regate; a pressure test shows the change.
Stage: next
Kind: concept
Blocked by: nothing
Source: self-improve, reflection on the 2026-12-05 to 2026-12-06 extension-errors session (private reflection archive), proposal 4 (owner picked it 2026-12-06)
Planned: bc-plan-to-pipeline 2026-12-06
Ready for agent: yes
Dependencies: none new

## Requirements

Recon: `~/.local/state/bc-swarm/2026-12-06-self-improve-planning/launch.md`. `bc-code-review`'s Fixer limit says a fixer fixes only the cited findings and asks before touching a component no finding names; nothing says what to do when a finding or a failing check is one instance of a class, or what to run before the next full gate. On 2026-12-05 the parent's own fix packet followed that limit ("do not convert all ~51 sites in this round"), and the next 40-minute gate failed on four more sites of the same error.

1. As a fixer or the session writing a fix packet, I want the Fixer limit to say: when a finding or failing check shows a class (the same mechanism at other sites: one logging call among many, one spec among several that restart the browser), the fix covers every site of the class the fixer can find by search, and names the search used; this is not a change to an unnamed component. A class whose sites need a redesign still stops and asks.
2. As the integrating session, I want the rule to say that before the next full gate the fixer runs every targeted test that exercises the failing mechanism (found by searching for the mechanism, not the file name), so the regate does not find the next instance.
3. The wording follows `bc-prompting-agents`, keeps the section's Why-line pattern, and stays in the Re-review scope and fixer limits section (the one home); the relationship edges named in Agents AGENTS.md are checked.
4. A two-arm pressure test (baseline without the clause, treatment with it) on a scenario where a gate failure names one of several identical sites shows the treatment fixing all sites and running the mechanism's tests, graded from artifacts per `docs/guides/pressure-test-harness.md`, before deploy.

## Steps

- [x] **Write the class-fix clause and its pressure test.** Blocked by: nothing. Covers 1–4. Done when: the clause is in `concepts/bc-code-review/body/SKILL.md`, the scenario and results are under `concepts/bc-code-review/tests/`, the treatment passes in at least 2 of 3 runs while the baseline does not, and the concept is deployed with `scripts/deploy-local-skills.py`. Out of scope: changing the stop rule.

## Outcome

Done 2026-12-07:
- Extended `**Fixer limit.**` in `concepts/bc-code-review/body/SKILL.md` (`## Re-review scope and fixer limits`) so findings/failures exposing a failure class require fixing every site found by search (naming the search, stopping only for redesigns) and running every targeted test exercising the failing mechanism before the next full gate. Confirmed `bc-pipeline-to-done` and `bc-subagent-driven-development` remain unaffected.
- Pressure-tested (`concepts/bc-code-review/tests/pressure-class-fix.md`, `pressure-class-fix-results-2026-12-07.md`) on `openai-codex/gpt-6.1-terra` (`--thinking low`, 3 runs per arm): changed arm passed 2/3 (fixing all 5 sites across 4 files, naming the search, and running all 4 mechanism test files) while pre-change baseline passed 0/3.
- Deployed symlinks via `scripts/deploy-local-skills.py` and updated `CONCEPT.md`, `docs/status.md`, `index.md`, and `.bc-agent/log.md`.
