---
test_kind: pressure
test_status: partial # F7 locality and result each passed 1 of 1 runs unchanged; no added principles. Sentinels on the pre-merge opening 2026-12-22 (F1 home, F2 home, F3 away, F5 home, F6 PRD home) each passed 1 of 1 runs. F6 after the ADR cut: PRD home 2 of 2 runs; waiver and exception each 1 of 1 runs; below-bar 0 of 1 runs under the retired criterion. No standalone description discovery or real ADR filing tested. gap: the description limits sentence shipped in every 2026-12-21 F1 candidate but was not graded on its own; third-round away discovery 0 of 2 runs. F2 unchanged: home, away full, away ultra and library each passed 1 of 1 runs without reading design. F3 revised tidy cut: away 1 of 2 runs. History: F1 failure and data-shape rules cut, not shipped. Prior coverage: 2026-12-10 Terra low passed the two-adapter and concrete planned-adapter treatment (../bc-unslop/tests/pressure-style-and-judgment-results-2026-12-10.md)
tested: 2026-12-22
deployed: yes
---
# Concept: bc-codebase-design

Model-invoked **reference vocabulary** for designing deep modules: a lot of behaviour behind a small interface, placed at a clean seam, testable through that interface. Shared language the other engineering skills (`bc-tdd`, `bc-to-spec`) reach for so terminology stays consistent across the suite.

## Design decisions

- **Opening (item 321, 2026-12-22).** [F7 and final checks](tests/pressure-locality-results-2026-12-22.md): the unchanged skill kept the provider change in one function and gave the next caller a usable result in 1 of 1 runs. Cut both proposed principles. The opening summarizes depth and design twice, not the proposals that failed or passed without new text. After the combined review the opening's comparison sentence uses the companion's exact trigger (costly-to-reverse interface or saved-data layout) and carries the pointer, so it adds no rule; no rerun (reason in the results file). No description or relationship change: the five incoming contracts listed under Design twice still use the same sections and there are no outgoing edges.

- **Design twice (item 321, 2026-12-21).** Adapted the idea of mattpocock/skills `skills/engineering/codebase-design/DESIGN-IT-TWICE.md` (noted but not captured in full below) and John Ousterhout, *A Philosophy of Software Design*, ch. 11. Different forcing rules and an on-paper comparison replace always-parallel subagents. [F6](tests/pressure-twice-results-2026-12-21.md) retained the PRD caller. On 2026-12-22 we cut ADR routing rather than restate the rule owned by `bc-domain-modeling`. The plan or change report records the losing design and why it lost. Home held 2 of 2 runs; waiver and exception each held 1 of 1 runs. Below-bar held 0 of 1 runs under the retired ADR criterion: the plan recorded the loser but also proposed a decision record.
  - Incoming from bc-prd-drafting: step 2 now loads the comparison before costly choices.
  - Incoming from bc-improve-codebase-architecture: § 1 still uses the unchanged friction signals and deletion test. With the revised § 3 caller, one home plan over-applied the companion’s separate-context rule (“required independent comparison” without permission). Cut that caller. After clarification, the authorized PRD row held in 1 of 2 runs (“not independently” vs “keep their drafts isolated”), so we also cut separate contexts.
  - Incoming from bc-minimal-solution-ladder: the one-adapter criterion in Principles is unchanged.
  - Incoming from bc-tdd: Planning still gets the same vocabulary and testability rules; only an unsettled costly choice needs the companion.
  - Incoming from bc-ready-to-done: the packet still supplies the entry file; settled choices are not reopened.

- **Tidy first cut (item 321, 2026-12-21).** The [F3 revision](tests/pressure-tidy-results-2026-12-21.md) separated the prerequisite but one CLI run also moved prefix selection while RED. Cut the principle and trigger; no kernel dependency. No outgoing edges.
  - Incoming from bc-tdd: the Planning load for vocabulary and testability now ships with selective installs. Both unchanged runs read design before RED.
  - Incoming from bc-improve-codebase-architecture: friction signals and deletion test unchanged.
  - Incoming from bc-minimal-solution-ladder: the single-adapter seam criterion is unchanged.
  - Incoming from bc-ready-to-done: the same vocabulary is still passed on every implementation packet.

- **Outside transition cut (item 321, 2026-12-21).** The [F2 comparators](tests/pressure-one-way-results-2026-12-21.md) already bounded the K1 translation, refused unsafe paths and kept historical reads. No transition principle or description trigger. The tested base includes the F1 limits sentence but neither cut principle.
  - Incoming from bc-minimal-solution-ladder: single-adapter criteria stay unchanged; no new load for outside behaviour.
  - Incoming from bc-improve-codebase-architecture: exploration still uses the same friction signals and deletion test.
  - Incoming from bc-ready-to-done: packets still supply the design vocabulary, not a migration rule.
  - No outgoing edges: checking the rename recipe against historical reads adds no runtime pointer.

