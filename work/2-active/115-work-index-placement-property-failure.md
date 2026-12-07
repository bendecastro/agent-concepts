# Fix work_index placement failure found by the property test

Why: `test_property_applying_check_placement_yields_passing_order` in `concepts/bc-setup-project/tests/test_work_index_tiers_and_kind_order.py` fails on master (and on base `10a190e`, so it predates the 2026-12-07 batch): Hypothesis found a pipeline where applying `work_index.py --check`'s own add/move instructions to `work/order.md` does not give an order that passes `--check` (falsifying example: active `001`/`004`, an item blocked by `001-item` and `002-item`, planned `005`; listed `['005-item', '002-item']`). The full gate cannot pass while it fails.
Done when: the falsifying example is a fixed `@example` in the test, the root cause (placement instructions in `work_index.py` or a wrong test oracle) is fixed in `concepts/bc-setup-project/body/work_index.py` and its copy `.bc-agent/scripts/work_index.py`, and the test file passes.
Stage: now
Blocked by: nothing
Kind: bug
Source: integrating session 2026-12-07 (batch-small fast suites)
Planned: bc-plan-to-pipeline 2026-12-07
Dependencies: none new
Ready for agent: yes

## Requirements

- Reproduce with the falsifying example, find which instruction is wrong, and fix the cause rather than the example.
- If the test oracle is wrong (it applies instructions in a way `--check` does not promise), fix the test and say why; otherwise fix `owner_order_errors()` placement.
- Keep `concepts/bc-setup-project/body/work_index.py` and `.bc-agent/scripts/work_index.py` identical.

Test seam: the existing property test plus the falsifying input pinned as an `@example`.

## Steps

- [ ] Pin the falsifying example, diagnose, fix `work_index.py` (both copies) or the oracle, and pass the test file plus `python3 scripts/lint.py` and `python3 .bc-agent/scripts/work_index.py --check`.
  Done when: the pinned example fails before the fix and passes after, and the whole test file passes.
  Out of scope: changing the tier or Kind order rules themselves.

## Outcome

Pending.
