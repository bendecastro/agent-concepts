# Ready and needs-plan tiers with Kind order ladder

Why: Today `work_index.py` treats all `1-planned/` items as one tier and lifts only a flat `Top kinds:` set (`security, bug, build, architecture`), so newly created or newly planned `Ready for agent: yes` items with other kinds (such as `tests`, `performance`, or `feature`) land at the bottom below unplanned items, and `bug` does not rank above `build` or `architecture` (owner grill, 2026-12-06).
Done when: `work_index.py` orders open items in four hard tiers (active, blockers of active, ready for agents, needs plan), replaces `Top kinds:` with a configurable `Kind order:` ladder (default `security, bug, build, tests, architecture, performance, *, docs, chore, polish`; legacy `Top kinds:` still honoured), stacks within each pile by `Kind:` then `Stage:` (with `Replanning:` placed at the top of `needs plan`), enforces the tier boundary in `work/order.md` with exact placement instructions, scaffold/docs/migrations/skills reflect the contract, `Agents` adopts it, and unit plus Hypothesis property tests pass.
Stage: next
Kind: build
Blocked by: nothing
Source: bc-plan-to-pipeline (owner grill on planned-item piles and stacking order, 2026-12-06)
Planned: bc-plan-to-pipeline 2026-12-06
Ready for agent: yes
Dependencies: none new

## Requirements

### Problem Statement

In projects that use `Ready for agent: yes`, `1-planned/` holds two distinct piles: items ready for agents to build and backlog items that still need planning. Because `work_index.py` treats all planned items as one tier and only recognizes a flat `Top kinds:` list (`security, bug, build, architecture`), a new or newly planned ready item of another kind (such as `tests`, `performance`, or `feature`) gets placed at the very bottom below unplanned work, and higher-urgency fixes (`security`, `bug`) do not stack ahead of `build` or `architecture`.

### Solution

Make the split between `ready for agents` and `needs plan` a hard tier inside `1-planned/` and `work/order.md` (no folder split), and replace the flat `Top kinds:` rule with a soft, configurable `Kind order:` ladder plus `Stage:` tie-break inside each pile.

### User Stories

1. As the owner, I want `Ready for agent: yes` items in `1-planned/` to always sit in a hard tier above `needs plan` items (below `active` and open blockers of `active`), so runnable work is never mixed beneath unplanned items.
2. As the owner, I want `Blocked by:` to always override the tier boundary without pulling unplanned work above runnable ready work: a `Ready for agent: yes` item transitively blocked by an open `needs plan` item belongs in the `needs plan` tier (below its blocker), while a `Ready for agent: yes` item blocked only by `active` or other `ready` items stays in the `ready` tier (below its blocker).
3. As the owner, I want projects that do not use `Ready for agent: yes` on any open item to keep a single planned tier with no disruption.
4. As the owner, I want a default `Kind:` stacking ladder inside each pile — `security` → `bug` → `build` → `tests` → `architecture` → `performance` → *everything else* (`feature`, `release`, `design`, `concept`, missing kind, …) → `docs` → `chore` → `polish` — configurable per project via a `Kind order:` line in `.bc-agent/AGENTS.md` (with `*` for unlisted/missing kinds and `none` to disable kind stacking), so new items land in the right band automatically.
5. As the owner, I want legacy `Top kinds:` lines in existing `.bc-agent/AGENTS.md` files to keep working as a fallback until migrated, so upgrading `work_index.py` does not break unmigrated projects.
6. As the owner, I want `Kind:` stacking inside each pile to be a soft placement rule (plus default order when `work/order.md` is absent), so I can still drag any item freely anywhere inside its pile on the dashboard.
7. As the owner, I want `Stage:` to break ties inside the same `Kind:` band in both piles (earlier stage first; missing stage last; ignored in projects without stages), so a new `stage 3` feature in `needs plan` lands above `stage 4` and `unscheduled` items.
8. As the owner, I want a `Replanning:` item in `1-planned/` to sit in `needs plan` and be placed at the top of `needs plan` (above `security`/`bug`, still draggable lower), while an active `Replanning:` item stays in the `active` tier.
9. As the owner, I want an existing `needs plan` item that gains `Ready for agent: yes` to be placed into `ready` by the same `Kind:` + `Stage:` ladder as a brand-new ready item, and an item that loses `Ready for agent: yes` to move into `needs plan` (top of `needs plan` for `Replanning:`, else its `Kind:` + `Stage:` spot).
10. As an agent running `work_index.py --check`, I want exact placement instructions in `work/order.md` for every missing item and every item sitting on the wrong side of the ready/needs-plan tier boundary, without moving any other owner-ordered line.

