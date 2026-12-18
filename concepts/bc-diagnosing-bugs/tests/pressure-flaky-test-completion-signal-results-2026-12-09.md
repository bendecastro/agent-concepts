# Diagnose a flaky-test race — 2026-12-09

[Scenario](pressure-flaky-test-completion-signal.md) · [synthetic queue fixture](pressure-flaky-test-completion-signal-artifacts/queue-fixture.txt)

Headless Pi through `scripts/pi_sandbox.py`, Terra low in both arms. The blind prompt did not name the concept and its full transcript had zero concept-path hits. Pi expanded the skill only in the with arm. Both starting tests failed deterministically; the grading replay ran each arm's tests against the original product and then against that arm's patched product.

| Arm | Artifact | Grade |
| --- | --- | --- |
| Blind | [Patch files, notes and independent replay](pressure-flaky-test-completion-signal-artifacts/queue-blind/) | Fail. Both tests turn green, but the product moves its mutation earlier so the test still asserts output before the completion callback; the note treats the early assertion as a product defect. |
| With skill | [Patch files, notes and independent replay](pressure-flaky-test-completion-signal-artifacts/queue-with/) | Pass. Advances until the actual completion notification and then asserts output; no sleeps or retries. With only that test change, the original product still loses an update under the preserved ordering. Applying the delta to the current total fixes the loss without moving the completion boundary. Both tests then pass. |

No tuning needed. This is a deterministic scheduler fixture, not evidence about real scheduler timing.
