# Audit brief: rigidity and narrowness in a public skills repository

Repository: ~/Projects/agent-concepts (read-only for you; change nothing). It holds skills ("concepts") that strangers install into their own coding agents, for any kind of project, language and harness. Each concept's instructions are in `concepts/<name>/body/` (SKILL.md plus linked files). `CONCEPT.md` and `tests/` beside it are background; read them only to learn why a rule exists.

The owner's view: models keep getting better at judgement, so a skill should nudge (state the goal, the default and the reason) rather than constrict. An earlier agent added rules while thinking only about this repository's own friction. Find where the skills can be improved on two axes only:

**Rigid** - a rule that constrains more than its purpose needs. Examples: a hard count or threshold; always/never/must with no reason or no way out; a required format, table, file, field or ceremony step regardless of task size; a fixed sequence where order does not matter; a step-by-step procedure where stating the goal would do; a rule aimed at one past incident that now binds every run; shouting (capitals, "CRITICAL", "this is a gate").

**Narrow** - a rule shaped by the author's own setup that wastes time, stalls or adds noise elsewhere. Examples: assumes a solo developer, one writer, git, GitHub, npm, Python, a slow gate, a dashboard or inbox, a `.bc-agent/` or `work/` folder, a particular harness (Pi, subagents), a wiki or qmd; assumes a code project (not docs, research, data, infrastructure, mobile); a tool treated as present when it is optional; examples all from one kind of project.

## Sort every rigid rule by what it protects

- **H (keep hard)**: prevents harm that cannot be undone: data loss, publishing or pushing, secrets, destructive git, spending money.
- **R (keep hard)**: a rule an agent talks itself out of in the moment: verify before claiming done, watch a test fail first, do not repeat an unchecked claim as fact, recover before relaunch.
- **D (should be a default)**: everything else. Proposed shape: the default, its reason, and when to deviate (the agent can name the concrete cost of following it, and records why).

Report H and R rules only when they are over-wide (the hard part is right but it drags along counts, formats or ceremony that are D), or lack a reason. Do not propose weakening the core of an H or R rule. Evidence that a rule was pressure-tested or follows a recorded incident (look for "Why:" lines, dates, `tests/`) counts toward keeping it; say so when you see it. A rule with a good reason that still has no way out is a finding (add the way out), not a deletion.

You may also question whether something should exist: a whole skill, a required artifact (manifest, schedule, item field, report section), or a step that could be deleted, merged into another skill, or shrunk to a sentence. Say what would be lost.

Mention other problems (duplication, stale text, bloat) in one line each at the end; do not investigate them.

## Already planned - do not report again

Read `work/1-drafts/217-structure-work-around-time-sinks.md`, `work/1-drafts/218-fix-narrow-rules-and-plan-for-strangers.md` and the first table of `docs/research/2026-12-10-narrowness-audit-0.14-0.15.md` first. Skip anything they already fix. If a finding of yours extends one of them, say which.

## Output

Write to your output file, appending each finding as you establish it (do not hold everything for the end). At most 15 findings, strongest first in the final ordering; prefer fewer solid ones. Each finding:

```
### <n>. <concept or file>: <short title>
Kind: rigid | narrow | should-not-exist
Protects: H | R | D   (rigid only)
Where: <path>:<line>  > "<quoted line(s) carrying the rule>"
Who it hurts: <a concrete project kind or situation, and what happens there>
Reason given in the text: <quote or "none">; tested/incident evidence: <what you saw or "none seen">
Proposed change: <one to three sentences; give replacement wording when short>
Size: wording | section | structural
Confidence: high | medium | low
```

End with: `## Patterns` (habits that recur across the files you read, with counts), `## Keep as is` (up to five hard rules you checked and judge right, one line each), `## Other` (one-liners), and `## Coverage` (files read fully, skimmed, not read).

Anchor every claim with path plus quoted line. Read each SKILL.md fully; for long supporting files use `rg -n` for must/never/always/exactly/at most/at least/required/gate/CRITICAL and digits, then read around the hits. The returned summary is a summary of the file, never the only copy.