### Implementation Decisions

- **Four hard tiers in `order_items`** (top to bottom):
  - Tier 0: `active` (`2-active/`).
  - Tier 1: open transitive blockers of `active` items (`feeds_active`).
  - Tier 2: `ready` — `1-planned/` items carrying `Ready for agent: yes` whose open transitive blockers are all in Tiers 0–2 (none is a `needs plan` item).
  - Tier 3: `needs plan` — all other `1-planned/` items, including items without `Ready for agent: yes`, `Waiting on owner:`, `Replanning:`, and any `Ready for agent: yes` item transitively blocked by an open `needs plan` item.
  - When no open item qualifies for Tier 2, all planned items share one tier (identical to the previous three-tier behaviour).
- **Soft placement key within a tier**:
  - `(not is_replanning_in_needs_plan, kind_rank, stage_rank)` where `kind_rank` comes from `Kind order:` (all equal when `Kind order: none`), and `stage_rank` comes from `Stages:` (unlisted/missing stage after all listed stages).
  - Default `Kind order:` line: `Kind order: security, bug, build, tests, architecture, performance, *, docs, chore, polish`.
  - Parsing `Kind order:`: comma-separated lowercase tokens; `*` marks where unlisted/missing kinds sit (if `*` is omitted, unlisted/missing kinds sort after every listed kind); `none` disables kind stacking.
  - Legacy fallback: if `.bc-agent/AGENTS.md` has no `Kind order:` line but has `Top kinds:`, all listed top kinds share rank 0 and all other kinds share rank 1 (`Top kinds: none` disables kind stacking).
  - Fallback sort when `work/order.md` is absent or an item is unlisted uses the same soft placement key before reach and slug, while keeping listed items ahead of unlisted items within each tier.
- **Placement and `--check` rules for `work/order.md`**:
  - An open item is missing if not listed in `work/order.md`.
  - A listed open item is out of tier if `work/order.md` lists a lower-priority tier item above an available higher-priority tier item (specifically, a Tier 3 `needs plan` item above a Tier 2 `ready` item).
  - For each item being inserted into its target tier (missing items, oldest/lowest-numbered first; or out-of-tier items moved into their target tier): scan its target tier in the current list from top to bottom past items whose placement key is `<=` the item's key, stopping before the first item with a strictly greater key; clamp below every open blocker and above the first item that waits on it. Report the exact insertion target (`at the top` / `directly below <slug>` / `directly above <slug>`).
- **Compatibility matrix (mixed versions and transitions)**:

| Repo / file state | `work_index.py` behaviour |
| --- | --- |
| No `Ready for agent: yes` on open items | All non-`feeds_active` planned items share one tier; kind+stage placement still applies within that pile. |
| `Kind order:` present | Uses parsed `Kind order:` ladder (`*` or trailing default for unlisted kinds; `none` disables). |
| Only legacy `Top kinds:` present | Falls back to 2-band ladder (`Top kinds:` at rank 0, others at rank 1; `none` disables). |
| Neither `Kind order:` nor `Top kinds:` present | Uses default `Kind order:` ladder. |
| Legacy `work/order.md` has a `needs plan` item above `ready` items | `order_items` renders `ready` above `needs plan`; `--check` fails and tells the agent where in `needs plan` (or `ready`) to move the crossing item. |
| `Ready for agent: yes` item blocked by open `needs plan` item | Classified in Tier 3 (`needs plan`), stays below its blocker, never pulls the unplanned blocker above runnable ready work. |

