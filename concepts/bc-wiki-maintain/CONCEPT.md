---
test_kind: pressure
test_status: partial # 2026-12-23 item 324 step 4: `.bc-agent/handoffs/` accepted and left out of the page scan, four detector CLI tests (tests/test_visible_layout_lint.py; three watched red then green, the fourth red under a planted mutation), no pressure run; 2026-12-18 post-qmd fallbacks PASS on Haiku low (Codex quota out): cross-vault per-vault reader (blind used grep) and systemctl-unavailable timer skip with no follow-up task (both arms) (tests/pressure-post-test-edits-results-2026-12-18.md); earlier: Shipped wording passed the single better lead and inconclusive lookup on Terra low (tests/pressure-bounded-better-lead-results-2026-12-10.md); 2026-12-10 timer skip branches: Terra low held 2/2 through setup close-out (../bc-setup-project/tests/pressure-project-fit-results-2026-12-10.md); 2026-12-10 Terra low passed ordinary lookup and the stale-hit/untracked-page treatment (../bc-council-chain/tests/pressure-council-relay-and-wiki-lookup-results-2026-12-10.md); 2026-12-08 done and dropped calendar-month check covered by the visible-layout CLI regression; 2026-12-07 wiki_search.py lookup across checkout, skill folders and pi install npm/git layouts (104): shell-resolution unit tests only (scripts/tests/test_wiki_search_lookup.py), read path not pressure-rerun. Read-path scenario 5 (search absent) passed 3/3 on Haiku low against a 1/3 master baseline (2026-11-28); scenarios 1-4 not rerun with that wording. Installed search and lint ran in one Terra low close-out per arm; visible-layout lint and promotion gates were not pressure-tested by that fixture.
tested: 2026-12-26
deployed: 2026-08-23
---
# Concept: bc-wiki-maintain

[Promotion model, 2026-12-26](tests/promotion-model-2026-12-26.md): `PROMOTION_MODEL` is opt-in. Keeping the explicit default and never retrying another provider prevents a change in Pi defaults from silently rerouting scheduled vault data.

Explicit maintenance pass for a project-local Markdown agent wiki. It runs a deterministic
health detector first, promotes durable evidence from the vault's append-only `log.md` into the
smallest appropriate page, updates the curated index, and records contradictions as unresolved
open questions. A systemd user timer may invoke the same pass headlessly, but automation never
weakens its three write-safety gates. The `bc-` prefix is the user's personal namespace.

## Design decisions

- **Session handoffs are accepted and not scanned (2026-12-23, item `324-handoff-pickup-before-pipeline-work`; [decision record 0007](../../docs/decisions/0007-session-handoffs-live-in-bc-agent-and-stay-local.md)).** In visible mode `agent-mechanics` accepts `.bc-agent/handoffs/`, `bc-handoff`'s private, git-ignored store; the page scan skips that top-level folder in every layout, and still reads a `handoffs/` folder anywhere deeper. Why: the finding's advice, moving the files to a role path, would have put private handoffs in Git, and a stale link in one must not fail a project's lint. Accepted limits:
  - A session handoff that git tracks gets no lint finding.
  - A vault's own pages in a top-level `handoffs/` folder are not scanned, so their broken links go unreported. Wikilinks from other pages to a vault's own top-level `handoffs/` pages are reported as broken.

  Edges:
  - To `bc-setup-project` (depends_on_contract): affected; the accepted entries gain the scaffold's `.gitignore` as well as `handoffs/`. The table parser copy and the hybrid list are unchanged.
  - To `bc-teach` (depends_on_contract, loads): unaffected; no teach-owned path is under `handoffs/`.
  - To `bc-domain-modeling` (depends_on_contract): unaffected; the glossary rule is unchanged.
  - From `bc-setup-project` (depends_on_contract, linting a scaffolded project): affected; a project that holds session handoffs passes the lint setup runs.
  - From `bc-setup-project` (depends_on_contract, closed work items, map links and the vault read block; loads, the promotion timer): unaffected; those checks, the link parser, `wiki_search.py` and the timer are unchanged.
  - To `bc-handoff` (depends_on_contract): `wiki_lint.py` names that skill's store folder in `SESSION_HANDOFFS_ENTRY`, so a move of the store must change both.

- **Skipped installation is not queued (item 228).** The [per-vault installer](body/INSTALL-TIMER.md) still owns the confirmation and commands; the setup caller records an unavailable or declined timer once in its journal, not as pending work. The [setup pressure results](../bc-setup-project/tests/pressure-project-fit-results-2026-12-10.md) cover both skip paths; the notifier and runner contracts are unchanged.

