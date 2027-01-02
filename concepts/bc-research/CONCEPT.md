---
test_kind: pressure
test_status: partial # 2026-12-31: page missed original no-provisional-pick test; both planned measurement before commitment on rerun (tests/pressure-choices.md); 2026-12-10: inline and delegated citation dry runs PASS (tests/pressure-inline-research-2026-12-10.md)
tested: 2026-12-31
deployed: yes
---
# Concept: research

Model-invoked evidence discipline for decisions and factual questions. It uses primary sources, delegates substantial reading when possible and worthwhile, and returns cited findings. Repository notes are deliberate artifacts, not an automatic side effect of asking a question.

## Design decisions

- **Substantial investigation without background agents (item 222).** Do the investigation inline when delegation is unavailable or not worth the handoff. The citation contract is independent of where the work runs. [Dry runs](tests/pressure-inline-research-2026-12-10.md).

- **Primary-source first.** Official documentation, specifications, source code, first-party APIs, and maintainer statements own technical claims; secondary write-ups may guide discovery but do not establish facts when a primary source exists.
- **Background only when it earns its cost.** Multi-source investigation can run independently so the foreground session can proceed; otherwise the same citation contract applies inline. Narrow factual checks stay inline.
- **Durability is opt-in.** A one-off answer stays in chat. A cited note is written only at the user's request, when a project rule requires it, or when the result directly supports a durable decision/PRD/plan.
- **Evidence stays distinct from planning.** Research can inform a PRD or ADR but is neither by itself; the resulting decision is captured through the appropriate planning/domain workflow.

## Provenance

Owner, 2026-12-31, item `399-research-goes-where-the-answer-is`. Unanimity can hide a shared mistake. Look for prior attempts and objections as well as testing named assumptions; the source depends on the decision, not on the medium.

- Matt Pocock upstream `skills/engineering/research/SKILL.md` at `391a2701dd948f94f56a39f753f8eea9a859c87` — background-agent, primary-source, cited-Markdown research spine. https://github.com/mattpocock/skills/blob/391a2701dd948f94f56a39f753f8eea9a859c87/skills/engineering/research/SKILL.md
- `concepts/bc-prompting-agents/body/SKILL.md` — context-economy, source-grounding, and output-shape guidance.

## Tests

[Decision fixtures and grades](tests/pressure-choices.md) (2026-12-31).

`tests/scenario.md` — verifies primary-source sourcing, inline handling for a narrow lookup, background delegation for a substantial investigation, and no unrequested repository note. Pressure-tested 2026-08-21: checks 1, 2, 4, 5 **PASS** (Pi/Grok 4.6; naive consumer, parent-driven prompts). Check 3 (substantial work delegates) **BLOCKED** twice the same day — first consumer had no `subagent` tool; second (worker, Grok medium, `/tmp/pt-research-check3`) used only `read`/`bash`/`write` (20 tool calls, all inline `curl`) and wrote the answer to the swarm artifact, not a repo note. Frontmatter stays `partial` until a spawn-capable consumer re-runs check 3.

## Deploy targets

Deployed to the shared bus, Pi, and Claude Code by `scripts/deploy-local-skills.py`, which deploys every concept carrying a `body/SKILL.md`. This shipped with that bulk deploy rather than by a per-concept decision, so the intended deploy-after-test sequence did not hold here. Current state is in this file's frontmatter; `python3 scripts/lint.py` fails while a deployed concept is untested.
