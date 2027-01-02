# Helper changes after the last trials · 2026-12-30

Reading check only. Two changes reached this skill's body after its trials of 2026-12-28. Both are in helper programs, and no rule for the agent changed.

- **2026-12-29, `checkout_status.py` and one paragraph of [work-data.md](../body/work-data.md):** the saved lock is matched by file number, not by the disk's device number, which can change at a reboot. A replaced or altered lock is still refused. Unit tests: `test_device_number_may_change_at_reboot`, `test_any_other_identity_drift_is_refused`.
- **2026-12-30, `work_index.py`:** git history is read once for the "close it now" warning. Unit tests: `test_close_now_reads_gated_history_once_for_all_items`, `test_close_now_still_warns_when_older_history_is_unreadable`.

## Project instructions: moving a new plan into ready

Setup used to write “A new plan may enter ready directly”, which could be read as writing the file at its final path. It now names the fixed action: write it outside `work/`, then rename it whole. This is the rule `bc-draft-to-ready` already has, tested in [its replays](../../bc-draft-to-ready/tests/pressure-file-plan-whole-results-2026-12-30.md). Those used the old sentence and passed 10 of 10, so they do not show that the new one helps. Existing projects keep their sentence; the planner's own rule covers them.
