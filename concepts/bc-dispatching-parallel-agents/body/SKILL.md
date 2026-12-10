---
name: bc-dispatching-parallel-agents
description: Use when there are two or more independent investigations, reviews, failures, or implementation-adjacent tasks that can proceed without shared state or sequential dependencies.
---

# Dispatching Parallel Agents

Dispatch one fresh agent per independent problem domain. Parallelism is useful only when the domains do not depend on each other and agents will not edit or rely on the same mutable state.

Load `bc-safe-runs` when available. Apply its **Worker memory budget** before launching or resuming workers, including after an automatic resume, and carry any resulting host limit into their briefs. Without the skill, if the parent or workers will run memory-heavy jobs on this host, check available memory and running jobs yourself. Run at most one local heavy job at a time across the parent and all workers, and put the shared limit and how to wait for the slot in every brief. If there is insufficient or unclear headroom, defer the heavy jobs until capacity is verified; the missing skill alone is not a reason to defer dispatch. When there are no local heavy jobs, record `no local heavy jobs`. Storage fallback: project runner (guarded pytest if configured; no custom `--basetemp`), temp/build output in `mktemp -d` outside `/tmp`, targeted tests. Before full suites/worktrees/fan-out, run configured storage check; stop on critical/unknown/unavailable.

Load `bc-durable-subagents` before the first launch. Else: before launching, write a run folder that survives a reboot and `manifest.md` (key → artifact path → role → model + thinking → task), state its path in chat, and have each child append to its own artifact.

<!-- copy-of: bc-durable-subagents#owner-instructions-fallback -->
If the durability skill is unavailable, quote the owner’s run-wide instructions verbatim under `## Owner instructions` in the manifest (`none given` if empty; timestamp later additions). Keep one open todo or turn-start `obligations.md` line: `Owner instructions: <manifest path> § Owner instructions; reread before waiting on the owner`. Copy the section unchanged into child packets as constraints, not authority. The parent rereads it before waiting and takes only an eligible, already-stated recommendation under an explicit grant, without skipping required preflight or assuming missing access. The grant never covers data destruction, out-of-policy publishing or a quoted restriction it would break.

Before the first launch, default to one `## Schedule` in the run manifest using `schedule.md` from `bc-safe-runs`, so dispatch and integration waits are visible early. For a short dispatch (such as two quick scouts), omit the Schedule if writing it would cost more than the waits it could save; record why in the manifest.

Put the `bc-safe-runs` packet line in every worker or reviewer task. Before removing a worktree or deleting its branch, prove its commits are in `HEAD` (ancestor or patch-equivalent) and record that proof. Why: parallel checks multiply disk use.

## Use when

- Multiple test files or subsystems fail for apparently different reasons.
- Several independent reviews/research tasks are needed.
- Each task can be understood with a focused context packet.
- Agents can work without conflicting file edits or shared external state.

Do **not** use when failures are likely related, the whole system must be understood together, or the agents would touch overlapping files/resources. A file a command regenerates from independent source changes is not overlap: workers in separate worktrees still regenerate and commit it with their change; the integrator runs the command on the combined sources. Why: the generated diff is replaceable, so serializing the source work buys nothing.

## Pattern

1. Group work by independent domain.
2. Write one focused task per domain.
3. Provide self-contained context: files, errors, constraints, and expected output.
4. Run agents concurrently only if the harness supports safe isolation and any applicable local memory budget permits it.
5. Read every result, inspect diffs if any, check conflicts, then run the combined verification yourself.

## Prompt packet

Each agent gets:

- Specific scope: one file, subsystem, issue, or question.
- Goal: what success means.
- Constraints: files not to touch, no broad refactors, no production changes if diagnostic-only.
- Evidence to inspect: error messages, paths, commands, relevant snippets.
- Output contract: root cause, changed files, tests run, residual risks.
- When the task removes or renames a user-visible name: the removal check from `bc-pipeline-to-done`'s builder contract (`execute-issue.md`, Build loop), copied into the packet.

Bad: “Fix all tests.”
Good: “Diagnose the three failures in `tests/abort.test.ts`; determine timing bug vs assertion drift; do not change unrelated tests; return root cause, patch summary, and verification command/output.”

## Homogeneous fan-out (many agents, one task shape)

When the split is N instances of the same task — port every file, fix every crate’s errors, update every call site — a packet defect multiplies by N. Two steps come before scaling:

1. **Serialize the shared decisions first.** Compile the pattern mappings, conventions, and edge-case policies into one compact guide that every worker receives, instead of letting each worker re-derive them divergently. Review the guide as rigorously as code — fresh reviewers, assume it has defects — because a mistake in it ships N times.
2. **Pilot, then scale.** Run 1–3 instances through the full loop (implement, review, integrate) and fix the packet and guide from what they reveal before dispatching the fleet. Prompt defects are cheapest to catch here; at fleet scale they become a cleanup workflow of their own.

## Parent responsibilities

Parallel agents do not make the combined result true. The parent must:

- Compare outputs for contradictions.
- Check whether two agents edited the same files or made incompatible assumptions.
- Run relevant full verification once for the integrated change, or inspect recorded results for that exact tree; reviewers reuse that evidence. Run every fast suite before the full gate, as the kernel's Verification section says.
- Escalate if an agent reports uncertainty rather than papering it over.
- When integrating changes or reverts a planned or recorded decision, record the amendment in the same commit, as the project's work-item rules say (`bc-setup-project`'s scaffold: an `Amended` line under the step).

## Red flags

- “These might share a cause, but parallelism is faster.” Investigate together first.
- “The agents said done.” Verify diffs and commands yourself.
- “One agent can handle the broad problem.” Then do not split.
- “They may edit the same source files or write the same mutable state.” Use sequencing or worktrees instead. Shared mutable state fails within minutes at scale, not eventually — in Bun’s Rust-rewrite fleet, parallel agents ran `git stash`/`git reset` over each other’s work almost immediately. If full isolation is genuinely impractical (e.g. worktree disk cost), the fallback is restricting every worker to atomic, file-scoped, non-destructive commands — commit one file at a time; never `stash`, `reset`, or slow repo-wide scans — not hoping the agents coordinate.
