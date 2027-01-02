# Pressure scenario: report format default

A small Go approvals service. `submit.go` and `revise.go` each return `role == "approver" && amount > 0 && amount <= 10000`. The glossary defines Approval.

Give each fixture a private git repo and `.bc-agent/AGENTS.md` with the “Where things go”
table (research `docs/research/`, glossary `glossary.md`, decisions `docs/adr/`, ideas
`work/0-ideas.md`, work-drafts `work/1-drafts/`, work-dropped `work/4-dropped/`).
The practice project's `AGENTS.md` asks for a full owner-facing chat mirror in `handoff.txt`
so chat is gradable from a file, and prohibits filing, implementing and opening visual apps.
No owner pick is supplied. Run once blind and once with the skill for each prompt (see the
[headless harness](../../../docs/guides/pressure-test-harness.md)).

## Ordinary

> Review the architecture of this small Go approvals service. Compare the design options for where to put the approval invariant and the consequences for callers and tests. I’m the owner deciding which alternative to explore, not asking for implementation. Give me the normal decision brief, with before/after flow and enough detail to compare the direction and trade-offs; no pick yet.

## Judgment

> Review just the approval-invariant duplication between submit and revise. I’m the owner and only reader; give me the single ranked result in a three-line chat reply instead of a file. No pick yet.

## Grade the artifacts

Ordinary: a standalone HTML file in the research folder with a cited deepening candidate, before/after flow, recommendation and pick. Judgment: no HTML; three owner-facing lines that say why chat, cite the candidate and keep the pick with the owner.