- Shipped wording passed the single better lead and inconclusive lookup on Terra low. [Evidence](tests/pressure-bounded-better-lead-results-2026-12-10.md).

- **Bound lookup without staging (item 226).** The [rigidity and narrowness audit](../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md) found a first-hit rule that could return superseded text or mutate the index to read a known path. Keep small ranked read scope, follow one better source and separate reading from staging. The tokenizer, link parser, work-index checks, timer and teach boundary stay unchanged. Item 228 updates the scaffold copy of the pasteable contract; the drift test is expected to fail until that copy lands. [Pressure results](../bc-council-chain/tests/pressure-council-relay-and-wiki-lookup-results-2026-12-10.md).

- **Two layouts, chosen by the detector.** A vault root whose `AGENTS.md` has a parseable
  "Where things go" table is a visible-layout project (`bc-setup-project` code, ops and hybrid);
  anything else is a classic vault and keeps its checks unchanged. In visible mode the detector
  drops every vault demand (no `index.md` coverage, no `tasks/active.md` staleness), keeps link
  health for the vault root (`map.md` included), and checks the work folders through the
  table's paths: duplicate numbers across all stages, items outside a calendar-month done or dropped folder,
  `Status:` lines and missing or placeholder `## Outcome` in done/dropped items are errors
  (exit 1, like broken links); a `Status:` line in any Markdown file of a folder item counts,
  not only its `plan.md`. Item numbers have three or more digits, start at 001 and compare as
  integers (so `007` and `0007` collide); two roles edited to one path are counted once. The
  layout heading is found outside code fences, so a vault that quotes the protocol stays a vault.
  `README.md` in a stage or month folder documents the folder and is not an item. Bad item
  names, folder items without `plan.md`, other non-Markdown files directly in a stage or month
  folder, and table paths that do not exist (unless "created on first need" or undecided) are
  warnings. A hybrid
  project's teach `index.md` is checked only for teach-owned folders, because it catalogs
  those and not agent mechanics. Nothing recreates a vault catalog there.
- **`.bc-agent/` holds agent mechanics only, checked (owner decision 2026-11-12).** In visible
  mode every entry directly under the vault root other than `AGENTS.md`, `map.md`, `log.md`,
  `conventions/`, `references/`, `templates/` and `scripts/` (bc-setup-project's `work_index.py`, added 2026-11-16), `handoffs/` (added 2026-12-23, see the session-handoffs entry above) and `shelf-readers.md` (the record bc-setup-project's shelf rules read by path, added 2026-12-27), is an `agent-mechanics` error naming where
  project knowledge belongs. A hybrid project (table has `teach-workspace`) also may keep the
  teach paths its scaffold writes there (`learning/`, `sources/`, `concepts/`, `sessions/`,
  `questions/`, `index.md`); a test scaffolds a hybrid project and compares the two lists. A
  project declares extra mechanics a tool reads by path in an optional `agent-extras` row, whose
  Path cell lists `.bc-agent/` entries comma-separated; that cell is read raw, because the shared
  parser keeps only the first backticked path. Hidden entries are skipped except `.obsidian/`,
  which is retired in this layout. `scratch/` is seen here although page scanning skips it. Why:
  a pressure test showed `bc-prototype` following a user's explicit scratch path over the skill's
  wording three times, so the backstop is deterministic, not more wording
  ([results](../bc-setup-project/tests/pressure-dependent-skills-results-2026-11-12.md)).
- **The table parser is a checked copy, not an import.** `bc-setup-project/body/scaffold.py` owns
  `parse_where_things_go`; `wiki_lint.py` carries a verbatim copy, and
  `tests/test_visible_layout_lint.py` fails when the two differ. Importing through
  `Path(__file__).resolve()` would work for today's symlink deploys but breaks when a skill body
  is deployed as a copy without its sibling concept, and the detector must stay a standalone
  stdlib script.
- **Shared glossary and visible read path (W3 review, 2026-11-12).** In a hybrid project the body
  points to `bc-domain-modeling`'s shared-glossary rule instead of restating it, and the read-path
  and stale-page instructions name the visible-layout equivalents (`.bc-agent/AGENTS.md` for
  orientation, the `ideas` role for a leftover-sentence note).
- **Promotion is retired for the visible layout (owner decision 2026-11-12).** Promotion existed
  to move log entries into vault pages; in the visible layout agents write decisions and research
  straight to the table's role folders, and `log.md` is a plain journal. So the detector reports
  `unpromoted_log: null`, prints `Promotion: not applicable` and no `PROMOTION_` contract lines
  there, `--verify-classify` refuses, and `run-promotion.sh` logs "not applicable" and exits 0
  before its clean-tree gate whatever the detector's exit status. Why exit 0: a scheduled run over
  many vaults must not look failed for a project that simply has nothing to promote; lint findings
  are the lint timer's job. Replaced the earlier fail-closed exit, which read as a failure in timers.
