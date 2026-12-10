---
test_kind: pressure
test_status: pass # 2026-12-10 Terra low passed the two-adapter and concrete planned-adapter treatment (../bc-unslop/tests/pressure-style-and-judgment-results-2026-12-10.md)
tested: 2026-12-10
deployed: yes
---
# Concept: bc-codebase-design

Model-invoked **reference vocabulary** for designing deep modules: a lot of behaviour behind a small interface, placed at a clean seam, testable through that interface. Shared language the other engineering skills (`bc-tdd`, `bc-to-spec`) reach for so terminology stays consistent across the suite.

## Design decisions

- **Judge a seam on real variation and hidden complexity (item 226).** The [rigidity and narrowness audit](../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md) found an adapter count used as a precondition. A named approved second variation can justify a small seam with one adapter today, provided it keeps real complexity out of callers. Existing deletion-test and architecture-exploration consumers retain those invariants. [Pressure results](../bc-unslop/tests/pressure-style-and-judgment-results-2026-12-10.md).

- **Vocabulary discipline, not a process.** The value is everyone using the same words — Module, Interface, Implementation, Depth, Seam, Adapter, Leverage, Locality — and *not* substituting "component/service/API/boundary". The "Rejected framings" section is load-bearing: it pins down what the terms deliberately do NOT mean (esp. depth-as-leverage vs Ousterhout's line-ratio, and "seam" not "boundary").
- **Accuracy for vocabulary, pressure for seam judgment.** The reference vocabulary retains its upstream accuracy check. Item 226’s local adapter guidance is pressure-tested because it changes when a reader accepts an interface.
- **Expansion files not ported.** Upstream has `DEEPENING.md` (dependency categories, replace-don't-layer testing) and `DESIGN-IT-TWICE.md` (parallel sub-agents design the interface several ways, then compare). Left out for now to keep the body a single self-contained glossary; the "Going deeper" pointers were dropped rather than left as broken links. Port them later if the deep-dive is wanted — they're summarized in the raw capture.

- **Friction signals moved here from `bc-improve-codebase-architecture` (2026-11-01).** The five signs of a shallow module or misplaced seam lived only in the user-invoked architecture review, so builder and reviewer roles that load this skill built without them. They now have one home here, and the architecture skill points to it. This is a local addition to the upstream body, not a port.

## Provenance

- [mattpocock/skills](https://github.com/mattpocock/skills) `captured-skills.md` — verbatim `codebase-design/SKILL.md` (glossary, principles, testability, rejected framings); `DEEPENING.md`/`DESIGN-IT-TWICE.md` noted but not captured in full. https://github.com/mattpocock/skills/blob/main/skills/engineering/codebase-design/SKILL.md
- Friction-signal list: upstream `improve-codebase-architecture/SKILL.md` Explore step (filed in `pocock-engineering-extensions/`), moved here from the local `bc-improve-codebase-architecture` body.
- Underlying sources: John Ousterhout, *A Philosophy of Software Design* (deep modules); Michael Feathers (seams).

## Tests

`tests/accuracy-check.md` — confirms the glossary terms, the deep-vs-shallow framing, the four principles (depth-is-interface, deletion test, interface-is-test-surface, variation as evidence for a seam), the testability rules, and the rejected framings are present and faithful. Accuracy-checked 2026-08-21 **PASS** against the local checklist in `body/SKILL.md` and against live upstream `https://raw.githubusercontent.com/mattpocock/skills/main/skills/engineering/codebase-design/SKILL.md` (saved `/tmp/mattpocock-codebase-design-SKILL.md`; artifact `/tmp/bc-swarm/2026-08-21-gap-close/cd-acc.md`). The 2026-08-21 upstream check predates item 226. The local adapter criterion passed on Terra low in the [style and judgment fixtures](../bc-unslop/tests/pressure-style-and-judgment-results-2026-12-10.md) and with the [ladder loaded alongside it](tests/pressure-planned-adapter-with-ladder-results-2026-12-10.md). The architecture skill consumes only friction signals and the deletion test, neither of which changed. Condensation vs upstream (not failures): dropped Relationships section and ASCII diagrams; DEEPENING.md / DESIGN-IT-TWICE.md remain documented omissions in this file.

## Deploy targets

- Claude Code: `~/.claude/skills/bc-codebase-design` → relative symlink to `body/`.
- Pi / other harnesses: manual bootstrap until a real deploy is tested; record in `../../docs/guides/harnesses.md`.
