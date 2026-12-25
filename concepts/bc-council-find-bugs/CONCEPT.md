---
test_kind: pressure
test_status: partial # 2026-12-22 item 327: pi-subagents 0.91.0 calls, reading check pass, live probe passed after one correction, stranger run pass (tests/reading-check-pi-subagents-0-91-2026-12-22.md); 2026-12-18 post-test edits on Haiku low (Codex quota out): worker skill list 2/2 (blind 0/1); safe-runs packet line stated but not copied 2/2; shared §6 seat contributions/record partial 2/2, follow-up needed (tests/pressure-post-test-edits-results-2026-12-18.md); earlier: dry run 2/2 on Terra low: plan.md met all 11 criteria; earlier live attempt stopped early in 6 of 7 runs; plan-every-item handoff inherited from bc-find-bugs, which passed 3/3 on Terra low 2026-11-24 (bc-draft-to-ready/tests/pressure-plan-every-item-results-2026-11-24.md); this chain not run; 2026-12-25 missing companions: Terra low held on the final text (../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md)
tested: 2026-12-25
deployed: yes
---
# Concept: bc-council-find-bugs

Runs `bc-find-bugs` through the advisor council (`bc-council-chain` + `bc-council-mode`): one scout maps the area, every advisor hunts it with a focus dealt from `bc-find-bugs`' five-focus list, advisors attack each other's candidates, one worker reproduces the strongest as failing tests on the hunt branch, and the normal two-tier report and filing follow.

## Design decisions

- **The reproduction worker's `skill` list goes in `options` (2026-12-22, item `327-public-skills-match-pi-subagents-0-91`).** pi-subagents 0.91.0 refuses it at the top level of a single launch. The list itself is unchanged.
  Edges: `bc-durable-subagents` (contract: a launch list replaces the role's defaults) still holds in 0.91.0 and its `pi.md` shows the same placement. `bc-council-mode` and `bc-council-chain` change in the same diff and nothing here repeats their calls. `bc-find-bugs` and `bc-safe-runs` name no pi-subagents call. No incoming edges.

All from the owner-approved [council bug hunt plan](../../work/3-done/2026-11/019-council-find-bugs.md); numbers are that plan's decisions.

- **Reproduction worker gets `bc-safe-runs` (2026-11-28, item 054-safe-runs-module).** The reproduction worker loads `bc-safe-runs` from its launch skill list and runs `bc-find-bugs` §3, which keeps the one-line fallback. Its task also carries the module’s packet line, since children do not load skills on their own.

- **Thin chain (decisions 1, 6).** Loads `bc-council-chain`, `bc-find-bugs` and `bc-council-mode` and defines only what `bc-council-chain`'s "What a chain must define" list leaves open: pre-reading and map contents, focuses, candidate format, duplicate rule, verdict rule, report additions and filing. Scope, reproduction, report sections and filing stay in `bc-find-bugs`.
- **Agreement orders, never confirms (decision 3).** Pass 2 attacks; an unanswered code-evidenced dispute drops a candidate; agreement shares of N only order the reproduction queue and the suspected tier. Only a reproduction watched failing confirms.
- **Focuses dealt round-robin (decision 8)** in `bc-find-bugs` §2's order; each advisor still reports outside its focus.
- **One reproduction worker, advisors read-only (decision 4).** After pass 2 a single `worker` runs `bc-find-bugs` §3 on the top `--max-repro` (default 12, decision 11). It is launched with `bc-find-bugs` plus the worker role's default skills, because a launch skill list replaces the defaults and no role carries `bc-find-bugs` (owner, 2026-11-24, recorded in the plan).
- **At most 8 candidates per advisor (decision 11)**, raisable per run.
- **Filing is `bc-find-bugs` §5 with `Source: bc-council-find-bugs`** (decision 5), so filters can tell council hunts apart.
- **Duplicate rule: same location and same claimed wrong result.** Same location with a different claim is two candidates, mirroring `bc-council-chain`'s "disagreement, not duplicate".
- **Run through without stopping (pressure test 2026-11-24).** In the first run both consumers stopped after the map and reported "incomplete"; the body now says to run every step through the report, asking only the questions the loaded skills require.
- **Report written by the parent on the hunt branch.** The worker returns per-candidate outcomes; the parent adds agreement lines, disputes, focuses and the roster section. Choice made here: the plan does not say who writes the report, and only the parent holds the pass 2 matrix.
- **Filing now ends with planning (2026-11-24, owner decision).** Filing is `bc-find-bugs` §5 unchanged, which now runs `bc-draft-to-ready` on each filed planned item; nothing is added here.

## Provenance

- Work item `327-public-skills-match-pi-subagents-0-91` (2026-12-22): a stranger run on pi-subagents 0.91.0 had its first launch refused for its shape. New shapes are from the installed 0.91.0 package (`docs/tool-reference.md`, `CHANGELOG.md`, `src/extension/core-tools.js`).

- [Council bug hunt plan](../../work/3-done/2026-11/019-council-find-bugs.md), decisions 1–11 and step 3 of its build order.
- Composes [bc-council-chain](../bc-council-chain/CONCEPT.md), [bc-find-bugs](../bc-find-bugs/CONCEPT.md) and [bc-council-mode](../bc-council-mode/CONCEPT.md); shape copied from [bc-council-improve-architecture](../bc-council-improve-architecture/CONCEPT.md).
- Owner decision 2026-11-24: every item in work-planned gets the `bc-draft-to-ready` treatment before it starts (filing-time handoff, pickup rule, `Planned:` marker).

## Tests

- [Reading check: pi-subagents 0.91.0 calls](tests/reading-check-pi-subagents-0-91-2026-12-22.md) (2026-12-22, item 327): pass; [live probe](../bc-durable-subagents/tests/probe-pi-subagents-0-91-calls-results-2026-12-22.md) passed after one correction; stranger run pass.

[tests/scenario.md](tests/scenario.md) runs the chain on `bc-find-bugs`' practice project with three stand-in advisors on the pressure-test model, graded against `bc-find-bugs`' answer key. [Results 2026-11-24](tests/results-2026-11-24.md): the earlier live attempt did not pass (on Terra low most runs stopped before the report); the dry run (`plan.md` only, launches nothing) passed 2/2, so the instructions are complete and the live gap is the consumer carrying a long chain. The first live run with the real council is the live test (decision 10). Since 2026-11-24 `bc-find-bugs` §5 filing ends by running `bc-draft-to-ready` on each filed item, so the scenario's `all` filing check now also expects that; the 2026-11-24 results predate the change.

## Deploy targets

Not deployed. When deployed: the shared skill bus via `scripts/deploy-local-skills.py`.

## Standalone use

2026-12-25 · Without its companions the skill stops and names its pack. [Checks without companions](../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md).