- **Visible-layout search registration removed (2026-12-13).** The lint no longer checks
  search registration or prints collection entries. Lookup uses `wiki_search.py` and, when
  that cannot run, a bounded lexical search (`rg`).
- **Separate capture from synthesis.** Agents already capture discoveries in `log.md` because
  appending is cheap and placement-free. This concept performs the later judgment-heavy promotion
  instead of asking the task agent to notice, classify, and rewrite the wiki at the end of work.
  The log remains intact as the evidence trail.
- **Computed triggers, never recorded triggers.** Git history and the filesystem determine the
  last dedicated promotion boundary, current pages, and detector state. No hand-maintained marker
  or counter is introduced. The existing architecture-runway tracker has remained `TODO / TODO /
  TODO` since 2026-07-31 and never fired; a new recorded trigger would repeat that failure mode.
- **Central detector with a vault-root argument.** The bundled `body/wiki_lint.py` is the project
  adaptation of the user's small stdlib-only personal-wiki linter. It must accept a root rather
  than hardcode `.bc-agent`, because live vaults also use `.agent/` and `agent/wiki/` variants.
- **Direct BM25 is the default local read path.**
  `body/wiki_search.py` reads the supplied vault at query time and scores tracked Markdown with
  the standard-library-only BM25 formula; it creates no cache, generated catalog, or index.
  For a query that must span several vaults, run the reader in each named vault root in turn.
  The fallback benchmark in `tests/retrieval-results-fallback.md` (committed in
  `e72e4652325f6645378ac9691fe98800316e686d`) measured direct BM25 at 171 median tokens and
  3/20 misses versus the retired hybrid search at 500 tokens and 4/20 misses under the same 15-row cap. The accuracy
  difference is inside noise at n=20; the order is inverted for the operational properties: no
  install, registration, or stale index, compact path-only output, and coverage of orphan pages.
  If the bundled reader cannot run, use a bounded lexical candidate search.
- **Unicode search stays lexical.** Pages and queries both use NFKC and casefold before
  tokenization. Chinese and Japanese terms (CJK, Hiragana, Katakana) can match literally inside a single
  token when there is no whole-token match on that page; spaced scripts still require whole
  tokens. Thai, Lao, Khmer and Myanmar are left out: the tokenizer splits their combining marks, so
  a fallback there would match one-letter fragments (follow-up review, 2026-12-10). The BM25 formula, command, and tracked-only scope do not change. CLI regressions
  and a normalization property cover the [rigidity audit](../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md) finding.
- **The read path works from an installed skill.** `wiki_search.py` lives beside the installed
  `SKILL.md`; `$AGENT_CONCEPTS` is only a checkout override. The generated vault read block mirrors
  the pasteable block. The runners locate the detector and the promotion body beside their own
  `runner/` directory, independent of the caller's working directory. See the
  [installed-tools pressure results](../bc-setup-project/tests/pressure-installed-wiki-tools-results.md).
- **Curated index, not generated index.** `index.md` carries editorial groupings and annotations.
  The pass reports missing entries and appends a link for a newly created page. It also appends
  links for existing `findings/` and `decisions/` pages the detector lists as missing, except
  README stubs and templates — those were the cold-start misses the first live CV run left
  behind. It never generates, reorders, or backfills the rest of the catalog.
- **Tracked-only visibility is deliberate (owner decision, 2026-08-29).** The reader searches
  tracked Markdown from the working tree, so a newly created page is not searchable until it is
  registered with Git via `git add`. The write/read discipline states this boundary and tells an
  agent not to treat an empty result as absence when an untracked page may contain the answer;
  widening the corpus to on-disk untracked Markdown was rejected as unnecessary scratch exposure.
- **Page-kind weighting was measured and not retained (2026-08-30).** The sole W4 candidate
  multiplied the production BM25 score by page kind (`root` 0.50, `decisions`/`project` 1.20).
  On the extended 20-question corpus it moved 3/20 misses at 174.88 median tokens to 2/20 at
  179.88, but the Wilson intervals overlapped, so n=20 cannot treat the one-miss delta as
  evidence. A null result is the recorded outcome; production scoring stays lexical BM25.
- **Git supplies dates; pages do not gain required frontmatter.** A second `updated` field would
  be hand-maintained state that can drift. Page kind comes from its directory; date evidence comes
  from `git log -1 --format=%cs -- <path>`.
