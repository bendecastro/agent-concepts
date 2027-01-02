# Reading check: no wait-for-quota option when a fallback is configured (2026-12-18)

Source: work item `301-no-wait-for-quota-options` (self-improve report of drain session 2, proposal 4).

Rule: [SKILL.md § Owner instructions and decisions](../body/SKILL.md#owner-instructions-and-decisions), second paragraph: "Whenever you offer the owner options (a park, a per-item-cap hold or the stop report), leave out waiting for a model or provider to become available when the run's model configuration names an available fallback for it (for example a test-model config whose `if_unavailable` names a substitute model); say instead that follow-ups run on whatever that configuration selects then. Why: a configured fallback exists so that work does not wait."

Why mechanical: one fixed action (leave one option out and say the follow-up runs on the configured choice) at one named moment (writing owner options), with nothing to weigh once the configuration names a fallback. This meets the one-sentence mechanical rule bar in [AGENTS.md](../../../AGENTS.md), Test operation.

Result: pass. The section covers each moment where the driver writes owner options:

- **Park** ([SKILL.md](../body/SKILL.md) § Driver-owned landing, the `HUMAN_BLOCKED` paragraph): it starts with "reread and apply before parking" (a link to the section), then "the options and what happens if they pick each". The source pages that write the park text now point to the section at their option clause: [source-work-items.md](../body/source-work-items.md) (`Waiting on owner:` line, "the options (as Owner instructions and decisions allows)", linked to the section) and [source-issues.md](../body/source-issues.md) (the `HUMAN_BLOCKED` comment, same pointer). Neither copies the rule.
- **Per-item-cap hold** ([SKILL.md](../body/SKILL.md) § Bounded replanning, Per-item cap): "record the open findings and a recommended next action in the item and the stop report". The recommended next action is an option list to the owner, so the section's sentence applies; the cap sentence "Only an owner instruction naming the item lifts the hold" is unchanged.
- **Stop report** ([SKILL.md](../body/SKILL.md) § Stop and report): "held or still-blocked outstanding work with next actions" in the run log and "anything that needs the user" in the chat report.

The body names no private fallback file and does not restate what any configuration selects; it points to the run's model configuration.

Limits: whether a fallback is *available* (not also exhausted) is the driver's check at the time; this reading check cannot prove it. When the configuration names no substitute (the public [example](../../../docs/examples/pressure-test.example.json) asks the owner), a wait option stays allowed.
