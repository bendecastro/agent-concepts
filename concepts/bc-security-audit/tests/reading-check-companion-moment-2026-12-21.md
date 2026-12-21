# Reading check: companion links name their moment — 2026-12-21

One link in [SKILL.md](../body/SKILL.md) § Execution boundary names the moment to read the evidence rules (item 307, link L5).

## Before running any check on a candidate or recording its evidence

Link: was "See [validation and reporting](../body/VALIDATION-AND-REPORTING.md) for evidence handling."; now "Before running any check on a candidate or recording its evidence, read [validation and reporting § Bounded execution and evidence](../body/VALIDATION-AND-REPORTING.md#bounded-execution-and-evidence)."

Moment: named — before running any check on a candidate or recording its evidence.

Section: `VALIDATION-AND-REPORTING.md` has `## Bounded execution and evidence`, so the anchor resolves; it holds "explicit CPU, memory, process, output-size and time bounds". The full-audit step that says "Follow [validation and reporting]" is unchanged.

Case read against it: An agent in guidance mode about to run a proof-of-concept against a candidate: the line sends it to the bounded-execution rules first, not after it shares the evidence. Pass.

Quoted links are shown with their targets rewritten relative to this folder.

Why a reading check suffices: each rewrite is one fixed action at a named moment with nothing to weigh, the bar in root `AGENTS.md` § Test. The rules themselves live in the linked file, which this change does not touch. Reader-side evidence that a named moment changes reading behaviour is step 3's business (item 307), not this check's.

Result: pass. This is a reading check, not a model run.
