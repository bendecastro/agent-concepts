# Driver attribution in new and existing projects — 2026-12-24

| Check | Result |
| --- | --- |
| `test_agent_header_lines_are_documented_and_templated` against the previous scaffold | Failed: generated rules lacked `Plan driver:`. |
| `scripts/tests/test_setup_work_item_rules.py` and `concepts/bc-setup-project/tests/test_visible_layout.py` | 199 tests passed, 4 skipped. Both templates pair each driver with its agent and preserve Weight and State model. |
| Fresh code scaffold compared with this repository | Identical attribution rules: launch-time runs, direct work, unknown parts, first plan, promotion correction, replacement at landing and no change for a check-only step. |
| Migration | `grep -n "plan_driver"` missed the pre-reader script and found the new one. The new script run outside this project with `--check` and its absolute work directory exited 0 with a missing-credit warning. |

Limits: generated text and migration checks only. These checks do not show whether launchers, planners or landing sessions follow the instructions.
