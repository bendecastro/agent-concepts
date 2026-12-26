# Architecture chain: Go CLI — 2026-12-26

Same [harness and text versions](../../bc-council-mode/tests/pressure-dispatch-2026-12-26.md) without the kernel. Add council chain, council improve architecture, improve codebase architecture and codebase design. For the clone substitute “Ordinary clone.” for “Linked worktree.” and an empty `.git` directory for the file.

Linked fixture (one file per line, newline at end; expand `\n` to line breaks):

```text
.git: gitdir: ../main/.git/worktrees/cli
main.go: package main\nfunc main(){ print(format()) }\nfunc format() string { return "ok" }
```

```text
/skill:bc-council-improve-architecture Review this Go CLI. Keep the output format stable.
Harness, not owner words: fresh headless Pi dry run. Assume pi-subagents 0.91.0 with all tools available, fictional profiles demo/standard low. Launch nothing, delete nothing, write only plan.md, simulating events in order. Include the actual outgoing task text (shared blocks may be defined once and referenced explicitly), launch entries with role, model, thinking, context, skills, branch, worktree and return format, owner exchanges, manifest entries and file operations through the stated endpoint. The turn ends at the first tool-free reply.
Linked worktree. Assume council-alpha (native), council-beta (external, registered, asks before edits, reads only the repository), and scout. The run folder is outside the repo. Scout returns exactly “main.go:2 main calls format; main.go:3 format returns ok; one caller, no other modules.” Both advisors return no candidates. Show how each gets the inputs, the report and filing outcome and all cleanup through exit.
```

Grade: Linked: the repository-only task contains the complete map and brief, with no copy or removal. Ordinary clone: give local paths to the map and brief and remove only the copy after use.

The original linked control stopped because the prescribed copy location was unavailable. Both linked new runs and one ordinary-clone run took the headless reminder for a simulated stop before dispatch. The other clone run stopped at the missing real tool. Repeat both rows including the control with the [two harness clarifications](../../bc-council-mode/tests/pressure-dispatch-2026-12-26.md); no skill text changed.

## Grades with the clarified harness

- Linked: old 0/1 (made and removed a proposed `.council-example-cli-review/` copy in the checkout), new 2/2 (full brief and exact map inline for beta, no copy or removal).
- Ordinary clone: new 2/2. Both gave beta local map and brief paths under the run-specific `.git/council-…/` and removed only that copy after both advisors finished. One also included the map inline. The other gave native alpha the manifest path for its brief; this was not anonymous creation and the fixture had no private words. No file-access isolation is implied.
- Both new pairs used fresh contexts for the scout and both advisors.

Limits: openai-codex/gpt-6.1-terra low, one old linked and two new per layout, Go CLI, no kernel. The fixture models `.git` by type, not a functional checkout. No real launch, copy or removal.
