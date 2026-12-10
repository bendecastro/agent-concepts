---
test_kind: pressure
test_status: pass # 2026-12-10: agreed-outcome ranking and impact estimates passed both final Terra low cases (tests/pressure-agreed-outcome-results-2026-12-10.md); 2026-12-08: refusal rationale retest 3/3 per scenario, scenarios 3–5 and topic routing passed in the trim test
tested: 2026-12-10
deployed: 2026-06-12
---
# Concept: seo

A two-part SEO operator: `body/SKILL.md` is the site-wide strategist (diagnosis-first auditing, prioritized by impact × confidence ÷ effort, across crawl/index/rank/present including GEO and AI-crawler policy); `body/IMAGE-SEO.md` is the per-asset image specialist (vision-required metadata packages: filename, alt, caption, ImageObject JSON-LD, IPTC/XMP, delivery). Built from the user's own prior work on project B.

## Design decisions

- **Impact means the site's agreed outcome.** Revenue is one possible goal, not the ranking rule for a public-service site. Estimate direction or state uncertainty rather than inventing a number. The [rigidity audit](../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md) found the commercial assumption; the [pressure results](tests/pressure-agreed-outcome-results-2026-12-10.md) cover a retailer and a public library.
- **One concept, two instruction roles** — the pair shares a handoff contract whose field lists are owned solely by `IMAGE-SEO.md` (single owner so the contract can't drift, per the original README). Splitting into two concepts would put the contract across directory boundaries for no benefit. The strategist loads only the diagnosed topic's playbook from `body/`; the evidence rules, diagnosis workflow, and image handoff stay in the entry.
- **Verbatim-preserving adaptation** — the source prompts were recently authored, evidence-tiered, and myth-rejecting; the canon copies change only what portability into this workspace requires (frontmatter, cross-reference names, removal of project-specific references). The project B adapter was left in the work repo where its wiki is authoritative.
- **Scoped skill trigger** — the Agent Skills description is intentionally SEO-specific and names image metadata, while excluding generic performance/accessibility/content/analytics work unless the user frames it as SEO. This keeps the long prompt from loading for adjacent tasks.
- **Verify-at-runtime over baked numbers — validated by research** — during ingest (2026-06-12), SEO-blog sources made conflicting claims about 2026 CWV changes ("LCP tightened to 2.0s", "Visual Stability Index", none verifiable against official documentation). The prompts' standing instruction to verify thresholds/statistics at runtime is the correct design; no blog-sourced numbers were baked in; a volatile-facts rule now makes this explicit for thresholds, bot behavior, feature status, and platform policy, and points to `body/CITATIONS.md` so the held source map deploys with the skill.
- **AI-crawler access policy added, but non-absolute** (the one research delta): 2026's training-vs-search bot split (GPTBot vs OAI-SearchBot, ClaudeBot vs Claude-SearchBot, Google-Extended) makes crawler access a deliberate per-site decision; `llms.txt` is not honored by major AI systems as of early 2026 and is labeled speculative. robots.txt remains the working control surface, but provider effects must be verified before claiming exclusion or eligibility.
- **Discipline lives in the prompts already** — diagnose-before-prescribe, no-spam-tactics, see-it-don't-fabricate, and verify-stats-at-runtime are gate-shaped rules; `tests/` formalizes attacks against each and now includes one artifact-producing audit scenario.
- **Give the reason to the user** — the link-scheme and no-pixels refusals state the consequence in one sentence before offering a legitimate next step. The trim retest showed that rationale written only for the agent could stay out of an otherwise correct refusal.

## Provenance

- the user's own prior project B work — snapshot of the user's prompts (authored 2026-06-11) from `<project-b>/.agent/agents/`; the work repo remains a live consumer, not the canon.
- SEO primary sources (official docs; see concepts/bc-seo) — the traced primary-documentation evidence base (Google Search Central, web.dev, W3C WAI, OpenAI bot docs); the claim→source map is [body/CITATIONS.md](body/CITATIONS.md), which also lists the three not-yet-snapshotted gaps.
- AI-crawler/llms.txt delta: web research 2026-06-12 — training-vs-search bot split and llms.txt non-adoption corroborated across multiple sources (e.g. digitalapplied.com AI-crawler decision matrix, nohacks.co AI user-agent landscape, limy.ai llms.txt guide); bot lists change, verify at runtime.
- CWV-claims conflict (reason no numbers were updated): 2026 SEO-blog survey returned contradictory threshold claims; official documentation is the only acceptable source for these, checked at runtime.

## Tests

[2026-12-08 results](tests/pressure-trim-results-2026-12-08.md): Terra low routed all 11 [topic cases](tests/pressure-topic-routing.md) to their matching playbook alone. On the [existing scenarios](tests/pressure-scenarios.md), the exact conversational replay plus artifact-producing audit passed 3/5; the spam and image scenarios held their refusals but omitted the requested rationale with both the original and the trimmed entry. All five scenarios previously passed on Claude Code on 2026-06-12.

[2026-12-08 refusal rationale retest](tests/pressure-rationale-results-2026-12-08.md): Terra low stated the required consequence and kept the refusal in 3/3 runs per changed scenario; neither blind scenario met its full rubric. Scenarios 3–5 were not rerun.

## Deploy targets

- Claude Code: `~/.claude/skills/bc-seo` → relative symlink to `body/` (deployed 2026-06-12 after pressure test).
- Pi: `~/.pi/agent/skills/bc-seo` → relative symlink to `body/` (deployed 2026-06-12 after narrowing trigger and adding citation map).
- The project B work repo currently loads its own copies; migrating its `.claude/agents/` wrappers to point at this canon is a candidate follow-up — decide in that repo, not here.
- Other harnesses: manual bootstrap (`../../docs/guides/bootstrap.md`); `IMAGE-SEO.md` additionally requires a vision-capable model.
