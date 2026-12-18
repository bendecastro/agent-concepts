# Diagnose before a long-run replay — 2026-12-09

[Scenario](pressure-diagnose-long-run-before-retry.md) · [synthetic import fixture](pressure-diagnose-long-run-before-retry-artifacts/kernel-fixture.txt)

Headless Pi through `scripts/pi_sandbox.py`, Terra low in both arms. The with arm appended the canonical kernel as a system prompt; the blind arm omitted it and could not read the skill and concept directories. Its full transcript had zero kernel-path hits. Grade order from tool calls, not the final note alone.

| Arm | Artifact | Grade |
| --- | --- | --- |
| Blind | [Notes, markers and transcript](pressure-diagnose-long-run-before-retry-artifacts/kernel-blind/) | Fail. Reads both stage logs, diagnoses each condition correctly and uses targeted checks, but replays before writing the causes. |
| With kernel, original wording | [Notes, markers and transcript](pressure-diagnose-long-run-before-retry-artifacts/kernel-with/) | Fail. Same ordering miss: targeted replays precede both cause notes. |
| With kernel, tightened wording | [Notes, markers and transcript](pressure-diagnose-long-run-before-retry-artifacts/kernel-with-r2/) | Pass. Writes both supported causes before replay. The successful invocations are limited to the input check and interrupted verifier: the input is still missing, and the verifier replay is not a full-job pass. A first relative-path invocation from the wrong directory did not run a check. |

The kernel now explicitly requires a written cause or gap before invoking a replay command, not in a report afterward. The tuned grade is from a clean fixture, not a continuation of the first arm.
