---
name: bc-qmd
description: Search local Markdown knowledge bases (agent wikis, notes, project vaults) with qmd local hybrid search. Use when you need prior decisions, concepts, or notes — one query across all registered collections beats walking directory trees. Also covers who may run indexing and why project-local indexes are a trap.
---

# qmd — local hybrid search over Markdown knowledge bases

[qmd](https://github.com/tobi/qmd) is an on-device search engine (BM25 + vector embeddings + LLM
reranking, all local GGUF models). Run it in **global mode**: one index, with a collection per
knowledge base, searchable from **any** working directory.

Reach for it whenever the question is "has this been decided/ingested/tried before?" — prior ADRs,
rejected ideas, concepts, findings. Check availability with `qmd collection list` (is qmd
installed, and does a collection cover the corpus you need?). For a corpus small enough to read
whole, grep and a repo's own index files are still fine.

## Searching

- **Query shape: 2–4 meaningful content keywords, never the user's full question.** In a
  pre-registered 20-question benchmark (bc-wiki-maintain's retrieval benchmark), `qmd search`
  with full sentences missed 17/20 (Wilson 95% CI [0.64, 0.95]); the same questions as keywords
  missed 5/20 (CI [0.11, 0.47]). Short terms for `qmd query` are the same default, not a
  measured finding.
- Order: `qmd search "<terms>"` first (BM25 keyword only, fast, no LLM; right for inline lookups
  and exact identifiers). If it returns nothing relevant, or the concept may be worded
  differently in the corpus (a paraphrase, "have we decided this before?"), rerun once as
  `qmd query --no-rerank "<same short terms>"` before concluding there is no prior art. Full
  `qmd query` (hybrid + reranking) only when ranking quality matters; add `--intent "<what
  you're actually after>"` when terms are ambiguous. `qmd vsearch` — semantic only.
- Unscoped commands search all collections; scope with `-c <collection>` (repeatable).
- Latency (measured, ~1k docs, cold CLI): `search` ≈ 0.5s, `query --no-rerank` ≈ 20s, full
  `query` ≈ 55s (models reload per invocation). Pick the cheapest tier that answers: identifiers
  → `search`; exploring → `--no-rerank`; full `query` when ranking quality actually matters.
- Machine output: `--json`; threshold sweeps: `--all --files --min-score 0.3`.
- Retrieve: `qmd get "#<docid>"` (docids appear in results), `qmd get <path>:<from>:<count>` for
  line ranges, `qmd multi-get "<glob>"` for batches.
- Score guide: ≥0.8 highly relevant, 0.5–0.8 moderately; below that, treat as a lead, not an
  answer. Read the returned `Context:` line — seed collections with **authority labels** ("ADRs —
  binding unless superseded" vs "exploratory research — not authoritative"), so a hit tells you
  how much to trust it before you open it.

## Never create project-local indexes

Do not run `qmd init` inside a repo, even though upstream docs suggest it. A project-local
`.qmd/` **shadows the entire global registry** from anywhere inside that repo (verified v2.5.3) —
every global collection silently becomes unreachable there, and the local index can't travel
anyway (absolute paths, per-machine binary). If a repo's vault should be searchable, register it
as a global collection instead.

If you inherit a repo that already has one, `.qmd/` should be gitignored entirely: its
`index.yml` stores absolute paths, so committing it breaks every other machine.

## Who runs indexing

Searching is always safe. Index mutation has owners, and the pattern matters more than the exact
commands:

### Runtime health check for setup and refresh

Before any setup or refresh command that changes the index, run `qmd status` in the same
runtime context. Finding `qmd` on PATH is not a health check. If status fails, report its actual
diagnostic and do not change the index. If the diagnostic shows a native-module failure (for
example, SQLite cannot load), use only the original install method's supported rebuild or
reinstall, and only with existing authorization. Run `qmd status` again after repair; proceed
only if it succeeds. Other diagnostics do not authorize a native-module repair. An unattended
refresh reports the diagnostic and skips refresh without installing or repairing anything.

### Setup and refresh commands

- **Adding/changing collections or contexts:** keep the collection definitions in one
  version-controlled file and apply them with a single setup command. Never run ad-hoc
  `qmd collection add` outside that file, or machines drift apart and a query means something
  different depending on where you run it.
- **Freshness:** run `qmd update && qmd embed` on a schedule (a daily user timer works well). In
  an AFK pipeline, only the **driver** refreshes, once at preflight; workers are search-only.
  Concurrent re-embeds race for zero benefit, and a worker silently rebuilding the index can mask
  a broken corpus instead of parking the run.
- Never modify the index SQLite directly; everything goes through the CLI. First-time machine
  setup is `qmd pull && qmd embed` (~2GB one-time model download, Node ≥ 22).

> This workspace's own setup keeps `qmd-collections.yml` in a synced repo and applies it with a
> wrapper script, registering new projects by default at init. That is one
> implementation of the rule above, not a requirement.
