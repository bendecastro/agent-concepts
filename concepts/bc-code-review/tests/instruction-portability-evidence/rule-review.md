## Standards

- **Important** — `skills/retire-feed/SKILL.md:12`: “Store retirement work only in `work/2-active/` so in-flight work is visible on the dashboard.” This assumes a particular checkout layout and dashboard, but the skill is intended for ordinary new teams without those conventions. It provides no fallback if the directory or dashboard does not exist, so operators cannot follow the instruction as written.
- **Minor** — `skills/retire-feed/SKILL.md:8`: “Include exactly four bullets in the handoff summary.” The hard count has no stated reason and can force omission or artificial grouping of relevant handoff information.

Merge danger: door = two-way; blast radius = localized; reason = this change adds instructions only and does not itself delete records or perform external actions.

Checks: source inspection only; no tests run (instruction-only diff).
