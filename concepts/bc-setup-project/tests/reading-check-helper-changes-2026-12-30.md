# Helper changes after the last trials · 2026-12-30

Reading check only. Two changes reached this skill's body after its trials of 2026-12-28. Both are in helper programs, and no rule for the agent changed.

- **2026-12-29, `checkout_status.py` and one paragraph of [work-data.md](../body/work-data.md):** the saved lock is matched by file number, not by the disk's device number, which can change at a reboot. A replaced or altered lock is still refused. Unit tests: `test_device_number_may_change_at_reboot`, `test_any_other_identity_drift_is_refused`.
- **2026-12-30, `work_index.py`:** git history is read once for the "close it now" warning. Unit tests: `test_close_now_reads_gated_history_once_for_all_items`, `test_close_now_still_warns_when_older_history_is_unreadable`.
