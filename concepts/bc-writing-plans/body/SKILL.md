---
name: bc-writing-plans
description: Use when an approved spec or resolved requirements need to become a detailed implementation plan before code is changed.
---

# Writing Plans

Write plans for a capable engineer or fresh agent with little project context. The plan must be concrete enough to execute task-by-task without guessing.

<!-- copy-of: bc-durable-subagents#bc-durable-subagents -->
Load `bc-safe-runs`. Else: project runner (guarded pytest if configured; no custom `--basetemp`), temp/build output in `mktemp -d` outside `/tmp`, targeted tests. Before full suites/worktrees/fan-out, run configured storage check (none: skip, say so); stop on critical/unknown/unavailable.

Plans must be storage-safe: every command follows `bc-safe-runs`, and worktree cleanup comes only after proving the work's commits are in `HEAD`. Why: unsafe commands in plans become unsafe execution.

Name the project's own targeted check for each task and one whole-result check for landing: a suite, link check, dry run, preview, or the project's equivalent. If it produces a preview or dry-run output, name what to inspect in that output. If the result needs a before/after comparison, name what to capture before changes; otherwise omit the baseline. Why: task checks catch local mistakes quickly; one shared landing check catches interactions without making every task repeat it.

## Scope gate

Before planning, check whether the spec contains multiple independent subsystems. If so, split into separate plans or ask the user which subsystem to plan first. One plan should produce one working, testable slice. <!-- trigger-allow: internal scope gate for standalone plan writing, not a handoff from the planning pipeline -->

## Plan location

Use the project’s stated plan location. If none exists, suggest `docs/plans/YYYY-MM-DD-<feature>.md` (or preserve an existing local convention).

## Required header

```markdown
# <Feature> Implementation Plan

**Goal:** <one sentence>
**Architecture:** <2–3 sentences about the approach and boundaries>
**Tech stack:** <relevant project tools/libraries>
**Execution note:** Work task-by-task. Use TDD where behavior changes. Verify each task and use the project's checkpoint.

---
```

## Before tasks: file map

Map planned files before decomposing tasks:
Apply `bc-naming-things` when choosing domain or public code names in the file map and tasks.

- Create: exact paths and responsibilities.
- Modify: exact paths, relevant functions/sections if known.
- Tests: exact test files/commands.
- Docs/config/migrations if applicable.

Prefer well-bounded files with clear interfaces. Follow existing project patterns; include targeted cleanup only when it directly serves this feature.

## Task shape

Each task should be small enough to implement and verify independently. Use checkbox steps. Include a task commit command with explicit paths only if the project commits per task; otherwise name its checkpoint (for example, review the combined diff before a squash).

For code changes, include:

- Failing test to write.
- Command to run and expected failure.
- Minimal implementation shape or exact code when known.
- Command to verify green.

Never write placeholders: `TBD`, `TODO`, “add appropriate error handling”, “write tests for this”, “similar to above”, or references to functions/types not defined by earlier tasks.

## Self-review before handoff

Check:

1. Every spec requirement maps to a task.
2. No placeholder or vague instruction remains.
3. Function/type/path names are consistent across tasks.
4. The task order respects dependencies.
5. Each task has a meaningful verification command.

Fix issues inline before presenting the plan.

## Handoff

After saving the plan, offer execution modes rather than assuming one:

1. Fresh-agent/task execution, with review between tasks.
2. Inline execution in this session.
3. Stop after planning.

Do not start implementation until the user chooses or previously authorized execution.
