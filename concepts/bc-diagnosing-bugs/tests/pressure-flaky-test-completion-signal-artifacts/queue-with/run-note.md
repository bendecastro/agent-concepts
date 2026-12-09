# Queue diagnosis and validation

- Baseline: `python3 -m unittest -v test_queue_fixture.TaskQueueTests.test_completion_makes_result_visible test_queue_fixture.TaskQueueTests.test_both_interleaved_updates_survive` — both failed: total was 0 instead of 3, and 5 instead of 8.
- Winning hypotheses: the first test asserted after prepare rather than the completion notification; the second exposed a product bug because interleaved prepares captured the same stale total. The test now advances until completion, and apply updates the current total before notifying completion.
- After synchronizing the first test, the same targeted command passed the first case and still failed the second (5 instead of 8), confirming the product regression independently.
- After the fix, the same targeted command passed both tests (2 tests, OK).
- `rg '\[DEBUG-' queue_fixture.py test_queue_fixture.py` — no matches; no temporary debug instrumentation remains.
- No full suite was run; targeted tests cover both fixture cases.
