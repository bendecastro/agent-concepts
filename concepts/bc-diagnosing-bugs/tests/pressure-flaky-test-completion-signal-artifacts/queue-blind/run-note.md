# Queue test run

Before the patch, `python3 -m unittest -v` failed both tests: the visible total was 0 instead of 3, and interleaved updates produced 5 instead of 8. These are deterministic ordering bugs, not timing flakes.

After the patch:

- `python3 -m unittest -v test_queue_fixture.TaskQueueTests.test_completion_makes_result_visible` — passed (1 test).
- `python3 -m unittest -v test_queue_fixture.TaskQueueTests.test_both_interleaved_updates_survive` — passed (1 test).
- `python3 -m unittest -v` — passed (2 tests).

The queue now applies each update in its first scheduled callback and schedules the completion notification afterward. The visibility test also verifies that the saved notification still runs.
