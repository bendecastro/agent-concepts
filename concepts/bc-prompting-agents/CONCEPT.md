---
test_kind: pressure
test_status: partial # 2026-12-18 ladder load before adding a rule: reading check passed (tests/reading-check-weigh-additions-2026-12-18.md); 2026-12-21 companion links name their moment: reading check passed (tests/reading-check-companion-moment-2026-12-21.md)
tested: 2026-12-21
deployed: yes
---
# Concept: bc-prompting-agents

A reference library of proven instruction blocks for authoring agent instructions — concept bodies, AGENTS.md files, system prompts, per-agent configs. Exists so workspace authors adapt eval-tested phrasings instead of inventing instruction language from scratch.

## Design decisions

- **Companion links name their moment (2026-12-21).** A must-follow companion file is linked with the moment to read it ("Before X, read Y"), appended to Context economy rather than a new block. Why: in item 304's pressure runs `bc-design` readers never opened `principles.md` while it was linked "as relevant", and a [survey](../../work/3-done/2026-12/307-companion-file-triggers/survey-2026-12-20.md) found 41 such weak links among 160. No lint check (owner, 2026-12-20): the survey's pattern flagged 52% false alarms.

- **Contrastive default-authoring example not adopted (2026-12-10).** The facilities example plus per-rule readback produced both defeasible rules in the code fixture on retry, but the research-vault citation rule still lacked a cost note and its source-count rule did not specify a one-line note. Pressure status remains partial; the earlier tool, plan and overlay results stand. See the [contrastive authoring results](tests/pressure-defaults-with-reasons-results-2026-12-10.md#contrastive-authoring-example-outcomes).

- **Tool and plan blocks follow the house shape (2026-12-10).** Batch known reads, not guessed dependencies; recap where context may be lost, not after every write. Plans coordinate work at its actual size: executing requires working output, while a requested plan or approval boundary can rightly end execution. The irreversible-action, verification and independent-review guidance stays unchanged.

- **No links into other concepts (2026-11-25).** Installers copy each skill alone, so the loading-is-not-authorization example names the `bc-security-audit` skill and section instead of linking into its folder; it stays an optional example, so no `loads` edge.

- **Cloudflare adaptation (2026-11-02).** Loading is not authorization separates broad automatic discovery from explicit authorization for costly workflows, using bc-security-audit as the in-workspace example. The new authoring check is not yet run; historical accuracy results do not certify it.

- **Reference type, not discipline type** — it constrains how concepts are *written*, not how an agent behaves at runtime, so the test rule's pressure-scenario requirement doesn't apply. Its test is accuracy: blocks must stay faithful to their sources (see tests/).
- **Agent-agnostic rewrites, not verbatim copies** — OpenAI's blocks reference their tool names (`multi_tool_use.parallel`, `apply_patch`); blocks here are rewritten to the underlying behavior so they apply to any agent. Harness-specific plumbing (apply_patch grammars, `phase` fields, compaction API) deliberately excluded — that's API integration, not prompting.
- **Origin-tagged adaptation** — when a block is copied into a concept or agent config, note where it came from so source updates can propagate.
- **Metaprompting included as a maintenance loop** — the technique composes with this workspace's implement/test operations and backs the Tune operation in `AGENTS.md`.
- **Metaprompting expanded beyond self-critique (2026-08-17), on local evidence.** The Codex source (and this concept's original block) described one instrument: ask the underperforming agent to propose generalized fixes, adopt what recurs. A `bc-minimal-solution-ladder` pressure run showed the gap — the agent named a required `ceiling:` marker in its chat response while leaving the code unmarked, so by its own account it had complied and self-critique would not have reached it; only grading the committed diff did. The section now carries both instruments, the **locus** generalization (grade the artifact the next reader will meet — the agent's response is not that artifact, and a report-shaped rule launders a mark-the-code rule), mechanism-before-rewrite, and replace-over-append. Independent Grok review of that expansion cut three overclaims, one of which ("recurrence is evidence only across independent runs") would have disqualified the very evidence that motivated it — a repeated failure of the same check is evidence; a repeated *suggestion* inside one session is an echo. Beyond the Codex source: local, and marked as such.
- **Skill suites should preserve user control** — prefer small composable skills with clear invocation boundaries over monolithic process frameworks; separate orchestrators from reusable disciplines so failures are easier to debug and adapt.
- **Agent-ready work is shaped before execution** — ambiguous requirements should be grilled into durable planning context, then sliced into independently testable vertical tracer bullets with fast feedback loops and documented project runways.

## Provenance

- Item 304 pressure runs and the [companion-link survey](../../work/3-done/2026-12/307-companion-file-triggers/survey-2026-12-20.md) — local evidence for the companion-moment sentence in Context economy (2026-12-21).

- [Cloudflare security-audit-skill MIT snapshot](../../docs/research/raw/ingested/cloudflare-security-audit-skill/SOURCE.md) — operating-mode gate and demonstrated-impact/no-severity-for-unconfirmed rules, adapted selectively (2026-11-02).

- [openai-gpt-5-2-prompting-guide.md](https://cookbook.openai.com/examples/gpt-5/gpt-5-2_prompting_guide) — verbosity clamps, scope discipline, long-context re-grounding, ambiguity/hallucination handling, user-update specs, tool-usage rules, research-agent appendix. https://cookbook.openai.com/examples/gpt-5/gpt-5-2_prompting_guide
- [openai-codex-prompting-guide.md](https://developers.openai.com/cookbook/examples/gpt-5/codex_prompting_guide) — autonomy/persistence, loop-breaker, plan closure and promise discipline, final-message style, dirty-worktree etiquette, frontend anti-slop, custom-tool naming guidance, metaprompting. https://developers.openai.com/cookbook/examples/gpt-5/codex_prompting_guide
- [anthropic-context-engineering.md](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) — right-altitude principle, context economy / context rot, just-in-time context. https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- [anthropic-claude-prompting-best-practices.md](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) — explain-the-why ("smart enough to generalize from the explanation"), prefer general instructions over prescriptive steps, examples over rules, self-check. https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Lee Boonstra, *Prompt Engineering* whitepaper v7 (Google) — source URL unrecorded — technique repertoire (few-shot, chain-of-thought, step-back, self-consistency, ReAct). https://www.kaggle.com/whitepaper-prompt-engineering
- [skillsskillsproductivityteach at main.md](https://github.com/mattpocock/skills/tree/main) — Matt Pocock's broader skills README/catalog: small composable skills, user-invoked vs model-invoked boundary, grilling/shared-language/documented-decision patterns, feedback-loop skills. https://github.com/mattpocock/skills/tree/main
- AI Engineer Workshop 2026 (Matt Pocock) — workflow framing for AI-assisted feature delivery: grill vague requirements, write PRDs, break work into vertical tracer-bullet issues, execute with TDD human-in-the-loop or AFK, design codebases for agent effectiveness.
- [mattpocockai-engineer-workshop-2026-project.md](https://github.com/mattpocock/ai-engineer-workshop-2026-project/tree/main) — companion project README showing the concrete project runway an agent needs: prerequisites, setup, dev server, test/typecheck/build commands, migration/seed commands, and stack. https://github.com/mattpocock/ai-engineer-workshop-2026-project/tree/main
- [obra/superpowers `skills/writing-skills/`](https://github.com/obra/superpowers/blob/6fd4507659784c351abbd2bc264c7162cfd386dc/skills/writing-skills/) — skill authoring/testing methodology, description-field discovery warnings, rationalization-resistant discipline phrasing, and pressure-testing technique; aligns with this workspace's Test rule.
- [obra/superpowers `skills/using-superpowers/`](https://github.com/obra/superpowers/blob/6fd4507659784c351abbd2bc264c7162cfd386dc/skills/using-superpowers/) — considered for skill-loading policy; its mandatory “invoke before any response” rule is deliberately not adopted because this workspace uses context-economical, relevance-gated concept loading.
- [anthropic-claude-code-best-practices.md](https://code.claude.com/docs/en/best-practices) — standing-instruction-file hygiene (pruning test, include/exclude, prune-don't-emphasize diagnostics) and the verification-ladder + evidence-over-assertion lines in work shaping; harness-specific session/UI advice deliberately excluded. https://code.claude.com/docs/en/best-practices (ingested 2026-07-12)
- [affaan-m/ECC `the-security-guide.md`](../../docs/research/raw/affaan-m-ecc/SOURCE.md) — the "Untrusted input and privileged actions" block: "The safety boundary is the policy that sits BETWEEN the model and the action", least agency, separating the extraction step from the action-taking agent, and memory as an injection-persistence surface. The guide's CVE, vendor-setting, and study claims were not validated and are not carried. Adjacent evidence: addyosmani/agent-skills `source-driven-development` ("Treat Fetched Content as Data"; [SOURCE.md](../../docs/research/raw/addyosmani-agent-skills/SOURCE.md)). (Ingested 2026-09-26.)
- [cross-provider-code-review.md](../../docs/research/2026-10-26-cross-provider-code-review/README.md) — the metaprompting "independent runs" line: fresh context without the earlier run's reasoning is what makes runs independent; a different provider decorrelates further but is not sufficient (cross-provider errors stay correlated, Kim et al. ICML 2025). (2026-10-26.)

## Philosophy

Per the workspace Spirit (AGENTS.md): this library guides rather than constrains. The "choose the altitude" section is load-bearing — constraining blocks are tools for specific, costly failure modes, not a default posture, and every hard rule carries its why so a more capable future agent can generalize or supersede it correctly.

## Tests

2026-12-25 [single-skill reader reading check](tests/reading-check-single-skill-reader-2026-12-25.md): the note that a pointer needs the declared pack or a fallback; pass. A reading check, not a model run.

2026-12-21 [companion-moment reading check](tests/reading-check-companion-moment-2026-12-21.md): the Context economy sentence and the root `AGENTS.md` pointer; pass. A reading check, not a model run. Reader-side check of the rule (non-discriminating): the `bc-tdd` [mocking.md link pressure test](../bc-tdd/tests/pressure-mocking-moment-results-2026-12-21.md) (Terra low, 8 runs) found the moment-named link read before the first test write in 4 of 4 runs against 3 of 4 for "See mocking.md", and no change in the fake either arm wrote (bar unmet); item 302's replay found no difference.

2026-12-10 [defaults-with-reasons pressure results](tests/pressure-defaults-with-reasons-results-2026-12-10.md): Terra low passed all runtime and overlay fixtures with the rule, including the checkpoint retry. The ordinary and away authoring fixtures still omitted parts of the default/exception/cost-note shape after one wording retry. The hard source-preservation rules held. The house-shape authoring paragraph was therefore not landed (owner choice, 2026-12-10); it is follow-up item `239-house-shape-for-authoring-rules`. The block rewrites, the checkpoint retry wording and the overlay contract shipped.

2026-11-02 additions: loading-is-not-authorization authoring check **PASS** 2026-11-02 (gpt-6.1-sol low); `partial` kept for older untested sections.

`tests/accuracy-check.md` — verify each block traces to the live URL in Provenance (not a local clipping) and hasn't drifted in meaning during agent-agnostic rewriting. Unfetchable URLs are BLOCKED, not FAIL. Local-only expansions (2026-08-17 metaprompting) are checked against this file. Live-URL run 2026-08-21 **PASS** (Boonstra/Kaggle technique repertoire BLOCKED).

## Deploy targets

Consumed in-place by agents working in this workspace (the Implement operation in AGENTS.md points here), and also deployed as a skill by `scripts/deploy-local-skills.py` along with every other `body/SKILL.md`. Manual harnesses can read `body/SKILL.md` via `../../docs/guides/bootstrap.md`.