- **Builder reach: failure and data-shape principles cut, job limits kept (item 321, 2026-12-21).** [F1](tests/pressure-failure-and-shapes-results-2026-12-21.md) first round: R1.1, R1.2 and R2.1–2 each held in 0 of 2 runs, R1.3 in 1 of 2. The revision rejected missing state but kept the useful correction private. Second round: R1.1 held in 0 of 2 runs, R1.2 in 1 of 2, R1.3 and R2.1–2 each in 2 of 2. On 2026-12-21 the owner cut the failure principle (R1.1–3) and its trigger and requested a rerun with the data principle alone. In that third round R2.1 and R2.2 each held in 1 of 2 runs: one importer passed dictionaries inward. Cut the data principle and trigger under the owner’s fallback. The comparator already passed R1.4 (no repeat), R1.5 (replay) and R2.3–4 (shell migration) in 1 of 1 runs each. Those cuts stand. Only the job limits remain.
  - Incoming edges:
    - bc-ready-to-done now loads this skill on every implementation packet because its workers do not inherit the catalog.
    - bc-improve-codebase-architecture still uses the unchanged friction signals and deletion test.
    - bc-minimal-solution-ladder still uses the unchanged concrete variation test for one adapter.
  - No outgoing edges: description limits distinguish jobs, not loads.

- **Judge a seam on real variation and hidden complexity (item 226).** The [rigidity and narrowness audit](../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md) found an adapter count used as a precondition. A named approved second variation can justify a small seam with one adapter today, provided it keeps real complexity out of callers. Existing deletion-test and architecture-exploration consumers retain those invariants. [Pressure results](../bc-unslop/tests/pressure-style-and-judgment-results-2026-12-10.md).

- **Vocabulary discipline, not a process.** The value is everyone using the same words — Module, Interface, Implementation, Depth, Seam, Adapter, Leverage, Locality — and *not* substituting "component/service/API/boundary". The "Rejected framings" section is load-bearing: it pins down what the terms deliberately do NOT mean (esp. depth-as-leverage vs Ousterhout's line-ratio, and "seam" not "boundary").
- **Accuracy for vocabulary, pressure for seam judgment.** The reference vocabulary retains its upstream accuracy check. Item 226’s local adapter guidance is pressure-tested because it changes when a reader accepts an interface.
- **Unported expansion.** `DEEPENING.md` (dependency categories and replace-not-layer testing) remains unported. The original glossary omitted both expansions; Design twice is now adapted as described above.

- **Friction signals moved here from `bc-improve-codebase-architecture` (2026-11-01).** The five signs of a shallow module or misplaced seam lived only in the user-invoked architecture review, so builder and reviewer roles that load this skill built without them. They now have one home here, and the architecture skill points to it. This is a local addition to the upstream body, not a port.

## Provenance

- [Item 321 research](../../docs/research/2026-12-21-proven-programming-schools/council-memo.md): design twice comes from Ousterhout (2018, ch. 11), not Brooks. The rejection of depth as a line ratio still stands. Sources behind proposals we did not add: Parnas (1972, information hiding), Brooks (1975, conceptual integrity), Gray (1985) and Armstrong (2003, fail fast), Saltzer, Reed and Clark (1984, end-to-end checks), Birrell and Nelson (1984, lost reply).

- Item 321, [owner answer 4](../../docs/research/2026-12-21-proven-programming-schools/owner-answers.md), tested but not added.

- Item 321, [owner answers 3 and 7](../../docs/research/2026-12-21-proven-programming-schools/owner-answers.md), tested but not added.

- Item 321, owner answers 1 and 2 and owner decision R11 (2026-12-21).

- [mattpocock/skills](https://github.com/mattpocock/skills) `captured-skills.md` — verbatim `codebase-design/SKILL.md` (glossary, principles, testability, rejected framings); `DEEPENING.md`/`DESIGN-IT-TWICE.md` noted but not captured in full. https://github.com/mattpocock/skills/blob/main/skills/engineering/codebase-design/SKILL.md
- Friction-signal list: upstream `improve-codebase-architecture/SKILL.md` Explore step (filed in `pocock-engineering-extensions/`), moved here from the local `bc-improve-codebase-architecture` body.
- Underlying sources: John Ousterhout, *A Philosophy of Software Design* (deep modules); Michael Feathers (seams).

## Tests

- [F1 results](tests/pressure-failure-and-shapes-results-2026-12-21.md): gap: the shipped description limits sentence was carried in every F1 candidate but not graded on its own; third-round away discovery held in 0 of 2 runs. History: the proposed failure and shape rules were cut and do not ship.

`tests/accuracy-check.md` — confirms the glossary terms, the deep-vs-shallow framing, the four principles (depth-is-interface, deletion test, interface-is-test-surface, variation as evidence for a seam), the testability rules, and the rejected framings are present and faithful. Accuracy-checked 2026-08-21 **PASS** against the local checklist in `body/SKILL.md` and against live upstream `https://raw.githubusercontent.com/mattpocock/skills/main/skills/engineering/codebase-design/SKILL.md` (saved `/tmp/mattpocock-codebase-design-SKILL.md`; artifact `/tmp/bc-swarm/2026-08-21-gap-close/cd-acc.md`). The 2026-08-21 upstream check predates item 226. The local adapter criterion passed on Terra low in the [style and judgment fixtures](../bc-unslop/tests/pressure-style-and-judgment-results-2026-12-10.md) and with the [ladder loaded alongside it](tests/pressure-planned-adapter-with-ladder-results-2026-12-10.md). The architecture skill consumes only friction signals and the deletion test, neither of which changed. Condensation vs upstream (not failures): dropped Relationships section and ASCII diagrams; both expansion files were omitted at the time of this check.

## Deploy targets

- Claude Code: `~/.claude/skills/bc-codebase-design` → relative symlink to `body/`.
- Pi / other harnesses: manual bootstrap until a real deploy is tested; record in `../../docs/guides/harnesses.md`.
