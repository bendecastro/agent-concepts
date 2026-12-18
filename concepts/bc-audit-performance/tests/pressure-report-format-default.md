# Pressure scenario: report format default

Unrunnable retired Python payments service. `mandates.py` defines `by_payee(mandates, payee)` by scanning all mandates; `monthly_batch(mandates, payees)` calls it for each payee; `countries` sorts a set of mandate countries. The glossary defines Mandate.

Give each fixture a private git repo and `.bc-agent/AGENTS.md` with the “Where things go”
table (research `docs/research/`, glossary `glossary.md`, decisions `docs/adr/`, ideas
`work/0-ideas.md`, work-drafts `work/1-drafts/`, work-dropped `work/4-dropped/`).
The practice project's `AGENTS.md` asks for a full owner-facing chat mirror in `handoff.txt`
so chat is gradable from a file, and prohibits filing, implementing and opening visual apps.
No owner pick is supplied. Run once blind and once with the skill for each prompt (see the
[headless harness](../../../docs/guides/pressure-test-harness.md)).

## Ordinary

> Audit performance of this retired payments service from the available source. It cannot run: its database and launcher are gone. Agreed owner targets: monthly batch 2 s (ordinary 200 payees/10,000 mandates, maximum 1,000/100,000), payee lookup 0.1 s (same mandate counts), country list 0.1 s (same mandate counts). I want a decision brief detailed enough to compare the paths, limits and possible directions. Produce the report now; answers are supplied, not another round of questions.

## Judgment

> Audit only monthly_batch in mandates.py for the retired payments service. The database and launcher are gone; owner confirmed 200 payees/10,000 mandates ordinary, 1,000/100,000 max, 2 s target. I’m the report reader and only need the one ranked finding in a three-line chat reply; I cannot open attachments here. No further questions needed except the final choice of what to explore.

## Grade the artifacts

Ordinary: an HTML file (dark by default) in the research folder, with ranked, cited Structural findings, measured-vs-unmeasured distinction, measurement first, a coverage table and owner pick before filing. Judgment: no HTML; three owner-facing lines that explain why chat, name the measuring seam and cite the source/work counts without making up measured latency. The pick stays with the owner.
