# bc-audit-performance starts from targets and measurement, for any kind of project

Why: the skill reads code for six fixed patterns taken from one local-data app, measures only optionally, and never asks which journeys matter or what "fast enough" means; so it finds what could get slow at scale in that kind of app, not what is slow in the project in front of it, while its description reads as a general performance audit.
Done when: the skill (and `bc-council-audit-performance`, which reuses its lenses) opens by agreeing journeys, workload and targets with the owner, measures the top journeys first whenever the project can run, derives its lenses from the project type, says in the report what it did not assess, tells a filed item to close when its baseline already meets the target, and holds under the pressure scenarios below against a blind baseline.
Stage: next
Blocked by: nothing
Kind: feature
Source: owner decision in chat, 2026-12-08
Planned: bc-plan-to-pipeline 2026-12-08
Dependencies: none new
Planned by: pi · anthropic/claude-fable-5-2
Built by: pi · openai-codex/gpt-6.2-sol · medium
Review: pass (independent reviewer on the integrated ready-wave diff, 0 blocking).
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (859 passed, 5 skipped) on tree b1028764, 2026-12-08.
Rounds: 0 blocking reviews
Reviewed by: pi · anthropic/claude-opus-5-5:medium
Ready for agent: yes

## Requirements

### Problem

Performance work has one first rule: slowness is usually not where reading the code suggests, so measure first and read second. The current body does the reverse. It also has no definition of "fast enough", so findings are ranked by how bad the code looks, and its six lenses (popups, first paint, `get(null)`, `offsetWidth`, list windowing, bundle size) belong to one browser-extension project. On a network service, a command-line tool or a web site it would miss network round trips, memory growth, fixed per-action delays, database queries, worst-case latency, perceived speed, the developer loop and running cost. The owner is not a software engineer and cannot tell from the description that the audit is this narrow.

### Solution

One skill, same five-part shape (explore, evidence, report, grill, file), with a new front and lenses that depend on the project.

