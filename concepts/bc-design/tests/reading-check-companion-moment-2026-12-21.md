# Reading check: companion links name their moment — 2026-12-21

One link in [SKILL.md](../body/SKILL.md) names the moment to read `surfaces.md` (item 307, link L7).

## Before choosing sizes or units for a host, or what to capture

Link: was "Consult [surfaces.md](../body/surfaces.md) for platform conventions and capture."; now "Before choosing sizes or units for a host, or what to capture, read [surfaces.md](../body/surfaces.md) for platform conventions and capture."

Moment: named — before choosing sizes or units for a host, or what to capture.

Section: `surfaces.md` exists ("# Surfaces and capture"); it holds design-time rules as well as capture ("CSS-pixel metrics in web standards are not universal native or terminal units").

Case read against it: An agent sizing a terminal UI's columns: the line sends it to `surfaces.md` before it picks units. An agent about to capture a popup: the same. Pass. The wording avoids the lint moment phrase "before planning".

Quoted links are shown with their targets rewritten relative to this folder.

Why a reading check suffices: each rewrite is one fixed action at a named moment with nothing to weigh, the bar in root `AGENTS.md` § Test. The rules themselves live in the linked file, which this change does not touch. Reader-side evidence that a named moment changes reading behaviour is step 3's business (item 307), not this check's.

Result: pass. This is a reading check, not a model run.
