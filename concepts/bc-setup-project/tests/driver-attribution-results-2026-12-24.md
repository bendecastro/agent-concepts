# Driver attribution checker — 2026-12-24

`331-record-plan-and-build-drivers`, step 2. Run from the repository root:

```sh
python3 -m pytest -q concepts/bc-setup-project/tests/test_work_index*.py scripts/tests/test_setup_work_item_rules.py
```

| Check | Before | After |
| --- | --- | --- |
| JSON header and first-value cases | Missing `plan_driver` | Both drivers are nullable header fields; body examples do not supply credit. |
| Generated grammar and pairing cases | Empty `Planned by:` passed; orphan drivers went undiagnosed. | Checker errors match JSON paths and messages; older archives stay exempt. |
| Missing-line subsets, dates and grouping | No attribution warnings | Ready and current done omissions warn only in `--check`; mixed omissions collapse at four. |
| Targeted command above | Not run as a group | 458 tests passed |
| Repository JSON comparison (`--no-history`) | 281 items, format 3, empty warnings | Same payload after moving driver keys out of `extra`, filling absent drivers with null and excluding `generated_at`. |

Limits: The comparison used the repository before ticking the step. These checks cover the reader, not launcher packets, writer behaviour or dashboard display.