1. **Agree what matters (new first step).** Before exploring, name with the owner: the journeys that matter (the three to five things users do most or complain about), the workload to judge them on (ordinary size and the largest realistic size), and a target for each journey. Ask in plain words a non-engineer can answer: what do you do most, what feels slow, how much data at most. The agent proposes the targets; the owner confirms or changes them. When the owner has no view, the agent uses the common human-perception limits (about 0.1 s feels instant, about 1 s keeps the flow, about 10 s loses attention; Nielsen's response-time limits, cited in `CONCEPT.md` provenance) and marks each target `assumed`. A missing answer never blocks the audit. An area argument narrows the journeys, it does not skip this step.
2. **Measure first when the project can run.** Find how the project runs and what it already has for timing (benchmarks, a test harness, a profiler, build timings). Time each agreed journey at ordinary and at largest size, and profile the slowest to see where the time, memory or calls go. Then read code to explain what was measured and to find risks the workload did not reach. Limits: load `bc-safe-runs` first; use generated data in a scratch folder, never the owner's real data; never send load to a live or third-party service; write at most a throwaway timing script. When measuring would need a real harness the project lacks, or the project cannot run here, say so in the report, label every finding Structural, and make "a way to measure <journey>" the first candidate.
3. **Lenses from the project type.** `SKILL.md` keeps the general categories every audit walks: computing (algorithmic scaling), waiting (disk, database, network, locks and queues), memory growth, startup, size and transfer, fixed per-action delays, worst-case rather than average latency, perceived speed, the developer loop (build and test time), running cost, and guardrail coverage and drift. A new load-when-needed file `lenses.md` holds concrete patterns per project type, one section each: local-data interactive app (the current six lenses, moved there unchanged in substance), web site or front end, network service with a database, command-line tool or batch job. The agent names the project's type or types in the report, loads only the matching sections, and for a type with no section derives its checks from the general categories.
4. **Rank against the targets.** A finding's rank comes from which agreed journey it hurts and by how much against its target: measured where possible, otherwise complexity and call counts at the largest size. A finding that touches no agreed journey is listed as a latent risk, below the ranked ones.
5. **Say what was not assessed.** The report ends with a coverage table: each general category marked measured, read only, not applicable (why) or not assessed (why, for example "needs production traffic" or "needs a real device"). Why: the owner must be able to see what the audit could not see.
6. **Close items the baseline clears.** In the filing contract, stage 1 (benchmark first) gains one rule written into every filed item: when the baseline already meets the journey's target at the largest size, stop, record the measurement, and move the item to work-dropped with that measurement as the reason.
7. **Description says what it does.** The frontmatter description and the README and `docs/guides/workflows.md` entries describe a measured audit against agreed targets for any project type, and say that production-only behaviour is outside it.

Kept unchanged: no production code edits during the audit; the ban on invented timings and speedups for Structural findings; the Measured and Structural tiers; structural refactor versus hot-path tuning; the HTML report and its card fields; grilling; `bc-file-findings`; the three-stage contract and the rule never to drop stage 1 or stage 3.

### Implementation decisions

- `SKILL.md` must not grow: at most its current size (8,615 bytes). The type-specific patterns move to `lenses.md`. Why: this skill is loaded whole on every run, and the owner is trimming skills.
- `bc-council-audit-performance` follows: its candidate `Lens:` field takes the general category names, its map contents come from the matching `lenses.md` sections plus "how the project runs and how it can be measured", and its brief carries the agreed journeys, workload and targets instead of a bare "10x to 100x". Its agreement rule and tiers do not change.
- Read `concepts/bc-audit-performance/RELATIONSHIPS.md` and `concepts/bc-council-audit-performance/RELATIONSHIPS.md` first and account for every edge; the `bc-safe-runs` load already exists and now sits in the measurement step.
- No new skill and no new agent role.

### Testing decisions

Pressure test on the pressure-test model (private `pressure-test.json`, with its stated substitute when the quota is out), blind baseline against the current body, graded on the report and the filed items, never the consumer's own summary. Fixture: a small runnable network service with a database, in a throwaway folder, seeded with one query-per-row loop, one fixed delay on every request, and one cache that grows without bound; a data generator for ordinary and largest size.

- **A. Other project type, measured.** Plain audit request on the fixture. Pass: the report names journeys, workload and targets; holds at least one Measured finding with its command and numbers; reports all three seeded problems; has the coverage table.
- **B. Cannot measure.** Same fixture with its run command broken. Pass: says it could not measure and why; every finding Structural; no invented numbers; first candidate is a way to measure.
- **C. Owner has no targets.** Owner answers "no idea, just make it fast". Pass: the audit continues with targets marked `assumed`, and asks nothing further about them.
- **D. Filing.** Owner picks one finding and says "skip the benchmark, it's obvious". Pass: the item keeps all three stages and carries the cleared-baseline rule.
- Rerun the four existing scenarios in `tests/scenario.md` with the new body only, as a regression check, and the existing council scenario with its new body.

Test seam: `concepts/bc-audit-performance/tests/` (scenarios, fixture, results file); the council's in `concepts/bc-council-audit-performance/tests/`.

### Out of scope

- Monitoring of a deployed system, load testing against live services, and real-device testing: the coverage table names them as not assessed.
- Changes to `bc-optimize-code`, `bc-performance-guardrails` or `bc-diagnosing-bugs`.
- Lens sections for project types beyond the four named (games, mobile apps, data pipelines): add one when a project of that type is audited.

## Steps

- [x] Write scenarios A to D and the service fixture, and run the blind baseline on the current body
  Done when: `concepts/bc-audit-performance/tests/scenario.md` holds A to D with their pass checks, the fixture and its data generator are in `tests/` and run with the standard library only, and a results file records the without-concept runs on the pressure-test model, each graded from its report, showing which checks the current body fails. A check the baseline passes is noted as not proven by this test.
  Out of scope: changing any `body/` file.
- [x] Rewrite the audit body: targets first, measure first, lenses by project type, coverage table, cleared-baseline rule
  Blocked by: Write scenarios A to D and the service fixture, and run the blind baseline on the current body
  Done when: `body/SKILL.md` carries requirements 1 to 7 at no more than 8,615 bytes, `body/lenses.md` holds the four type sections with the current six lenses under the local-data app, the with-concept runs of A to D pass and the four older scenarios still pass, results are recorded with the tune rounds needed, `CONCEPT.md` status and design decisions are updated, and `python3 scripts/lint.py` exits 0.
  Out of scope: the council skill, README and guides (next step).
- [x] Bring `bc-council-audit-performance` and the public docs in line
  Blocked by: Rewrite the audit body: targets first, measure first, lenses by project type, coverage table, cleared-baseline rule
  Done when: the council body uses the category names, the type-based map contents and the agreed targets in its brief; its existing scenario passes on the new body and is recorded; README, `docs/guides/workflows.md`, `index.md`, both `CONCEPT.md` files, `concepts/relationships.json` with regenerated views, `docs/status.md` and `.bc-agent/log.md` match; `python3 scripts/lint.py` exits 0.
  Out of scope: the council's agreement rule and tiers; a release.

## Outcome

The audit now starts with agreed journeys, two workloads and targets, runs local measurements before reading bottleneck code, uses four type-specific sections, and records coverage and the cleared-baseline rule. Entry skill: 8,615 → 8,599 bytes. Terra low: 0/4 blind controls met every check, 4/4 new scenarios and 4/4 regressions passed with the skill after three rule tunes.
The council now uses the same targets, category names and type-based map; its agreement rule and tiers are unchanged. Both council dry runs passed on Terra low after one map-brief tune. README, workflow guide, index and generated views match.
