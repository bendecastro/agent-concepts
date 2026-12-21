# Reading check: companion links name their moment — 2026-12-21

Two links in [SKILL.md](../body/SKILL.md) § Philosophy name the moment to read their companion (item 307, links L3 and L4).

## Before choosing a test's assertions

Link: was "These survive refactors. See [tests.md](../body/tests.md)."; now "These survive refactors. Before choosing a test's assertions, read [tests.md](../body/tests.md)."

Moment: named — before choosing a test's assertions.

Section: `tests.md` exists; § Good tests — integration-style lists what an assertion should check. The anchored link on the Implementation-coupled assertions line is unchanged.

Case read against it: An agent writing its first assertion for a checkout test: the line sends it to `tests.md` before it picks what to assert. Pass.

## Before choosing a test double or designing a seam for one

Link: was "See [mocking.md](../body/mocking.md) for where mocking is and isn't appropriate."; now "Before choosing a test double or designing a seam for one, read [mocking.md](../body/mocking.md) for where mocking is and isn't appropriate."

Moment: named — before choosing a test double or designing a seam for one.

Section: `mocking.md` exists and opens with "# When to mock" ("Mock at **system boundaries** only"), the part the anchored Mock-internals link does not reach.

Case read against it: An agent about to fake an external HTTP API: the line sends it to the opening of `mocking.md` before it shapes the fake. Pass.

Quoted links are shown with their targets rewritten relative to this folder.

Why a reading check suffices: each rewrite is one fixed action at a named moment with nothing to weigh, the bar in root `AGENTS.md` § Test. The rules themselves live in the linked file, which this change does not touch. Reader-side evidence that a named moment changes reading behaviour is step 3's business (item 307), not this check's.

Result: pass. This is a reading check, not a model run.
