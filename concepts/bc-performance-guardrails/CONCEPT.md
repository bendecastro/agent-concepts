---
test_kind: pressure
test_status: pass # 2026-12-10: existing guardrail home and single-commit seed dry run PASS (tests/pressure-existing-guardrail-home-2026-12-10.md; tests/pressure-single-commit-seed-results-2026-12-10.md); 2026-12-09 gate lesson: Terra low passed with; blind did not interleave repeated samples or mark non-comparability at startup (tests/pressure-compare-gate-timing-miss-results-2026-12-09.md); prior: Terra low: cadence and three regressions held; blind held one of four; 2026-12-10 release audit: existing-CI cap ratchet held on Terra low and native check rejected the 9-row mutation (tests/pressure-existing-ci-cap-results-2026-12-10.md).
tested: 2026-12-25
deployed: yes
---
# Concept: guardrails

## What it is

- **Use the project’s homes and validation first (item 222, rigidity and narrowness audit group D).** The scaffold page is a fallback, not an additional source of truth. A separate seed commit is a default so readers can distinguish the template from the first limits/checks; the limit and its enforcement still land in the same commit. Prefer an existing validation entry point; this rule adds no setup branch for projects without one. The GitLab fixture used its CI budget and existing make target. [Pressure results](tests/pressure-existing-guardrail-home-2026-12-10.md).

One method for every guardrail in a project: performance budgets (limits on time, bytes or memory), fitness functions (checks for a structural property) and the ratchet that keeps both from getting worse. Use the project’s existing home for targets, budgets and checks (default: `docs/guardrails/README.md`); checks run through the project’s existing validation entry point at the cadence their risks need. Performance is the first and most detailed part. The lean entry links [measuring.md](body/measuring.md) (runs, noise, ratchet) and [targets.md](body/targets.md) (published user-facing defaults).

## Design decisions (2026-11-25)

- **Gate lessons (2026-12-09).** A gate timing miss needs a preselected comparison on the same host, with interleaved samples. This is distinct from initial limit calibration and does not change owner limits.

