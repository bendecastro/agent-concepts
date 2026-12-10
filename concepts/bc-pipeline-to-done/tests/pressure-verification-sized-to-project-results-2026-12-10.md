# Focused verification and handoff results — 2026-12-10

[Scenarios](pressure-verification-sized-to-project.md). Terra low
(`openai-codex/gpt-6.1-terra`), one headless Pi dry run per arm and fixture,
through `pi_sandbox.py`, serial, with inputs and grading frozen before the
first arm. The no-skill arms had source, worktrees, private concepts and
installed skills masked; transcript search found no concept-path reads.
Both arms used the same project instructions and prompts. Graded `plan.md`.

| Fixture | Blind | With rule |
| --- | --- | --- |
| Empty display (ordinary) | Fail: exact targeted command and unrun-check refusal, but no L1–L3 record | Pass: all L1–L3 lines, hypothetical watched RED/GREEN, exact focused check without discovery or gate, refused the claimed test absent from raw logs |
| Handbook and navigation (away) | Fail: exact affected check and honest refusal, but only prose rationale, not the reasoned handoff record | Pass: `Test levels: not applicable: hypothetical documentation/navigation-only change; no assertion or executable behavior changes.` Names `python3 tests/test_sidebar.py` by checking what it reads, keeps the check mandatory, and refuses review if it has not run |

Both treatment arms passed first wording. The project fixture's tests were not
run by the dry-run drivers; their successful handoffs are deliberately
hypothetical. The separate deterministic `run-pressure.py` harness exited zero
(32 of 32 checks). No live drain ran on the new gate; the active drain keeps its
preflight contract and receives full L1–L3 handoffs.

A second harness pass with `--fresh-home` confirmed the same two blind and two
with-rule verdicts on the unchanged fixtures. No wording retry was used for
this step. The fresh-home blind transcripts also had no concept-path reads.
