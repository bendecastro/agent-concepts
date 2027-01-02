# Work-index check names `--place`: results, 2026-12-25

The `order.md does not list …` and `… in the wrong tier …` messages now end with the command that fixes them. `test_check_fails_while_order_file_omits_an_open_item` failed on the old message (no command named), then passed. `test_work_index.py`, `test_work_index_tiers_and_kind_order.py`, `test_work_index_json.py`, `test_release_check.py` and `test_stranger_end_to_end.py` passed in one run: 244 passed, 6 skipped.

Limits: checks the message text only; no agent run was made to see whether readers now use the command.