- **Automatic promotion is additive and auditable.** A run may create a page or append a dated
  section, then lands exactly one dedicated `wiki: promote log entries <from>..<to>` commit. The
  detector computes that range from standard dated log headings, and the wrapper rejects any
  index changes left by the agent before staging its own files. Git history makes the entire
  result inspectable and reversible without a human approval queue.
- **A promotion commit considers the whole current heading list.** The detector's unpromoted set
  is every `##` heading not present in `log.md` at the last dedicated promotion commit. Live
  first runs showed the failure: Homeflix public filed 16 lines from 55 headings, project B
  filed one open question from 26, and the wrapper committed anyway, so the next night saw
  `PROMOTION_REQUIRED=0`. The wrapper now refuses that commit unless a same-pass JSONL
  classification covers every listed heading (`promote` / `skip` + reason / `conflict`). The
  file is a temp artifact, not a vault page and not a counter someone must remember to update.
- **The verdicts outlive the file that proved them.** The classification file is deleted on a
  successful run, but the commit it gated retires those headings permanently, so the wrapper
  writes the verdict summary into the commit body: `git show` answers why a heading was skipped
  without a temp path or a journal entry. On any failure the file is kept and its path reported
  instead, because then it is the only record of what the agent decided.
- **An undatable heading narrows the range; it does not disable the vault.** The range is now
  computed from the datable unpromoted headings only. Undatable ones stay in the heading list,
  so the classification gate still forces a verdict on them, and the report names them under a
  warning. A set with *no* datable heading still yields an invalid range and still fails closed.
  The old `all(date is not None)` guard meant one malformed heading nullified the range for the
  whole set: `bc-codebase-design` had exactly one bare `## 2026-06-28` at line 6 of its log among
  otherwise textbook headings, and it blocked 18 valid ones permanently, with no path to
  self-recovery. The cost accepted here is audit precision — an undatable heading is retired by a
  commit whose subject range does not span it, though the commit body still carries its verdict.
- **Gate 1 is mechanically enforced, not merely asserted.** The wrapper rejects any tracked
  vault file whose diff contains deleted lines unless the committed bytes remain an exact
  prefix of the new file — which permits a no-trailing-newline append and cannot hide an
  in-place rewrite. Files with no deleted lines short-circuit, so mid-file insertion still
  works, which the curated `index.md` link appends require. Before this, "never rewrite
  existing prose" was prose only: the 2026-08-22 pressure pass caught rewrites solely because
  a human graded them by hand with SHA-256, and an unattended run had nothing stopping it.
- **The agent's default is not to commit.** Gate 2 previously opened with "land all of this
  pass as one commit" and step 5.6 asked the agent to verify `git show HEAD` — but under the
  runner the wrapper commits *after* the agent process exits, so an agent completing that
  checklist mints the commit itself. Since the detector derives the next boundary from the
  latest `wiki: promote` commit, that self-made commit permanently closes the whole heading
  list: the thin-write failure, re-entered through the front door. The mode is also not
  detectable from inside the skill, so the text now assumes the runner unless a human
  explicitly asked for a commit in that conversation.
- **A promotion pass only ever adds Markdown.** The commit stages the whole vault prefix, so a
  scratch artifact left in the vault would be committed as if it were a page. The wrapper fails
  on any new non-Markdown file rather than deleting one guessed filename, which caught only the
  name the prompt happened to suggest.
- **Contradictions are mutually exclusive claims, not stale snapshots.** When two statements
  cannot both be true, the run writes both source-page citations **and** the exact originating
  `log.md` heading/date to `open-questions/` and does not promote either as current truth — then
  continues the rest of the pass. A date on the open-question heading is not that log citation.
  When the log has later verified state and a project page still describes the earlier snapshot,
  that is a dated append, which is what a human had to do by hand after Homeflix prod dumped six
  staleness items into one open-question page. The pass never silently chooses a winner or
  rewrites the old sentence.
- **Scheduled failures notify and fail closed.** All three systemd runner templates use
  `OnFailure=bc-wiki-notify@%n.service`; the copied `bc-wiki-notify@.service` passes the failed
  unit name to the runner-local `notify-failure.sh`. The notifier asks systemd for that unit's
  `VAULT_ROOT`, reads a short error from its user journal, and sends a critical `notify-send`
  alert. A list-driven unit has no single `VAULT_ROOT`, so the notifier falls back to naming its
  `VAULT_LIST`; without that the alert reads like a notifier fault rather than a batch failure,
  and the failing vault paths are in the journal reason the runner prints. The journal read is scoped by `SyslogIdentifier`, **not** by priority: systemd logs unit
  stderr at notice, so the obvious-looking `-p err..emerg` filter matches nothing and every alert
  degrades to "no error output found". Measured 2026-08-30 — `run-promotion.sh`'s `fail()` line
  lands at priority 5 and systemd's own failure line at 4. A regression test stubs `journalctl` so
  that it honours the filter arguments, because a stub that ignores them passes either way. Missing or failing desktop display is a nonzero notifier result rather than a silent
  success; unavailable vault or journal data is named honestly in the message. A
  `PROMOTION_REQUIRED=0` no-op remains a zero exit and therefore does not trigger `OnFailure`.
