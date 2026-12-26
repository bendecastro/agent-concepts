---
test_kind: pressure
test_status: partial # 2026-12-26 delivery dry runs: linked and ordinary checkout 2/2 each (tests/pressure-dispatch-2026-12-26.md); 2026-12-24 item 332: K-multi-1, K-multi-2, K-bare and K-schedule each passed 2/2 scored dry runs (tests/pressure-owner-words-multi-results-2026-12-24.md); 2026-12-23 item 329: brief opens with the owner's words, K and K-schedule 6 of 6 runs each on the landed § 3, four of each six with unlanded question triage loaded in bc-council-mode (tests/pressure-owner-words-results-2026-12-23.md); 2026-12-22 item 327: pi-subagents 0.91.0 calls, reading check pass, live probe passed after one correction, stranger run pass (tests/reading-check-pi-subagents-0-91-2026-12-22.md); 2026-12-12 seat contribution reporting passed (see Tests); 2026-12-10 Terra low passed ordinary and away map, relay and adjudication treatment (tests/pressure-council-relay-and-wiki-lookup-results-2026-12-10.md); 2026-11-26 missing-subagent stop accuracy-checked (no new model run); architecture chain unchanged after extraction, 4/4 dry runs (2026-11-24, Terra low); no live council run through the recipe; second chain not yet built
tested: 2026-12-26
deployed: yes
---
# Concept: bc-council-chain

The shared recipe every `bc-council-<job>` skill loads to run a parent skill through the advisor council: roster from whoever is on the council today, one shared map, pass 1 independent candidates, citation-checked merge, pass 2 cross-examination, advisor fallbacks and sandbox-copy cleanup. Each chain supplies only its job-specific parts, listed in the body's "What a chain must define". Not run directly.

## Design decisions

- **Dispatch privacy (item `366-council-keeps-private-text-and-seats-hidden`).** All five chains already take their launch and cleanup rules here. A linked checkout has a `.git` file, not a private directory. Use mode's delivery rule rather than asking each chain to select a copy location. [Dry runs](tests/pressure-dispatch-2026-12-26.md).

- **Settle the opening before the map (2026-12-24).** Waiting until Pass 1 would put unapproved scope in the manifest and spend a scout on it. The outgoing load of `bc-council-mode` now uses Protocol step 1 before § 2; only chains know when a schedule or skill supplied the job instead. No change to map contents or candidates.
  - Incoming `bc-council-audit-security`: Output gate still precedes audit artifacts; preview precedes even folder setup and recon.
  - `bc-council-audit-performance`: “Agree what matters first” still sets journeys and workloads before mapping.
  - `bc-council-challenge-plan`: its required plan path supplies the target; ask for it if missing before reading the plan.
  - `bc-council-find-bugs` and `bc-council-improve-architecture`: whole-tree starts need no topic question (bug hunts default to the whole tree only when small; otherwise their area question still applies); dealt bug focuses and architecture brief extras still follow the opening.

- **The shared brief opens with the owner's words (2026-12-23, item `329-council-gets-owner-words-and-asks-questions`).** Same two parts and rules as `bc-council-mode` Protocol step 1, taken by pointer. A chain can be started by a skill or a schedule, so it then says so rather than inventing a request. The "changes:" wording for `ownerDecisions` is for direct councils only.
  Edges: `bc-council-mode` (loads) changes in the same diff. For each chain that loads this recipe, the brief extras follow the new opening and the candidate format is untouched:
  - `bc-council-audit-performance`: extras are journeys, targets, measurements and paths; no conflict.
  - `bc-council-audit-security`: extras are the run folder, scope, companions and execution boundary; its fresh reviewers get only the candidate fields, not the brief.
  - `bc-council-challenge-plan`: extras are the plan path, part list and objection kinds; no conflict.
  - `bc-council-find-bugs`: extras are the area, hunt name and hunted kinds; no conflict.
  - `bc-council-improve-architecture`: extras are glossary and decision paths and recorded rejections; this is the chain the pressure test runs.

- **Agent search and outdated-install stop for pi-subagents 0.91.0 (2026-12-22, item `327-public-skills-match-pi-subagents-0-91`).** Both match `bc-council-mode`.
  Edges: `bc-council-mode` (loads) changes in the same diff. `bc-council-audit-performance`, `bc-council-audit-security`, `bc-council-challenge-plan`, `bc-council-find-bugs`, `bc-council-improve-architecture` (load this concept) take the roster from § 1 and repeat neither call.

- **Roster applies the council's quota skip (2026-12-22, self-improve proposal 3).** A chain seats every `council-` profile, so without this it would seat an advisor whose provider has no quota left. It reuses `bc-council-mode`'s rule (already loaded) rather than restating it. One mechanical clause, so a reading check stands in for a pressure test. Report: `2026-12-22-agent-concepts-handoff-council-session.md` in the owner's private agent-reflect folder.
- **The scout's map is a starting point (owner, 2026-12-12, item 255-council-map-is-a-starting-point).** In both passes, advisors can follow relevant source beyond the map within their assignment. This keeps one scout's omissions from becoming council-wide blind spots without requiring duplicate scans.

- **Size the shared map and retain unexamined views (item 226).** The [rigidity and narrowness audit](../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md) found a fixed scout route and relay cap. A broad map warrants strong reasoning because every advisor starts from it; a small obvious map can meet the same bar cheaply. Missing relay is not a recorded view. Performance retains the full roster denominator, counts only affirmatives and demotes only for actual evidence-backed disputes: two Strong views out of three can still be Strong when the third is unexamined and target-scale evidence holds. Other chain-specific ranking, launch/resume, roster and pass caps stay unchanged. [Pressure results](tests/pressure-council-relay-and-wiki-lookup-results-2026-12-10.md).

