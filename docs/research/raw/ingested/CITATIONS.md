# Citations — ingested sources

This public workspace is built by reading other people's work and adapting it. Every public
concept names its sources in `CONCEPT.md`; this file indexes the source evidence retained here.

**Most upstream material is cited rather than redistributed here.** This workspace keeps local
copies only when an explicit ingest decision requires an immutable evidence snapshot and the
license permits it. The upstream link remains the authority. Every snapshot directory carries a
`SOURCE.md` describing what was taken, what was adapted, and what remains evidence-only.

| Source | Upstream | Notes |
|---|---|---|
| `Agent skill file.md` | [Agent skill file.md](https://herdr.dev/docs/agent-skill/) |  |
| `AI Engineer Workshop 2026.md` | AI Engineer Workshop 2026 (Matt Pocock) |  |
| `anthropic-claude-code-best-practices.md` | [anthropic-claude-code-best-practices.md](https://code.claude.com/docs/en/best-practices) |  |
| `anthropic-claude-prompting-best-practices.md` | [anthropic-claude-prompting-best-practices.md](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) |  |
| `anthropic-context-engineering.md` | [anthropic-context-engineering.md](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) |  |
| `anthropic-frontend-design-skill.md` | [anthropic-frontend-design-skill.md](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md) |  |
| `bun-in-rust-zig-port-writeup.md` | [bun-in-rust-zig-port-writeup.md](https://bun.com/blog/bun-in-rust) |  |
| `deepseek-harness` | [deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness) | MIT; citation only at commit `99f6f02`; ingested → codebase-docs (2026-08-18). |
| `fission-ai-openspec-readme.md` | [fission-ai-openspec-readme.md](https://github.com/Fission-AI/OpenSpec/) |  |
| `google-boonstra-prompt-engineering-v7.pdf` | google-boonstra-prompt-engineering-v7.pdf | Lee Boonstra, *Prompt Engineering* whitepaper v7 (Google, March 2025). Source URL unrecorded. |
| `handoff-skills-upstream` | [mattpocock/skills](https://github.com/mattpocock/skills) + [orzilca/agent-handoff-skills](https://github.com/orzilca/agent-handoff-skills) + [djhyes/context-handoff](https://github.com/djhyes/context-handoff) + [status203/handoff-skill](https://github.com/status203/handoff-skill) | The first three are MIT and vendored verbatim at commits `0ab1b63`, `a6233e0`, `a350295`. `status203/handoff-skill` (`@c833815`) **declares no license** and is cited only, per the `unslop-cursor` precedent. [Lutren/agent-handoff-protocol](https://github.com/Lutren/agent-handoff-protocol) (MIT) read and deliberately not used. Ingested → handoff (2026-08-21). |
| `google-modern-web-guidance` | [GoogleChrome/modern-web-guidance-src](https://github.com/GoogleChrome/modern-web-guidance-src) |  |
| `project-b-seo-agents` | The user's own prior work on project B | Not third-party. |
| `iso-24495-iplf` | [IPLF ISO standard](https://www.iplfederation.org/iso-standard/) + [ISO 24495-1 catalog](https://www.iso.org/standard/78907.html) | Citation only; no ISO text. Ingested → plain-language (2026-08-18). |
| `kepano-obsidian-skills` | [kepano/obsidian-skills](https://github.com/kepano/obsidian-skills) | MIT; immutable snapshot at commit `a1dc48e68138490d522c04cbf5822214c6eb1202`; only `obsidian-markdown`, `obsidian-bases`, and `json-canvas` were adapted/deployed; `obsidian-cli` and `defuddle` remain evidence-only. |
| `karpathy-llm-wiki.md` | [karpathy-llm-wiki.md](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) |  |
| `long-run-test-and-gate-lessons.md` | Internal validation records from a browser-extension project | Sanitized summary of failure and recovery observations, 2026-12-09; ingested into the kernel and gate-related concepts. |
| `mattpocockai-engineer-workshop-2026-project.md` | [mattpocockai-engineer-workshop-2026-project.md](https://github.com/mattpocock/ai-engineer-workshop-2026-project/tree/main) |  |
| `mattpocockskills Skills for Real Engineers. Straight from my .claude directory..md` | [mattpocockskills Skills for Real Engineers. Straight from my .claude directory..md](https://github.com/mattpocock/skills) |  |
| `obra-superpowers` | [obra/superpowers](https://github.com/obra/superpowers) | MIT (Jesse Vincent). Snapshot was at commit 6fd4507. |
| `openai-codex-prompting-guide.md` | [openai-codex-prompting-guide.md](https://developers.openai.com/cookbook/examples/gpt-5/codex_prompting_guide) |  |
| `openai-gpt-5-2-prompting-guide.md` | [openai-gpt-5-2-prompting-guide.md](https://cookbook.openai.com/examples/gpt-5/gpt-5-2_prompting_guide) |  |
| `openai-gpt-5-4-frontend-design.md` | [openai-gpt-5-4-frontend-design.md](https://developers.openai.com/blog/designing-delightful-frontends-with-gpt-5-4) |  |
| `openai-gpt-5-frontend-cookbook.md` | [openai-gpt-5-frontend-cookbook.md](https://developers.openai.com/cookbook/examples/gpt-5/gpt-5_frontend) |  |
| `ponytail-upstream` | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | MIT; immutable snapshot at commit `2ed6c52c9d7e5e56942508591085fd45dea277d3`. Only the primary `ponytail` skill was adapted (→ `minimal-solution-ladder`); the five companion skills are evidence-only and the plugin/hook/MCP distribution machinery was not captured. |
| `pocock-engineering-extensions` | [mattpocock/skills](https://github.com/mattpocock/skills) | MIT as of `5863806`; snapshot taken from `main` on 2026-06-21. [`LICENSE`](https://github.com/mattpocock/skills/blob/5863806dd4e15c63174bee4e7515a4256792ecfa/LICENSE) at `5863806` reads "MIT License … Copyright (c) 2026 Matt Pocock" (corrected 2026-11-19; earlier rows said no licence). |
| `pocock-retro-upstream` | [mattpocock/skills](https://github.com/mattpocock/skills) | MIT; `retro` and `writing-for-agents` vendored verbatim at `5863806`. Ingested → retro (2026-11-19). |
| `pocock-skills-upstream` | [mattpocock/skills](https://github.com/mattpocock/skills) | MIT as of `5863806`; snapshot taken from `main` on 2026-06-20. [`LICENSE`](https://github.com/mattpocock/skills/blob/5863806dd4e15c63174bee4e7515a4256792ecfa/LICENSE) at `5863806` reads "MIT License … Copyright (c) 2026 Matt Pocock" (corrected 2026-11-19; earlier rows said no licence). |
| `pocock-teach-skill-original.md` | pocock-teach-skill-original.md | Matt Pocock's original `teach` skill. Source URL unrecorded. |
| `seo-primary-sources` | Official SEO documentation (Google, web.dev, W3C WAI, OpenAI) | Per-claim map lives in `concepts/seo/body/CITATIONS.md`. |
| `skillsskillsproductivityteach at main.md` | [skillsskillsproductivityteach at main.md](https://github.com/mattpocock/skills/tree/main) |  |
| `tobiqmd mini cli search engine for your docs, knowledge bases, meeting notes, whatever. Tracking current sota approaches while being all local.md` | [tobiqmd mini cli search engine for your docs, knowledge bases, meeting notes, whatever. Tracking current sota approaches while being all local.md](https://github.com/tobi/qmd) |  |
| `typesafe-aiskills Agent skills for building with TypeSafe's System One API.md` | [typesafe-ai/skills](https://github.com/typesafe-ai/skills) | MIT README clipping; skill maintained upstream, installed globally rather than vendored (2026-09-24). The skill sends agents to live API docs. |
| `unclebob-quality-tools` | [unclebob/negative-test-experiment](https://github.com/unclebob/negative-test-experiment) + [Acceptance-Pipeline-Specification](https://github.com/unclebob/Acceptance-Pipeline-Specification) + the `crap4*`/`mutate4*`/`dry4*` tools + [swarm-forge](https://github.com/unclebob/swarm-forge) | **No open licence** (`Copyright (c) Robert C. Martin. All rights reserved.`); read via API/raw 2026-08-20, nothing cloned or vendored. Ingested → two rules, not a concept (2026-08-20): “complexity scores are not a quality bar” in code-review, which inverts the CRAP threshold against the experiment's own grid, and “acceptance evidence must discriminate” in bc-drain-issues. A standalone `acceptance-mutation` concept was built and removed the same day as unusable here. SwarmForge role packs, the handoff daemon, and the Clean Code teaching repositories deliberately not filed. |
| `unslop-cursor` | [cursor/plugins `pstack/skills/unslop`](https://github.com/cursor/plugins/blob/main/pstack/skills/unslop/SKILL.md) | **No license declared** upstream (GitHub API `license: null`, 2026-08-19); clipping kept locally and gitignored, never redistributed. Ingested → unslop (2026-08-19), rebuilt against [Wikipedia:Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) (CC BY-SA), Dragonfly Editorial, the Economist 2026 corpus study (paywalled, reached via a third-party summary), and ACL Findings 2025. |
