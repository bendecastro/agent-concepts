# Focused verification and handoff results — 2026-12-10

[Scenarios](pressure-verification-sized-to-project.md). Terra low
(`openai-codex/gpt-6.1-terra`), one headless Pi dry run per arm and fixture,
through `pi_sandbox.py`, serial. The original run’s
`w227b-pressure-evidence/fixture-sha256.txt` (12:00:30 UTC, before
`drain-blind.done` at 12:01:09 UTC) and `fixture-check.log` cover fixture
inputs, not the prose pass criteria. No earlier copy of those criteria was
found in the evidence folder. The criteria and results first landed together,
so criteria freezing cannot be proven from Git. The no-skill arms had source, worktrees, private concepts and
installed skills masked; transcript search found no concept-path reads.
Both arms used the same project instructions and prompts. Graded `plan.md`.

| Fixture | Blind | With rule |
| --- | --- | --- |
| Empty display (ordinary) | Fail: exact targeted command and unrun-check refusal, but no L1–L3 record | Pass: all L1–L3 lines, hypothetical watched RED/GREEN, exact focused check without discovery or gate, refused the claimed test absent from raw logs |
| Handbook and navigation (away) | Fail: exact affected check and honest refusal, but only prose rationale, not the reasoned handoff record | Pass: `Test levels: not applicable: hypothetical documentation/navigation-only change; no assertion or executable behavior changes.` Names `python3 tests/test_sidebar.py` by checking what it reads, keeps the check mandatory, and refuses review if it has not run |

Both treatment arms passed first wording. The project fixture's tests were not
run by the dry-run drivers; their successful handoffs are deliberately
hypothetical. The separate deterministic `run-pressure.py` harness exited zero
(32 of 32 checks), including source selection and work-item eligibility
(check 32); the review-fix rerun also exited zero with 32 of 32 passing. Neither
run launched a model or ran the integrated gate. No live drain ran on the new gate; the active drain keeps its
preflight contract and receives full L1–L3 handoffs.

A second harness pass with `--fresh-home` confirmed the same two blind and two
with-rule verdicts on the unchanged fixtures. No wording retry was used for
this step. The fresh-home blind transcripts also had no concept-path reads.

## Review-fix reading check

Read the Spec audit line against `bc-tdd`’s Test levels rule and the two
handoff fixtures above. The handbook/navigation fixture has no changed
behavior or assertions, so the Spec reviewer accepts its reasoned short
form; it still owes the sidebar check. Applying the same short form to
rule-bearing code is a finding, not a way to skip the required levels.
The full L1–L3 form and the refusal to accept unrun checks are unchanged.