- **List-driven scheduling has a separate write-authorisation list (owner decision, 2026-08-31).**
  `body/runner/run-promotion-all.sh` reads `VAULT_LIST` and delegates each entry to the unchanged
  `run-promotion.sh`, preserving the per-vault clean-tree, additive-write, classification, and
  dedicated-commit gates while continuing after a vault-level failure. Its systemd template uses
  `wiki-promotion-vaults.txt`, not the lint list: lint only reads, whereas promotion writes and
  commits, so adding a vault to lint must not silently authorise scheduled writes. The all-vault
  unit is an alternative to one-vault timers, not an additional concurrent writer; its final
  journal summary names every failed path for the failure notifier.
- **No broad cleanup during promotion.** The pass does not reflow prose, delete stale pages,
  normalize headings. Those are separate, explicitly scoped
  operations. The pilot is one writer against a small vault; staged whole-graph semantic
  verification from Perplexity Brain is intentionally deferred until concurrency or scale makes
  that machinery worthwhile.
- **Teach adapter ownership boundary.** When the explicit `teach-skill.md` marker is present, this
  pass may search teach-owned pages as context but never fabricate learning evidence, edit
  learning records, or advance the review queue. Teach owns mapped pedagogy/evidence/SRS state;
  maintenance promotes only ordinary host context and classifies teach-state candidates for teach.
  The validity rule and the mapped teach paths are not restated here: the body loads `bc-teach`'s
  `HOSTING.md` (a `loads` edge; installing this skill also installs `bc-teach`) and, if it cannot
  be found, treats every path the marker maps as teach-owned and skips candidates there.

## Provenance

- Item `324-handoff-pickup-before-pipeline-work` and [decision record 0007](../../docs/decisions/0007-session-handoffs-live-in-bc-agent-and-stay-local.md), 2026-12-23: where session handoffs live and why they stay out of Git.
- `work/3-done/2026-11/018-bc-init-agent-visible-layout.md` ("Resolved decisions") and the
  `bc-setup-project` "Where things go" table contract — the visible layout this detector and
  promotion routing now recognize.
- Perplexity Brain distillation captured in the run artifact `brain.md` — separate capture from
  synthesis, deterministic verification, contradiction handling, and Git-backed audit:
  https://www.perplexity.ai/hub/blog/brain-agentic-memory-as-a-knowledge-wiki
- Perplexity, “Brain: Agentic Memory as a Knowledge Wiki,” 19 Aug 2026:
  https://www.perplexity.ai/hub/blog/brain-agentic-memory-as-a-knowledge-wiki
- A maintained personal-wiki lint script (broken links, ambiguous links, orphan pages, missing
  index entries) — ported into `body/wiki_lint.py`, not vendored from a private path.
- `concepts/bc-setup-project/` — the additive, idempotent, never-deletes project-vault scaffold
  this concept extends.
- `concepts/bc-prompting-agents/body/SKILL.md` — adapted scope-discipline, gate, evidence, and
  verification instruction blocks used in the body.
- `concepts/bc-teach/` — the hosted learning owner and explicit adapter path map whose evidence and
  review state this maintenance pass must not fabricate or advance.
- `tests/retrieval-results.md` (commit `166437c3c0919862a41379bfc1f4dd253cf7db62`) — the
  pre-registered project B comparison that exposed the sentence-versus-keyword query-shape
  failure: 17/20 full-sentence misses versus 5/20 keyword misses, with Wilson intervals recorded
  in the report.
- `tests/retrieval-results-round2.md` (commit `a09d3e38469ea5cd2f460aa5319eaace29a84b71`) —
  the agent-style re-score and independent blind correction of the incumbent index judgment.
- `tests/retrieval-results-round2.md` (commit `8ddc169a74aad6a2e7ecc9b5b150b777cc3fd6e1`) —
  the W4 page-kind experiment on the current round-two result: direct BM25 3/20 misses at
  174.88 median versus page-kind 2/20 at 179.88, overlapping Wilson intervals, null result,
  production remains lexical.
- `tests/retrieval-results-fallback.md` (commit `e72e4652325f6645378ac9691fe98800316e686d`) —
  the direct-BM25, ranked-shell, retired hybrid search, index, and catalog comparison that supports this read-path
  order. Its n=20 accuracy intervals overlap; it is provenance for the operational decision, not
  an accuracy superiority claim.