- **Extracted at the second chain (owner plan `work/3-done/2026-11/019-council-find-bugs.md`, decision 6, 2026-11-24).** `bc-council-find-bugs` would have been the second copy of these steps; the second copy is the moment to extract. The steps were moved from `bc-council-improve-architecture` without behaviour change; only the job-specific parts (map contents, candidate format, duplicate rule, agreement rule, report, filing) stayed in that chain. The rationale for each moved step (shared map, shares-of-N thresholds, strong map scout, citation check, sandbox copy) is recorded in [bc-council-improve-architecture](../bc-council-improve-architecture/CONCEPT.md), where those decisions were made.
- **Explicit chain interface.** The body lists what a chain must define, so a new chain is written against a checklist rather than by copying an existing chain.
- **"Never force agreement" lives in the recipe.** The rule binds every verdict rule a chain writes; each chain still defines its own thresholds.
- **Roster overlay moved here.** The private overlay `~/.config/agent-concepts/overlays/bc-council-chain.md` (roster, map-scout model, sandboxed advisor kinds) replaces the per-chain overlay `bc-council-improve-architecture.md`. Generic wording (discover `council-*` profiles, strongest model) is the stranger's full instruction.
- **`bc-council-mode` stays close to its upstream.** The chain steps live here rather than in `bc-council-mode`, which is a lightly modified copy of the `pi-subagents` council skill.

## Provenance

- Item `332-council-brief-collects-all-owner-prompts` (2026-12-24): multi-message requests and the pre-launch preview.

- Work item `329-council-gets-owner-words-and-asks-questions` (2026-12-22): the owner's requests in the councils of 2026-12-12 and 2026-12-22, quoted in its Evidence section.
- Work item `327-public-skills-match-pi-subagents-0-91` (2026-12-22): a stranger run on pi-subagents 0.91.0 had its first launch refused for its shape. New shapes are from the installed 0.91.0 package (`docs/tool-reference.md`, `CHANGELOG.md`, `src/extension/core-tools.js`).

- Owner plan [council-find-bugs](../../work/3-done/2026-11/019-council-find-bugs.md), 2026-11-24.
- Steps moved from [bc-council-improve-architecture](../bc-council-improve-architecture/CONCEPT.md) (owner design 2026-11-22, live run and session reflection the same day).
- Loads [bc-council-mode](../bc-council-mode/CONCEPT.md).

## Tests

- [Multi-message requests](tests/pressure-owner-words-multi-results-2026-12-24.md) (2026-12-24): K-multi-1, K-multi-2, K-bare and K-schedule each passed both scored frozen runs. The next real council is the live check; record it here. After a later wording change in `bc-council-mode`, K-multi-1 passed 1 of 2: one preview left out the Driver note; 0 of 2 after a third round, which put the driver's suggestion in the note ([later rounds](../bc-council-mode/tests/pressure-owner-words-multi-results-2026-12-24.md#third-round-the-driver-note-in-the-preview)); on the final text it passed 2 of 2.

- [Owner's words, results](tests/pressure-owner-words-results-2026-12-23.md) (2026-12-23, item 329; [scenario](tests/pressure-owner-words.md)): K and K-schedule each passed 6 of 6 runs on the landed § 3. Four of each six also had `bc-council-mode`'s unlanded question triage loaded; the full landed text alone passed 2 of 2 on each row. K passed 0 of 2 before the change.
- [Reading check: pi-subagents 0.91.0 calls](tests/reading-check-pi-subagents-0-91-2026-12-22.md) (2026-12-22, item 327): pass; [live probe](../bc-durable-subagents/tests/probe-pi-subagents-0-91-calls-results-2026-12-22.md) passed after one correction; stranger run pass.

[Structured and JSON-only replay](../bc-council-mode/tests/pressure-seat-contributions-results-2026-12-12.md#structured-delivery-and-attribution-2026-12-13) checked the shared merge and chain evidence rules.

[Seat contribution results](../bc-council-mode/tests/pressure-seat-contributions-results-2026-12-12.md) cover private records, late leads, missing data and verification boundaries.

[Off-map evidence in both passes](../bc-council-chain/tests/pressure-off-map-results-2026-12-12.md): two coordinator dry runs passed on 2026-12-12. This covers the map rule, not a full live council.

[tests/scenario.md](tests/scenario.md); results in [tests/results-2026-11-24.md](tests/results-2026-11-24.md).

## Deploy targets

None yet (`deployed: no`). When deployed: `scripts/deploy-local-skills.py` to `~/.agents/skills/`, `~/.pi/agent/skills/`, `~/.claude/skills/`. Deploy together with the cut-down `bc-council-improve-architecture`, which loads it.

- **Pass-2 refinements (owner, 2026-11-24).** A confirm may carry a refinement (corrected premise, narrower direction, sharper reproduction) with evidence, and the report shows it under the advisor's name. Evidence: in both live reviews of one project (2026-11-22 by hand, 2026-11-24 by the chain) one advisor's pass-2 refinements reshaped other advisors' cards, unasked. Dry-run tested through bc-council-find-bugs (2026-11-24, 2/2: the relay asks for refinements and the report carries them under the advisor's name); not yet seen in a live run.
