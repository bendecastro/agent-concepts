---
name: bc-prototype
description: Build a clearly throwaway prototype to answer a design question before committing to a PRD or implementation — logic/state terminal app or UI variants.
disable-model-invocation: true
argument-hint: "What question should the prototype answer?"
---

# Prototype

A prototype is throwaway code that answers one design question. It feeds the bc planning loop: learn fast, record the answer, then delete/absorb before `/bc-ready-to-done` executes production slices.

## Pick the branch

- **Logic/state/business rules unclear** → build a tiny interactive terminal app or script that pushes the state machine through hard cases.
- **UI/UX unclear** → build several radically different variants on one route/page, switchable by URL param or a small floating control.

If ambiguous and the user is not reachable, choose the branch that matches the surrounding code and state the assumption.

## Rules

1. **Throwaway from the first line.** Name files/routes with `bc-prototype`, `scratch`, or `throwaway`; don't make them look production.
2. **Close to context.** Place it near the module/page it informs, following existing project conventions.
3. **One command to run.** Use the project's task runner; print the command in the final note.
4. **No persistence by default.** Use memory; if persistence is the question, use a scratch DB/file clearly marked wipeable.
5. **Skip polish.** No tests, abstractions, or production error handling beyond runnable.
6. **Surface state.** Print/render relevant state after each action or variant switch.
7. **Delete or absorb.** When the question is answered, either delete the prototype or fold the validated decision into real work.

<!-- copy-of: bc-durable-subagents#bc-durable-subagents -->
Load `bc-safe-runs`. Else: project runner (guarded pytest if configured; no custom `--basetemp`), temp/build output in `mktemp -d` outside `/tmp`, targeted tests. Before full suites/worktrees/fan-out, run configured storage check (none: skip, say so); stop on critical/unknown/unavailable.

## Handoff to the bc loop

Before moving to `/bc-draft-to-ready` or implementation, capture:

- The question the prototype answered.
- The verdict / chosen behavior or UI direction.
- Any rejected alternatives worth remembering.
- Whether prototype files were deleted, parked, or intentionally absorbed.

If the committed root `AGENTS.md` sets `Sequence coordination: managed-v1`, follow `saving.md` in installed `bc-setup-project` before changing the main checkout; without that page, save outside the project, never in a temp folder, and say where.

Save the verdict where this project keeps research or decisions, such as a research note or a shared task list. If the project has a "Where things go" table in `.bc-agent/AGENTS.md`, its research role is the default for a dated `<YYYY-MM-DD>-prototype-<slug>/` writeup; a costly-to-reverse verdict also goes to its decisions role, and a product-level requirement to its requirements role when present. If the user explicitly names another place for the writeup, save it there. With a table, say in your report that the research role is where later work will look for it, and offer to move it. Without a durable home, report the verdict and the next action in one line rather than creating a parallel tree. Why: the verdict is the surviving evidence, not the scratch prototype.

When the verdict becomes project work, file it through `bc-file-findings` with `Source: prototype`, the `Kind:` that fits the work, and the writeup’s path. If that skill is unavailable, after the owner agrees, draft the work with its next action in the project’s existing queue. If the tracker is the work home, file the requested picks there. Add other issues, labels or comments only when requested. For a scaffolded work-drafts role, number only from the main checkout, then run `work_index.py --place`, `work_index.py` and `work_index.py --check` before handing off the draft and writeup to `/bc-draft-to-ready` if installed. If the planner is missing, leave the drafts unplanned without `Planned:`, say so and name the Agent Concepts `bc-prototype` pack.

Do not send prototype files to `/bc-ready-to-done` as production acceptance criteria; the writeup is the evidence, and the prototype code is throwaway.