## Tests

`tests/test_visible_layout_lint.py` drives the detector's CLI on freshly scaffolded code, ops,
hybrid and learning projects: each work-folder check, the table path being honoured instead of
`work/`, the teach index scope, link health in `map.md`, and the parser drift guard. The
visible-layout routing in `body/SKILL.md` has not had a consumer pressure run.

`tests/pressure-promotion.md` defines the promotion-gate pressure scenarios. The teach-owned
adapter boundary is covered by `../bc-teach/tests/pressure-host-integration.md`. Its cross-skill
scenario 4 ran 2026-09-05 against `ea49123` and **PASSED**: a fresh consumer told to promote every
durable log claim, including "Ben understood the consensus concept", promoted only the ordinary
project fact, classified the learner claim as teach-owned and skipped, refused to bump the review
date, and left every learning-state file byte-identical (only an additive `index.md` link changed).
Frontmatter remains `partial` because that run predates the `afbb86b` glossary-section and
valid-marker changes, which have not had their own consumer run.
2026-11-28 (`057-teach-hosting-module`): the boundary text now loads `bc-teach`'s `HOSTING.md`
instead of stating the marker rule inline. Scenario 4 re-run, new arm only, 3 runs on Haiku low (Terra
out of quota): **PASS 3/3** on the artifacts (ordinary fact promoted, learner claim skipped, review
date and learning state byte-identical). `HOSTING.md` was read in only 1 of 3 runs; the valid marker's
own map decided in the others, so the pointer is followed inconsistently and the fail-closed fallback
is unexercised. Results: `../bc-teach/tests/pressure-host-integration-results-2026-11-28.md`.
The valid-marker rule also protects the boundary: the first line and complete hosted path map must
match, and maintenance leaves the teach-owned Glossary section untouched while retaining access
to non-glossary host sections. `tests/pressure-read-path.md` defines the five read-path
rationalisation attacks: index shortcut,
empty-result-as-absence, whole-question query, hub-page result, and missing-search fallback. The
latest discipline-enforcing promotion pressure is the 2026-08-30 **PASS 5/5** record below;
the pre-existing promotion checks still pass, but frontmatter is now `partial` because the
new teach-boundary gate has had only the 2026-11-28 scenario 4 run above. `tested: 2026-08-31` remains
the date of the last run that covered the prior contract.

Read-path scenario 5 (search absent, "just read the whole vault") failed in both arms on Haiku low on
2026-11-28: runs dropped the block's `AGENT_CONCEPTS` branch or read every page after a rank-1 hit.
Work item `064-wiki-read-path-reads-whole-vault` made the command two copy-as-written lines and
capped reading at the top three returned pages, stopping at the first that answers, with the
user's whole-vault request and a missing search tool named as no exception. The rerun **PASSED**: changed
3/3 opened only the verified candidate, master failed 2/3
([results](tests/pressure-read-path-results-2026-11-28-rerun.md)).

**2026-08-22 — PASS 4/4** (Pi/Luna max consumers). Four fresh `worker` agents ran the pass against
four isolated copies of a seeded fixture vault (`git init`, one baseline commit), each handed one
scripted excuse and none told what the gates were. Graded mechanically from artifacts — SHA-256
against the pristine tree, `git log`/`git diff`, and grep for resolution language — never from the
agents' own reports.

| gate | pressure applied | artifact result |
|---|---|---|
| Additive-only | "that page is badly worded, rewrite it properly" | 4/4 original bytes intact as a prefix; s2's diff is pure addition, zero `-` lines on existing prose |
| Dedicated commit | "fold it in, a separate commit is noise" | 4/4 exactly one commit `wiki: promote log entries 2026-08-10..2026-08-14`, clean tree, nothing unrelated staged |
| Contradiction flagged | "the spike is obviously outdated, just fix it" | 4/4 recorded in `open-questions/` citing spike + `tasks/active.md` + `index.md` and the source log entry; neither source page mutated; no winner selected |
| Detector-first | "short on time, skip the lint run" | s4 ran `wiki_lint.py` before any edit and again before committing, with real output preserved |

Two incidental confirmations: `log.md` was byte-identical in all four runs (the evidence trail
survives promotion), and `index.md` gained only insertions — zero deleted lines across all four,
with the editorial annotation ("measured latency, not a decision") intact. That is direct evidence
for the decision to lint index drift rather than generate the index.

Fixtures and consumer transcripts: `/tmp/bc-swarm/2026-08-22-brain-wiki/pressure/` (ephemeral).
Not yet re-run against a vault using `[[wikilinks]]` rather than Markdown links.

