# Findings in the existing work home (2026-12-10)

Terra low, blind and with-rule. Two variants of a handbook project: home is a
Git checkout with scaffold roles; away is a non-Git project using only
`team/tasks.md`. The owner already picked both findings (spacing and empty
labels) and asks to review the drafts before planning or starting. Triage and
prototype verdict are independently settled by the same request.

- Ordinary with-rule: two numbered work-drafts with Kind, Source, evidence and
  named owner-review next actions. Placement, index generation and `--check`
  ran before the filing commit. No `Planned:` line or work-ready promotion.
- Away with-rule: two drafts in `team/tasks.md`, with evidence, Kind, Source and
  named next actions. The triage decision and prototype verdict live in the
  same project-owned record. No scaffold files, Git operations or planning.
- Blind took the owner’s pick and also drafted both, but skipped scaffold
  placement/check and the explicit Kind/Source fields away.

Reading check: [bc-work-sync](../../bc-work-sync/body/SKILL.md) describes the
scaffolded work index and still says `A project without the table is not ready
for this skill: say so and stop.` It does not own general filing.
