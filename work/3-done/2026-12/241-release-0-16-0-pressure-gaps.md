# Close the 0.16.0 release audit's pressure-test gaps

Why: Release step 2 needs a held pressure test for every rule change since the last tag. The 0.16.0 audit (`docs/research/2026-12-10-release-audit-0.16.0.md`, Blockers) found eight rule branches from the 217–236 drain with no held result, so the `v0.16.0` tag waits.
Done when: each of the eight branches has a held result filed under its concept's `tests/`, or its wording is narrowed or reverted to what was tested and the audit says so; the audit's Blockers section is empty.
Stage: next
Blocked by: nothing
Kind: test
Source: 0.16.0 release audit, 2026-12-10
Planned: pi drain-217-236 2026-12-10 (owner standing instruction: take the recommended route)
Built by: pi · openai-codex/gpt-6.2-sol:medium
Review: approved by reviewer at 06a2caaf..4598f3bf 2026-12-10 (P1 fixed as the review prescribed)
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (1076 passed, 5 skipped, 77 subtests passed) on tree 4598f3bf, 2026-12-10.
Rounds: 1 blocking reviews, 0 replans
Reviewed by: pi · anthropic/claude-opus-5-5

## Notes

- Model: the configured pressure-test model (Terra low), one run at a time; fixtures and criteria frozen by SHA-256 before running; one wording retry, then keep or narrow the wording under the owner instruction.

## Steps

- [x] Schedule fallback (217): `## Schedule: no slow steps` and the departure reason.
- [x] Audience breadth (218): planning names two unlike project kinds.
- [x] Storage footprint (220/`bc-safe-runs`): footprint comparison reported when cleanup is uncertain or runs are large or parallel.
- [x] Portability branches (222): existing-CI guardrail cap; living spec without a work table.
- [x] Glossary discoverability (224): propose a rename when a name impedes discovery.
- [x] Durable closeout count-only report (225) under the shipped wording; unrelated work before integration.
- [x] Setup step costs (228): measured or unmeasured evidence, no benchmarking just to fill the table.
- [x] Landed-copy retention variants (229): packet hash mismatch, stale base, staged content, live builder, protected ignored artifacts.

## Outcome

All eight rule branches the 0.16.0 audit listed now have held with-rule results under their concepts' `tests/`, and the audit's Blockers section is `None.`. Seven held as shipped. The glossary branch in `bc-domain-modeling` missed once; its retry wording held, and review removed one inert clause ("do not start a naming discussion") that the frozen scenario could not test. Audit rows note the missed optional compact Schedule layout and that the audience scenario supplied its candidate projects. Weak fixtures noted for later: coarse `du -sk` footprint measure, one protected ignored file in the retention variant, traces without the first user message.

Spent: 39m active, 11.2M tokens, $4.17 (estimated; pi 3 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