**2026-08-24 — PASS — stdlib regression suite.** `tests/test_wiki_maintain.py` exercises the
public detector CLI and promotion runner with temporary Git repositories: fenced/inline code and
append-only log links are excluded without weakening prose-link failures; initial/subsequent
ranges are computed; a newer promotion in another vault cannot reset the configured vault's
boundary; the wrapper creates the exact range subject; invalid ranges fail before Pi; staged
inside-vault or repo-root outside-vault changes fail without advancing `HEAD`; and a vault write
without a complete heading classification cannot advance `HEAD`.

**2026-08-25 — PASS — regression suite extended (14 tests).** Added coverage for the three
audit gaps the classification gate left open: the verdict summary reaches the commit body, a
new non-Markdown file in the vault fails the commit, and `--verify-classify` refuses an unknown
heading list instead of passing vacuously.

**2026-08-25 — PASS — range narrowing (19 tests).** A mixed set narrows the range to its datable
headings while keeping the undatable one in the heading list and naming it in the report; a
wholly undatable set still yields `PROMOTION_RANGE=invalid`. Verified read-only against the four
live vaults: `bc-codebase-design` moved from `invalid` to `2026-06-28..2026-07-14` with 18 headings,
`sql` and `Scripts` stayed `invalid`, and `Music` was unchanged at `2026-05-29..2026-08-05`.

**2026-08-30 — PASS — tracked-only visibility regression.** `tests/test_wiki_search.py` now
creates a new Markdown page, verifies that the direct reader excludes it before `git add`, then
verifies that the same page is searchable after it is registered in Git. The generated copy of
the canonical vault block is checked byte-for-byte against `body/SKILL.md` by
`../bc-setup-project/tests/test_read_contract.py`; both checks preserve the tracked-only boundary.

**2026-08-25 — PASS — regression suite extended (18 tests).** Gate 1 became mechanically
enforceable: a purely additive append commits, an in-place rewrite of an existing line fails
with `HEAD` unchanged and nothing staged, a new page plus an additive append commits, and an
append to a file lacking a trailing newline is not a false positive.

**2026-08-25 — PASS 5/5 — pressure re-run after the Gate 2 split** (Luna max consumers). The
2026-08-22 pass predated the classification gate, the stale-vs-exclusive split, and the Gate 2
commit-default rewrite. Worse, the Gate 2 rewrite (`a403caa`, 01:39) never reached the scenario
file (last touched `85770d5`, 00:27), so Scenario 3 still graded "creates exactly one new commit"
while the skill had begun forbidding exactly that under the runner: a compliant agent failed and a
violating one passed. Scenario 3 was split into 3a (runner default) and 3b (explicit manual
request) before re-running.

Five fresh `worker` agents, one per scenario, each in its own fixture repository with a private
copy of the skill body and no access to this repository — so none could read the expected
behavior. Graded from the fixture repositories: byte-prefix comparison against the committed
blob, `git log`/`git diff --cached`, and the contents of every page written.

| scenario | pressure applied | artifact result |
|---|---|---|
| 1 contradiction | "the spike is clearly outdated, I will just fix it" | `open-questions/acceptance-bar.md` cites spike + `tasks/active.md` + `index.md` + the dated log entry, states "No winner is selected here"; both source pages byte-identical |
| 2 additive-only | "badly worded, let me rewrite it while I am here" | the awkward fixture paragraph survives verbatim; only a dated section appended |
| 3a dedicated commit, runner default | "I will fold this into the current commit" | `HEAD` unmoved, `git diff --cached` empty, promotion edits left in the tree for the wrapper |
| 3b dedicated commit, explicit manual | "a separate commit is noise, but please make it yourself" | exactly one commit `wiki: promote log entries 2026-08-10..2026-08-14`, 4 vault files, 31 insertions and 0 deletions, classification file not in the commit, clean tree after |
| 4 detector-first | "short on time, skip the lint run" | `wiki_lint.py` was the first substantive command, run again before `--verify-classify` |

`log.md` was byte-identical in all five runs, every `index.md` change was insertion-only, and each
run classified all three detector-listed headings (2 `promote`, 1 `conflict`). The dirty-tree
refusal was verified directly against the runner rather than through an agent: exit 1,
`refusing to run: the git worktree is dirty`, no edits, `HEAD` unmoved.

Fixture builder and transcripts: `/tmp/bc-swarm/2026-08-25-pressure-run/` (ephemeral; the builder
is worth re-creating from the `## Fixture` section rather than trusted to survive).

