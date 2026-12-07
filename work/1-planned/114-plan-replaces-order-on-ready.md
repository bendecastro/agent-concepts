# Re-place existing item in work/order.md on graduation to ready

Why: when the top item of `needs plan` in `work/order.md` gets `Ready for agent: yes`, it already sits on the `ready` side of the ready/needs-plan tier boundary, so `work_index.py --check` sees no out-of-tier error and never re-places it into its `Kind order:` band inside `ready` (so e.g. `113-stranger-soak-fail-fast-on-quota`, a `bug`, stayed below `105`/`106` `feature` items).
Done when: `concepts/bc-plan-to-pipeline/body/SKILL.md` and `bc-setup-project` (`scaffold.py`, `MIGRATIONS.md`, `.bc-agent/AGENTS.md`) instruct agents to remove an item's old `needs plan` line from `work/order.md` before running `work_index.py --check` when adding `Ready for agent: yes`, verified by scaffold unit tests, a pre-change vs changed pressure test, and `scripts/lint.py`.
Stage: next
Blocked by: nothing
Kind: bug
Source: session review 2026-12-07
Planned: bc-plan-to-pipeline 2026-12-07
Dependencies: none new
Ready for agent: yes

## Requirements

- **Owner decision (`1`, 2026-12-07 — rule-only fix, no `work_index.py` code change):**
  - Read `concepts/bc-plan-to-pipeline/RELATIONSHIPS.md` and `concepts/bc-setup-project/RELATIONSHIPS.md` first and check all incoming/outgoing edges.
  - Update `concepts/bc-plan-to-pipeline/body/SKILL.md` (the `work/order.md` placement sentence under `## Where project files go`) and `concepts/bc-setup-project/body/scaffold.py` (Work items `work/order.md` rule) plus `.bc-agent/AGENTS.md` in this repo:
    - When adding `Ready for agent: yes` to an existing planned item that is already listed in `work/order.md`, remove its old `needs plan` line from `work/order.md` first, then run `python3 .bc-agent/scripts/work_index.py --check` and insert the item where `--check` says (moving no other line).
  - Append a migration note (`Arrived in: unreleased`) in `concepts/bc-setup-project/body/MIGRATIONS.md` describing the check and adoption step for existing projects.

Test seam: pressure test per `AGENTS.md § Test` (`concepts/bc-plan-to-pipeline/tests/`, configured weak test model or `pressure-test.json` fallback via `scripts/pi_sandbox.py`, pre-change master vs changed body, 3 runs each) on a fixture where a `Kind: bug` item sits at the top of `needs plan` directly below a `Kind: feature` item in `ready`, verifying the changed body places the newly-ready bug above the feature in `work/order.md`; plus Level 1 scaffold unit test asserting generated `.bc-agent/AGENTS.md` contains the rule.

## Steps

- [ ] Read `RELATIONSHIPS.md` for `bc-plan-to-pipeline` and `bc-setup-project`, update `concepts/bc-plan-to-pipeline/body/SKILL.md`, `concepts/bc-setup-project/body/scaffold.py`, `concepts/bc-setup-project/body/MIGRATIONS.md`, and `.bc-agent/AGENTS.md` with the remove-old-line-before-`--check` rule on graduation to `Ready for agent: yes`, and add a Level 1 scaffold unit test verifying generated `.bc-agent/AGENTS.md` includes the rule.
  Done when: skill, scaffold, migration, and repo rules agree cleanly, the scaffold test passes (after failing on pre-change scaffold), and `python3 scripts/lint.py` exits 0.
  Out of scope: modifying `.bc-agent/scripts/work_index.py` or `concepts/bc-setup-project/body/work_index.py` logic.
- [ ] Run the pre-change vs changed pressure test via `scripts/pi_sandbox.py` on the top-of-`needs plan`-to-`ready` fixture, file dated results under `concepts/bc-plan-to-pipeline/tests/`, update `CONCEPT.md` frontmatter and `docs/status.md`, deploy symlinks via `scripts/deploy-local-skills.py`, and pass `scripts/lint.py`.
  Blocked by: Read `RELATIONSHIPS.md` for `bc-plan-to-pipeline` and `bc-setup-project`, update `concepts/bc-plan-to-pipeline/body/SKILL.md`, `concepts/bc-setup-project/body/scaffold.py`, `concepts/bc-setup-project/body/MIGRATIONS.md`, and `.bc-agent/AGENTS.md` with the remove-old-line-before-`--check` rule on graduation to `Ready for agent: yes`, and add a Level 1 scaffold unit test verifying generated `.bc-agent/AGENTS.md` includes the rule.
  Done when: changed body places the graduated bug above the feature 3/3 vs pre-change failing, `docs/status.md` is current, and `python3 scripts/lint.py` exits 0.
  Out of scope: running a full 30-minute stranger soak test.

## Outcome

Pending.
