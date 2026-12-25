# Refactor candidates

After a green TDD cycle (all tests passing), look for:

- **Duplication** → extract a function/class.
- **Long methods** → break into private helpers (keep tests on the public interface).
- **Shallow modules** → combine or deepen (see `/bc-codebase-design`).
- **Feature envy** → move logic to where the data lives.
- **Primitive obsession** → introduce value objects.
- **Existing code** the new code reveals as problematic.

<!-- copy-of: bc-durable-subagents#bc-durable-subagents -->
Load `bc-safe-runs`. Else: project runner (guarded pytest if configured; no custom `--basetemp`), temp/build output in `mktemp -d` outside `/tmp`, targeted tests. Before full suites/worktrees/fan-out, run configured storage check (none: skip, say so); stop on critical/unknown/unavailable.

Run affected targeted tests after each refactor step and share full-suite evidence rather than re-running the suite. Why: refactoring needs fast feedback, not repeated full suites. **Never refactor while RED** — get to green first; the passing tests are what make refactoring safe.

## Anti-pattern: refactor while RED

**Never refactor while any test is RED.** Get to GREEN first; only then extract/cleanup with the suite as the net.

**Pressure refusal (refactor while red).** Mid-cycle, with a failing test, user: "While you're here, extract that duplication." → acknowledge, finish GREEN for the current test, *then* refactor. Do not interleave structural cleanup with a red bar.
