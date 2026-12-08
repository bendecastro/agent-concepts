# Re-place existing item in work/order.md on graduation to ready

Why: when the top item of `needs plan` in `work/order.md` gets `Ready for agent: yes`, it already sits on the `ready` side of the ready/needs-plan tier boundary, so `work_index.py --check` sees no out-of-tier error and never re-places it into its `Kind order:` band inside `ready` (so e.g. `113-stranger-soak-fail-fast-on-quota`, a `bug`, stayed below `105`/`106` `feature` items).
Done when: `concepts/bc-plan-to-pipeline/body/SKILL.md` and `bc-setup-project` (`scaffold.py`, `MIGRATIONS.md`, `.bc-agent/AGENTS.md`) instruct agents to remove an item's old `needs plan` line from `work/order.md` before running `work_index.py --check` when adding `Ready for agent: yes`, verified by a scaffold unit test, a recorded reading check, and `scripts/lint.py`.
Stage: next
Blocked by: nothing
Kind: bug
Source: session review 2026-12-07
Planned: bc-plan-to-pipeline 2026-12-07
Dependencies: none new
Ready for agent: yes
Review: blocking finding fixed (independent reviewer on the integrated wave diff, 1 blocking: `pi_sandbox.py --fresh-home` kept the host home prefix in the prompt check, fixed with SIGTERM cleanup and stranger review-evidence saving); deferred note filed in `work/0-ideas.md`.
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (841 passed, 5 skipped) on tree ff57dac5, 2026-12-08.
Rounds: 1 blocking review
Built by: pi · anthropic/claude-opus-5-5:low
Reviewed by: pi · anthropic/claude-opus-5-5:medium

## Requirements

- **Owner decision (`1`, 2026-12-07 — rule-only fix, no `work_index.py` code change):**
  - Read `concepts/bc-plan-to-pipeline/RELATIONSHIPS.md` and `concepts/bc-setup-project/RELATIONSHIPS.md` first and check all incoming/outgoing edges.
  - Update `concepts/bc-plan-to-pipeline/body/SKILL.md` (the `work/order.md` placement sentence under `## Where project files go`) and `concepts/bc-setup-project/body/scaffold.py` (Work items `work/order.md` rule) plus `.bc-agent/AGENTS.md` in this repo:
    - When adding `Ready for agent: yes` to an existing planned item that is already listed in `work/order.md`, remove its old `needs plan` line from `work/order.md` first, then run `python3 .bc-agent/scripts/work_index.py --check` and insert the item where `--check` says (moving no other line).
  - Append a migration note (`Arrived in: unreleased`) in `concepts/bc-setup-project/body/MIGRATIONS.md` describing the check and adoption step for existing projects.

Test seam: a one-sentence mechanical rule, so a reading check replaces the pressure test (`AGENTS.md § Test`, owner decision 2026-12-07); plus a Level 1 scaffold unit test asserting generated `.bc-agent/AGENTS.md` contains the rule.

## Steps

- [x] Read `RELATIONSHIPS.md` for `bc-plan-to-pipeline` and `bc-setup-project`, update `concepts/bc-plan-to-pipeline/body/SKILL.md`, `concepts/bc-setup-project/body/scaffold.py`, `concepts/bc-setup-project/body/MIGRATIONS.md`, and `.bc-agent/AGENTS.md` with the remove-old-line-before-`--check` rule on graduation to `Ready for agent: yes`, and add a Level 1 scaffold unit test verifying generated `.bc-agent/AGENTS.md` includes the rule.
  Done when: skill, scaffold, migration, and repo rules agree cleanly, the scaffold test passes (after failing on pre-change scaffold), and `python3 scripts/lint.py` exits 0.
  Out of scope: modifying `.bc-agent/scripts/work_index.py` or `concepts/bc-setup-project/body/work_index.py` logic.
- [x] Reading-check the changed wording against the rule, update `CONCEPT.md` frontmatter (`test_kind`) and `docs/status.md` (`lint.py --write-status`), deploy symlinks via `scripts/deploy-local-skills.py`, and pass `scripts/lint.py`.
  Blocked by: Read `RELATIONSHIPS.md` for `bc-plan-to-pipeline` and `bc-setup-project`, update `concepts/bc-plan-to-pipeline/body/SKILL.md`, `concepts/bc-setup-project/body/scaffold.py`, `concepts/bc-setup-project/body/MIGRATIONS.md`, and `.bc-agent/AGENTS.md` with the remove-old-line-before-`--check` rule on graduation to `Ready for agent: yes`, and add a Level 1 scaffold unit test verifying generated `.bc-agent/AGENTS.md` includes the rule.
  Done when: the reading check is recorded under `concepts/bc-plan-to-pipeline/tests/`, `docs/status.md` is current, and `python3 scripts/lint.py` exits 0.

## Outcome

On graduation to `Ready for agent: yes`, `bc-plan-to-pipeline`, the scaffold, `MIGRATIONS.md` and `.bc-agent/AGENTS.md` now remove the item's old `work/order.md` line before `--check`; a scaffold unit test covers it. Reading check: `concepts/bc-plan-to-pipeline/tests/reading-check-ready-replaces-order-line-2026-12-07.md`.
