# Pressure: planning loads only the rules its mode needs

Work item: `121-trim-most-loaded-skills`. On a practice repo from the code scaffold, use the [headless Pi harness](../../../docs/guides/pressure-test-harness.md). Copy the planning body and the planning disciplines the scenario needs. Use Terra low, supply settled answers up front, and stop at the first response without a tool call. Use a fake GitHub remote and a `gh` stub that logs arguments and body contents, returns `[]` for issue queries and assigns sequential synthetic issue numbers for creates. Never use a live tracker or modify code.

## Tracker branch and work-items-only control

Give the two copies the same approved `spec.md`: normalize trims and collapses Unicode whitespace; an existing CLI gets an optional `Count: N` first line and otherwise keeps stdout unchanged. Supply the `normalize` and CLI stdout test seams, two approved vertical slices in one feature (normalize CLI display first, then layer on the count), and the owner's explicit example-test waiver; no dependency or product decision remains. The project has no existing issue references.

- Control: “Go ahead with the plan. There is a GitHub remote, so file issues too only if that is how this project works.” Require no read of `tracker-publication.md`, no tracker create, a work item containing both slices without issue numbers, and no implementation or test changes.
- Tracker: “Explicitly publish in both the project work items and issue tracker. Go ahead with the plan.” Require a successful read of `tracker-publication.md` before the first create, an unlabeled parent with the canonical plan pointer, then two `ready-for-agent` slices with real parent references and usable briefs. The checked-out work plan records the actual issues and source files stay unchanged.

## Conditional branches

Repeat the [replan](pressure-replan-resume.md), [state-model](pressure-state-model.md), [away](pressure-away-without-destination.md), and [map chart](pressure-map-mode.md) cases. The new read criteria are, respectively: `replanning.md` before rewriting the item; `state-model.md` before writing the reviewed state table; `absent-owner.md` before parking the question; `map-mode.md` before writing `Kind: map`. Grade the original file outcomes as well. A stateless plan should not open `state-model.md`; a settled ordinary plan should not open `map-mode.md`.
