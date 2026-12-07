# Re-place existing item in work/order.md on graduation to ready

Why: when the top item of `needs plan` in `work/order.md` gets `Ready for agent: yes`, it already sits on the `ready` side of the ready/needs-plan tier boundary, so `work_index.py --check` sees no out-of-tier error and never re-places it into its `Kind order:` band inside `ready` (so e.g. `113-stranger-soak-fail-fast-on-quota`, a `bug`, stayed below `105`/`106` `feature` items).
Done when: `concepts/bc-plan-to-pipeline/body/SKILL.md` and `bc-setup-project`'s work-item order rule (`scaffold.py`, `MIGRATIONS.md`, `.bc-agent/AGENTS.md`, or an explicit `--re-place <item>` helper in `work_index.py`) ensure graduating a `needs plan` item to `Ready for agent: yes` re-places it into its `Kind order:` band inside `ready`, verified by unit tests and `scripts/lint.py`.
Stage: next
Blocked by: nothing
Kind: bug
Source: session review 2026-12-07

## Steps

- [ ] Decide between dropping an item's old `needs plan` line before `work_index.py --check` vs adding `--re-place <item>` in `work_index.py`, and update `concepts/bc-plan-to-pipeline/body/SKILL.md` plus `bc-setup-project` (`scaffold.py`, `MIGRATIONS.md`, `.bc-agent/AGENTS.md`).
- [ ] Add regression tests covering the top-of-`needs plan`-to-`ready` boundary promotion in `scripts/tests/test_work_index_merge_driver.py` (or `work_index.py` tests) and pass `scripts/lint.py`.

## Outcome

Pending.