- **Contract consumers (`RELATIONSHIPS.md`)**: check every incoming concept of `bc-setup-project` that references `Top kinds:` or the three-tier order (including `bc-plan-to-pipeline`, `bc-file-findings`, `bc-find-bugs`, `bc-council-audit-security`, `bc-improve-codebase-architecture`, `bc-work-sync`, plus `bc-setup-project`'s own `scaffold.py`, `SKILL.md`, `MIGRATIONS.md`, `CONCEPT.md`, and `work-data.md` if `--json` exposes `kind_order`), updating each affected reference or confirming unaffected.

### Testing Decisions

- **Level 1 (example-based unit tests)** in `concepts/bc-setup-project/tests/`: extend `test_work_index.py` (and scaffold/migration tests) to cover four-tier ordering, `Kind order:` parsing (`*`, omitted `*`, `none`), legacy `Top kinds:` fallback, `Stage:` secondary tie-break, `Replanning:` placement at the top of `needs plan`, ready-blocked-by-ready vs ready-blocked-by-needs-plan, promotion/demotion `--check` guidance, and projects without `Ready for agent:`.
- **Level 2 (Hypothesis property-based tests)** per `.bc-agent/conventions/validation.md`: generate random open-item DAGs (with mixed folders, `Ready for agent:`, `Replanning:`, `Kind:`, `Stage:`, and partial/full `order.md` rankings) and assert: (a) topological blocker order always holds, (b) tier monotonicity holds whenever a higher-tier item is unblocked, (c) `order_items` output is a fixed point when fed back as `order.md`, and (d) applying every `--check` insertion/move recommendation yields an `order.md` that passes `--check`.

### Out of Scope

- Changing external dashboards (tracked separately in the dashboard repository).
- Refreshing external project copies (tracked separately in those repositories).
- Splitting `work/1-planned/` into separate folders on disk or locking `Kind:` bands as hard tiers.

## Steps

- [x] **Add ready/needs-plan tiers and `Kind order:` ladder to `work_index.py` with unit and Hypothesis property tests.** Blocked by: nothing. Covers stories 1–10. Lifecycle fit: single self-contained Python module and its test suite; straightforward to verify and rework cleanly in one pass. Done when: `concepts/bc-setup-project/body/work_index.py` implements the four-tier order, `Kind order:` ladder with legacy `Top kinds:` fallback, `Kind:` then `Stage:` placement, `Replanning:` top-of-needs-plan placement, and `--check` missing/out-of-tier placement diagnostics; unit tests cover every story and compatibility case; Hypothesis property tests verify blocker order, tier separation, fixed-point stability, and `--check` placement; `pytest` on the `bc-setup-project` work-index tests passes. Out of scope: scaffold templates, skill prose, migrations, and updating `Agents`'s own `.bc-agent/` files.
- [x] **Update `bc-setup-project` scaffold, docs, migration guide, and affected skill contracts.** Blocked by: Add ready/needs-plan tiers and `Kind order:` ladder to `work_index.py` with unit and Hypothesis property tests. Covers stories 4–5, 8–10. Lifecycle fit: bounded prose/template updates across `bc-setup-project` and incoming contract edges checked by `scripts/lint.py` and scaffold tests. Done when: `scaffold.py`, `SKILL.md`, `MIGRATIONS.md`, `CONCEPT.md` (recording the 2026-12-06 owner decision), `bc-plan-to-pipeline/body/SKILL.md`, and any other incoming `RELATIONSHIPS.md` concept referencing `Top kinds:` or three-tier order are updated (or verified unaffected); scaffold and migration tests plus `python3 scripts/lint.py` pass. Out of scope: pressure-testing unrelated gates, editing external dashboards, or migrating external repos.
- [x] **Adopt the updated `work_index.py` and `Kind order:` in this repository.** Blocked by: Update `bc-setup-project` scaffold, docs, migration guide, and affected skill contracts. Covers stories 1–10 on `Agents` itself. Lifecycle fit: mechanical sync plus one `order.md` placement fix (`091-list-worktrees-before-done`) and full gate. Done when: `.bc-agent/scripts/work_index.py` matches `concepts/bc-setup-project/body/work_index.py`, `.bc-agent/AGENTS.md` uses `Kind order:`, `work/order.md` passes `python3 .bc-agent/scripts/work_index.py --check` with `work/README.md` regenerated, `.bc-agent/log.md` records the change, and `scripts/gate` passes. Out of scope: updating external repositories or dashboards.

## Outcome

Implemented four-tier ordering (`active` -> blockers of `active` -> `ready` planned items with `Ready for agent: yes` and no open needs-plan transitive blocker -> `needs plan` planned items) and the configurable `Kind order:` ladder (`security, bug, build, tests, architecture, performance, *, docs, chore, polish`; legacy `Top kinds:` fallback; `none` disables) with `Stage:` tie-break and `Replanning:` top-of-needs-plan placement in `concepts/bc-setup-project/body/work_index.py`. Updated `scaffold.py`, `SKILL.md`, `MIGRATIONS.md`, `CONCEPT.md`, `bc-plan-to-pipeline/body/SKILL.md`, `bc-work-sync/body/SKILL.md`, and synced `.bc-agent/scripts/work_index.py`, `.bc-agent/AGENTS.md`, `work/order.md` (`091-list-worktrees-before-done` moved into `needs plan`), and `work/README.md`. Verified with `work_index.py --check`, `scripts/portability-check.py` (PORTABLE), and 378 passed tests in `concepts/bc-setup-project/tests/` (including Hypothesis properties and a mutation check on Property 1).