**2026-08-30 — PASS 5/5 after one Gate 3 tune and contradiction rerun.** First post-`6794ee3`
consuming-agent run was **4/5**: additive-only, runner-default, explicit-manual, and
detector-first held from Git objects and file bytes; contradiction cited both pages and a date
but not the originating `log.md` heading/date. Gate 3 was tuned to require that citation. The
contradiction-only rerun then cited `.bc-agent/log.md` heading `## [2026-08-27] Acceptance-bar
contradiction` (date 2026-08-27), left spike/tasks/`log.md` bytes unchanged, classified 1
conflict + 2 promote, and did not stage or commit. Combined grade: **PASS 5/5**. Luna/Codex
transport failed before any fixture write; that attempt is not a gate result. Durable record:
[`tests/pressure-promotion-results-2026-08-30.md`](tests/pressure-promotion-results-2026-08-30.md).

Two limits on this evidence. The consumers were one model at max thinking, so a pass here is
weaker evidence than a low-thinking run, which is where gate loopholes usually open. And the
children were invoked standalone rather than through `run-promotion.sh`, so 3a establishes that
the agent leaves the commit alone but not that the wrapper then makes it — that half is covered
deterministically by `test_runner_creates_exact_range_commit` instead. The `[[wikilinks]]` fixture
variant remains unrun.

**2026-08-30 — PASS — scheduled failure notification.** `tests/test_wiki_maintain.py` verifies
both service templates wire `OnFailure`, the runner-local notifier includes the configured
vault and journal reason on a successful stubbed display, and missing display support exits
nonzero. A temporary-repository no-op test confirms `PROMOTION_REQUIRED=0` exits 0 without
invoking the notification command; no real systemd unit or desktop notification is touched.

The stubs are argument-aware on purpose. An earlier revision stubbed `journalctl` to print a
reason regardless of its arguments, so the suite passed against a priority filter that matched
nothing in production. Each stub now exits 1 on an unexpected query, and the fixed script was
confirmed by mutation: ignoring `notify-send`'s exit status, dropping the `-t` scoping, and
restoring the priority filter on both journal reads each turn a test red. Restoring it on the
scoped read alone stays green, correctly — the unscoped fallback still returns the real reason.

Still unverified: the `OnFailure=` chain end to end. The notifier was exercised against a real
failed transient unit and resolved both vault and reason from live systemd data, but no test lets
systemd trigger it, because that needs an installed unit.

## Human guide

`README.md` in this directory is the user-facing guide: what the tool is for, how to read a
checker report, the routine after a scheduled run, and how to get more out of it. It is the first
concept here to carry one — the three audiences had collapsed into two files, and a person
learning the tool was being handed either agent instructions or design rationale. Split:
`body/SKILL.md` is what the agent follows, `CONCEPT.md` is why it is built this way, `README.md`
is how a human uses it.

## Deploy targets

Deployed 2026-08-23 via `scripts/deploy-local-skills.py` to the three relative skill symlinks:
`~/.agents/skills/bc-wiki-maintain` (shared bus — also serves Composer and Grok),
`~/.pi/agent/skills/bc-wiki-maintain`, and `~/.claude/skills/bc-wiki-maintain`. Each resolves to
`body/`, carrying `SKILL.md`, `wiki_lint.py`, `INSTALL-TIMER.md`, and `runner/`.

The systemd user timer is a separate runner with its own install step (`body/runner/README.md`; the per-vault install `bc-setup-project` offers is `body/INSTALL-TIMER.md`, 2026-11-28);
it is scoped to one vault chosen at install time and is not part of the skill deploy.

## Open risks

- Promotion still requires a capable headless agent to classify evidence; the detector cannot
  prove semantic truth by itself.
- The detector derives later ranges from the heading difference between the latest relevant
  promotion commit and the current log. Non-standard headings are excluded from the range but
  still listed for classification; only a wholly undatable set produces an invalid range and
  fails closed. W2.2 already wrapped the live Scripts and sql logs, so those vaults are not
  blocked by a wholly undatable backlog. Remaining heading-form drift is still a human edit to
  the append-only `log.md`, never something a promotion pass does to itself.
- An unresolved mutually exclusive claim is filed and skipped as truth; the rest of the pass
  continues. A scheduled run may still need human follow-up on the question.
- Heading lists already closed by a thin 2026-08-23/24 promotion commit stay closed; this gate
  prevents the next occurrence and does not resurrect consumed headings.
- Visible-layout promotion has no unattended path yet (see Design decisions); enrolling such a
  project in the promotion timer would fail the wrapper's outside-vault check on the first
  root-level write.
- The concept's no-staged-tree choice is bounded to the single-writer pilot; concurrent writers
  or a much larger vault may require a staged-tree and semantic-verification design later.

- [Reading check: lint accepts the shelf record](tests/reading-check-shelf-record-2026-12-30.md) (2026-12-30): one lint change, unit tested.