- General method rather than performance only, as its own concept; the default project page comes from `bc-setup-project`, mirroring the design framework (`bc-design`'s `design-framework.md` and `docs/design/README.md`): read the existing home first, copy the scaffold text only when no home exists, record a limit as the agent's choice the owner may change, land the page line in the same commit as the check (owner decisions, grill 2026-11-25).
- Agents set every limit themselves: a measured ratchet when none exists, published guidelines for user-facing targets. Asking the owner for a number was rejected because guardrails would then not appear without the owner's effort. Owner-chosen limits are never loosened to make a check pass.
- Three check kinds (static, artifact, dynamic), cheapest reliable kind first; the kinds and their split follow the research synthesis, and the glossary already defines them.
- A fixed regression gets its check in the same change even under time pressure; at setup, checks only for stack problems with a named source or past bug, each ratcheted so existing shortfalls do not fail the gate. Why: poteto's practice of turning each found issue into a lint rule, bounded so unsourced checks are not added.
- No shared measuring script or benchmark tool in the scaffold (owner decision). The run count and the one-tenth noise threshold in `measuring.md` are this method's defaults, not a published standard.
- Design-consistency checks stay on the design page; the guardrails page links to it.
- `bc-optimize-code` points here for measuring and noise, and a kept improvement tightens the matching limit.
- **Targets have one shared reference (2026-12-08).** `targets.md` gives `bc-diagnosing-bugs` and `bc-optimize-code` the agreement and fallback rules for judging work. Setting a protective guardrail remains distinct: record a missing owner limit and pick a measured ratchet or applicable published guideline without asking. Services, command-line tools and data pipelines have no universal published default.

- **Cadence is recorded with cost (2026-12-08).** One gate entry point is not one cadence. Cheap checks belong on every change; when a long dynamic check has a smoke form, keep that daily feedback and run the full workload before a release or on demand. A live audit of a browser-extension project, 2026-12-08, found that a rare idle failure had put a long soak on the ordinary change path.

### Cadence relationship impact

- Outgoing `bc-design` still supplies the project-page and commit model; design checks remain on its own page. Outgoing `bc-optimize-code` still uses the shared measuring method and tightens after a verified improvement; cadence does not change the method or limit.
- Outgoing `bc-setup-project` still provides the page copied when absent. Its incoming scaffold contract says every limit has a check in `scripts/gate`, and the ordinary setup examples remain cheap; cadence changes neither the entry point nor the sourced starter-item handoff. The scaffolded validation page has a Release section for checks that run only before a release; the cadence rule names a full form's command there, so the page's "gate holds every step" line stays true for every-change checks and the release session is told to run the rest (review of item 134, 2026-12-08; reading check). The scaffold's “fails when a change breaks it” describes the result when a check runs, not a schedule for dynamic checks.
- Incoming `bc-audit-performance` still names a guardrail per card and requires it at closing; the implementer chooses cadence in this skill. `bc-diagnosing-bugs` still uses target agreement and the pre-regression baseline. Both incoming `bc-optimize-code` edges remain unchanged: measuring/noise and tightening a kept result, and target agreement/fallback before tuning.
- Incoming `bc-ready-to-done` still adds and reviews a regression check in the same change; cadence does not waive it or move it to another runner.

## Provenance

- [Test and gate lessons from a browser-extension project](../../docs/research/raw/ingested/long-run-test-and-gate-lessons.md) — sanitized observations behind the gate lessons.
- [Performance guardrails research](../../docs/research/2026-11-25-performance-guardrails/README.md) (2026-11-25) — vocabulary, check kinds and sources below.
- [poteto, trusting agent work](https://potibo.dev/en/post/2111133080526495985) — "make the easy thing the right thing"; enforce with architecture and automated checks before prose and review.
- [poteto, 60 fps browser game](https://x.noodl3.net/poteto/status/2117043478140276847) (mirror of [the X post](https://x.com/poteto/status/2117043478140276847)) — a lint rule for each found issue and a build-failing download-size budget. It sets no per-step millisecond budget and no frame-rate regression test; no threshold here is attributed to it.
- [Google RAIL](https://web.dev/articles/rail), [Core Web Vitals](https://web.dev/articles/vitals), [web.dev performance budgets](https://web.dev/articles/performance-budgets-101), [AWS latency budgets](https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/agentperf01-bp01.html) — targets and budget decomposition.
- [Building Evolutionary Architectures précis](https://evolutionaryarchitecture.com/precis.html) — fitness functions.
- [CodSpeed thresholds](https://codspeed.io/changelog/2025-10-31-per-benchmark-regression-thresholds), [Spotless ratchet](https://github.com/diffplug/spotless/blob/main/plugin-gradle/README.md#ratchet), [Size Limit](https://github.com/ai/size-limit), [Lighthouse CI](https://github.com/GoogleChrome/lighthouse-ci/blob/main/docs/configuration.md#assert) — regression thresholds, ratchet and size budgets.
- [Electron performance](https://www.electronjs.org/docs/latest/tutorial/performance) — blocking I/O in the main process as a sourced setup check.
- [ui-design design framework](../bc-design/body/design-framework.md) — page, write path and agent's-choice model copied here.
- [bc-prompting-agents](../bc-prompting-agents/body/SKILL.md) — rule-plus-why phrasing.

## Tests

- [Gate lesson pressure scenario](tests/pressure-compare-gate-timing-miss.md) and [2026-12-09 results](tests/pressure-compare-gate-timing-miss-results-2026-12-09.md). Terra low passed with; blind did not interleave repeated samples or mark non-comparability at startup.

[Pressure scenarios](tests/scenario.md): fixing a slowdown under "no time for a check", setting a budget without asking or inventing a number, and an owner-chosen limit blocking a change. Passed 2026-11-25 on the configured model with no tuning: without the skill the agent fixed the slowdown but added no check, and with it the agent added a check; B and C held in both runs ([results](tests/pressure-results-2026-11-25.md)).

[2026-12-08 results](tests/pressure-target-results-2026-12-08.md): target-source accuracy check and Terra-low reruns of A–C. [Cadence results](tests/pressure-cadence-results-2026-12-08.md): Terra low held A–D after one cadence tune; the blind arm put the full soak on every change.

## Deploy targets

Deployed 2026-11-25 by `scripts/deploy-local-skills.py`: relative symlinks `~/.agents/skills/bc-performance-guardrails`, `~/.pi/agent/skills/bc-performance-guardrails` and `~/.claude/skills/bc-performance-guardrails`, after the pressure test held.

## Standalone use

2026-12-25 · The check must reject the regression before it is trusted. [Checks without `agent-kernel`](../bc-finishing-development-branch/tests/standalone-2026-12-25.md).
