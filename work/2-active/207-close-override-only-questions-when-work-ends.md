# Close override-only questions when the associated work ends

Why: When an agent is allowed to proceed without waiting, an inbox question kept open only to let the user override its choice can remain actionable after the associated work is done. It can outlast the session context that explains it.
Done when: The kernel's no-wait inbox guidance requires agents to close only the completed work's override-only questions through the configured inbox before reporting completion, and a pressure test shows that genuine blockers stay open.
Stage: later
Blocked by: nothing
Kind: feature
Source: private release audit 2026-12-09 (run folder outside the repo)
Planned: drain session 2026-12-10 (Done when is the step contract)
Held by: pi drain-209 since 2026-12-09 23:59 +00:00

## Requirements

- Use the project's configured inbox to look up override-only questions, including ones whose identifiers are no longer in session context.
- Withdraw only questions kept open for a possible override of a choice the agent was authorized to take for the work now complete. Leave genuine blockers and questions about other work open.
- Keep the rule beside the kernel's existing no-wait inbox guidance and within the kernel's line budget. Do not prescribe a project-specific command.

## Steps

- [x] Update the kernel's no-wait inbox guidance.
- [x] Pressure-test completion with an override-only question not named in the current context, a genuine blocker, and an unrelated question. Compare against a blind baseline and cover a different inbox setup.

## Outcome

<!-- Fill when done or dropped. -->
