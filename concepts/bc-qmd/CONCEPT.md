---
test_kind: pressure
test_status: pass # 2026-12-10: shared and local registration dry runs PASS (tests/pressure-local-search-registration-2026-12-10.md)
tested: 2026-12-10
deployed: 2026-07-13
---
# Concept: qmd

Reference skill for [tobi/qmd](https://github.com/tobi/qmd), a fully local CLI search engine over markdown corpora (SQLite FTS5 BM25 + vector embeddings + LLM reranking via node-llama-cpp GGUF models). The skill teaches agents the **global-mode** architecture used here (one index, collections per knowledge base, searchable from any cwd), the search/retrieval command conventions, the indexing-authority rules (canon file + setup script own collections; timer/driver own freshness; workers search-only), and the context-tree-as-authority-map pattern.

## Requirements

- **Local registration without rollout (item 222).** One global index on one host with no shared registry needs no versioned rollout. Direct registration still requires a healthy runtime and live evidence that the collection, root and sample search are right. Shared registries retain the versioned setup. [Dry runs](tests/pressure-local-search-registration-2026-12-10.md).

`qmd` installed, plus at least one collection registered in the global index. This
workspace assumes global mode: one index, collections per knowledge base. Project-local
`.qmd/` directories are deliberately unsupported — they shadow the global registry.

## Why it exists

The bc-agent wiki pattern hands cold agents a growing markdown vault and tells them to read "relevant" ADRs/pages — which degrades into grep-and-hope as `decisions/`, `research/`, `findings/`, and `out-of-scope/` accumulate. qmd's hybrid search plus its per-path context descriptions give a fresh drain worker or triage agent the right three documents *pre-labeled with authority* instead of a directory listing. The same failure this guards against is on record: an agent once built a parallel PRD in `docs/` because it never found the vault's authoritative plan.

## Design decisions

- **CLI over MCP.** qmd ships an MCP server and a Claude Code plugin, but an MCP config helps exactly one harness. The CLI is the cross-vendor surface every agent (Claude Code, Pi, Grok, Codex) can use, matching this workspace's agent-agnostic posture; upstream's own README says CLI use works fine. MCP/HTTP-daemon integration can be layered per-harness later without changing this canon.
- **Driver-owns-indexing, adapted from upstream.** Upstream's `CLAUDE.md` says agents must never run indexing commands — right for a human's personal notes, wrong for an AFK pipeline where nobody is present to run `qmd update`. The adaptation keeps the rule's intent (no concurrent agent mutation of the index) while keeping the loop autonomous: the drain **driver** refreshes once at preflight; workers are search-only; interactive sessions may index with the user.
- **Contexts encode authority, not just topics.** The vault schema already defines what each directory means; seeding `qmd context add` entries with authority levels ("binding unless superseded" vs "exploratory") makes every search result self-describing for a cold agent. This is the highest-leverage use of qmd's headline feature.
- **Global mode only; project-local indexes banned (supersedes the 2026-07-13 morning `--qmd` per-repo design, user decision same day).** Verified against v2.5.3: a project-local `.qmd/` **shadows the entire global registry** from anywhere inside that repo, and its config stores absolute paths (per-machine, can't be committed) — so per-repo indexes create search blind spots while delivering none of the "travels with the repo" benefit. Drain worktrees live outside the main checkout, so workers could never see a gitignored `.qmd/` anyway; global collections are reachable from any cwd, including worktrees. The `bc-setup-project --qmd` scaffold flag and per-vault `references/qmd.md` page were removed in the same pass.
- **Synced canon + convergence script own the collection set.** The registry lives at `<owner-scripts>/config/qmd-collections.yml` (`~/`-based paths; contexts with authority labels; five initial collections: agents, wiki, music, scripts, project B); `<owner-scripts>/bin/setup/<qmd-setup-script>` idempotently converges each machine via the qmd CLI (ignore lists are YAML-only upstream, so those alone are patched into the machine registry), installs the daily `<qmd-refresh-job>.timer` where systemd exists, and is run by `qmd.pkg`'s `post_install`. Ad-hoc `qmd collection add` outside this shared canon is disallowed — machines would drift.
- **New vaults register by default (opt-out).** `bc-setup-project`'s close-out appends the new vault to the canon and runs `<qmd-setup-script>`, asking only whether the user wants the vault *excluded*. Chosen over opt-in because the realistic failure is a vault silently never joining the index. A visible-layout project (knowledge at the repository root, `.bc-agent/` for mechanics) registers two collections, because qmd skips every hidden path part (`reindexCollection`, v2.5.3), so a repository-rooted collection cannot index `.bc-agent/`; `bc-wiki-maintain`'s `wiki_lint.py --qmd-entry` prints them (2026-11-12).
- **Body describes the pattern, not one machine's commands (2026-08-03).** The skill body originally named this workspace's own wrapper scripts and collections file, which made it useless to anyone else and implied tooling they do not have. It now states the rule — shared collection definitions in one version-controlled file, applied by a single setup command, one owner for mutations — and marks the author's implementation as one example. The durable findings (project-local `.qmd/` shadowing, latency tiers, authority-labelled contexts) are the reusable part and stay stated plainly.
- **Keyword `qmd search` first, `qmd query --no-rerank` on a miss (2026-11-28).** The body used to call `qmd query` "the default" while `bc-wiki-maintain` forbade it for inline reads, so agents got opposite advice depending on which skill loaded. This skill now owns the rule: 2–4 content keywords, `qmd search` first; if it returns nothing relevant or the concept may be worded differently, rerun once as `qmd query --no-rerank` with the same short terms before concluding there is no prior art; full `qmd query` only when ranking quality matters. The fallback exists because the 2026-07-14 paraphrase round found ground truth only via `qmd query --no-rerank` while grep got 0 hits. The query-shape evidence is `bc-wiki-maintain`'s pre-registered benchmark, [`retrieval-results.md`](../bc-wiki-maintain/tests/retrieval-results.md): `qmd search` with full sentences missed 17/20, with keywords 5/20. It measured `qmd search` only, so it supports the keyword rule for `search`, not a ranking claim between the commands; `search` first rests on latency.
- **Runtime health is a prerequisite for index mutation (2026-12-10).** PATH only establishes that the executable exists. A native SQLite module can still fail to load, and that failure is not evidence of missing coverage. The same `qmd status` check protects collection setup, first-time index setup, and refresh. Keep repair tied to the original install method and existing authority; the unattended driver never repairs and delegates its check here.

- **Rollout success is per-host evidence (2026-12-10).** A host can have the current definitions without applying them, and successful setup can leave a wrong registry. Keep those checks separate. On qmd 2.5.3, collection list exposes names but not roots; collection show exposes the live root and pattern. `bc-setup-project` delegates this check and its close-out to `bc-qmd` rather than treating its lint summary as rollout evidence.

## Provenance

- [tobiqmd mini cli search engine for your docs, knowledge bases, meeting notes, whatever. Tracking current sota approaches while being all local.md](https://github.com/tobi/qmd) — web clipping of the upstream README (captured 2026-07-13), the primary source for commands, MCP details, architecture, and config schema.
- https://github.com/tobi/qmd — upstream repo; `CLAUDE.md` (agents-never-index rule, `qmd query` preference, no direct SQLite writes) and `CHANGELOG.md` (v2.6.3 current as of 2026-06-24; `qmd init` project-local indexes; `qmd skills list|get|path`) checked 2026-07-13.
- `concepts/bc-setup-project/` — the vault schema whose directory meanings seed the context tree; its close-out registers new vaults in the canon by default.
- `concepts/bc-pipeline-to-done/` and `concepts/bc-triage/` — the consuming pipeline concepts whose retrieval steps this skill backs.
- [0.14.0 release comparison](../../docs/research/2026-12-10-release-audit-0.14.0.md) — identified the per-host verification gap and the need for a portable runtime-health check after a Node upgrade left a runnable CLI with an unusable native module.
- `<owner-scripts>/config/qmd-collections.yml` + `<owner-scripts>/bin/setup/<qmd-setup-script>` + `<owner-scripts>/systemd/<qmd-refresh-job>.{service,timer}` — the synced canon, convergence script, and refresh timer implementing global mode (authored 2026-07-13).

## Tests

[Per-host rollout pressure test](tests/multi-host-rollout/scenario.md) — Terra low on a synthetic team Markdown repo, including scaffold absent-CLI and opt-out controls. [Results and evidence](tests/multi-host-rollout/results-2026-12-10.md).

[Runtime health pressure test](tests/runtime-health/scenario.md) — collection setup and pipeline refresh tested on Terra low in a synthetic Markdown repo. Both blind entry points mutated after the preflight was skipped or failed; the guarded entry points held. See [results and evidence](tests/runtime-health/results-2026-12-10.md).

`tests/accuracy-check.md` — verify commands/flags against a live qmd install. **Run 2026-07-13 on Arch (qmd 2.5.3): PASS**; surfaced the absolute-collection-paths finding that fed the global-mode decision.

`tests/grep-baseline-comparison.md` — A/B against a grep-only cold agent. **Run 2026-07-14: PASS.** Keyword-friendly questions are a tie (grep is equally fast/cheap/correct); paraphrase questions with zero keyword overlap are grep-unanswerable (0 hits) while `qmd query --no-rerank` hit ground truth first attempt. Also validated that a cold agent picks the correct latency tier from the skill text alone. Grounds the skill's "when to reach for it" line empirically. The 2026-11-28 wording change (`search` first, `--no-rerank` fallback) was re-run on 2026-11-28 with `anthropic/claude-haiku-5-5` (thinking low), an owner-approved substitute for Terra: **PASS**. Both clean with-change runs started with keyword `search` and reran as `query --no-rerank`, then reported the claim mechanism in 41–44s. Both old-body runs used full `qmd query`, taking 167s in one and timing out in the other. Details in [`grep-baseline-results-2026-11-28.md`](tests/grep-baseline-results-2026-11-28.md).
Accuracy check of the 2026-11-28 figures against the benchmark (scope: `qmd search` only): appended to `tests/accuracy-check.md`, PASS.

## Deploy targets

- Deployed 2026-07-13 via `scripts/deploy-local-skills.py`: relative symlinks at `~/.agents/skills/bc-qmd` (shared bus: Pi, Composer, Grok, Codex), `~/.pi/agent/skills/bc-qmd`, and `~/.claude/skills/bc-qmd`, all resolving to `body/` (verified; Claude Code advertised the skill immediately).
- Other harnesses: manual bootstrap per `../../docs/guides/harnesses.md`.
