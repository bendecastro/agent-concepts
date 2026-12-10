---
name: bc-wiki-maintain
description: Maintain a project-local Markdown agent wiki by linting its computed health, promoting durable log evidence, and flagging contradictions without silently rewriting knowledge. Run explicitly with a vault root when a project wiki needs maintenance.
disable-model-invocation: true
argument-hint: "<vault-root>"
---

# Maintain a project wiki

Run this skill explicitly against one project-local Markdown vault. Capture already happens
in that vault's append-only `log.md`; this pass separates capture from synthesis by promoting
only durable evidence into the smallest appropriate page. It works with `.bc-agent/`, `.agent/`,
or `agent/wiki/` roots. Do not assume the directory name: the vault-root argument is required.

If `~/.config/agent-concepts/overlays/bc-wiki-maintain.md` exists, read it for this machine's tool names.

## Two layouts

The detector decides which layout the target uses and prints it as `Layout:`. Follow the
detector rather than guessing from folder names, because both layouts use `.bc-agent/`.

- **vault** — the classic wiki: `index.md` catalog, `tasks/`, `project/overview.md`,
  `findings/`, `decisions/`, `open-questions/` all inside the vault root.
- **visible** — the vault root's `AGENTS.md` has a parseable "Where things go" table
  (`bc-setup-project` code, ops and hybrid projects). Project knowledge lives in ordinary folders
  at the repository root; the vault root holds agent mechanics only (`AGENTS.md`, `map.md`,
  `log.md`, `conventions/`, `references/`, `templates/`, `scripts/`). There is no vault catalog, so never
  create `index.md`, `tasks/`, `project/overview.md`, `findings/` or `open-questions/` there:
  the project chose to keep that knowledge visible, and a recreated vault page becomes a
  second, unread copy. Wherever this skill names a destination by role (glossary, decisions,
  research, ideas), take the path from that table (the reason is in the project's
  `.bc-agent/AGENTS.md`, under the table).

**Promotion does not apply to the visible layout.** Promotion existed to move log entries into
vault pages; in the visible layout agents write decisions and research straight to the table's
role folders, and `log.md` is a plain journal. So for a visible-layout project the detector
prints `Promotion: not applicable` and no `PROMOTION_` lines, the runner exits 0 with a
not-applicable message, and this skill is the lint only: run step 2, report its findings and
stop. Everything below about classifying and promoting log headings applies to a vault.

The detector's `qmd registration` line checks the visible layout's two search collections: one
rooted at the repository whose pattern covers the table's knowledge roles, and one rooted at
`.bc-agent/` (qmd skips hidden path parts, so the first cannot index it).
`wiki_lint.py <vault-root> --qmd-entry <slug>` prints both entries for the collections file.

The root-cause rule is load-bearing: **triggers must be computed (from Git and the filesystem),
never recorded in hand-maintained counters or markers.** The architecture-runway tracker is the
counterexample: since 2026-07-31 its state has remained `TODO / TODO / TODO`, so its nudge never
fired. Do not create another marker that an agent must remember to update. Use Git history to
find the last dedicated promotion commit and the filesystem to find the current pages.

## Teach adapter boundary

When the target vault contains an explicit `references/teach-skill.md` marker, load the
`bc-teach` skill's `HOSTING.md` before classifying candidates: it defines when the marker is
valid and which paths it maps to teach (mission, review queue, learning records, sessions,
notes, raw sources, compiled concepts, the teach resource catalog and the Glossary). Read the
marker's own path map; a marker that is not valid under `HOSTING.md` is not a contract. The
`bc-teach` skill remains the authority for every mapped teach path. If `HOSTING.md` cannot be
found, treat every path the marker's table maps as teach-owned and classify candidates there as
`skip`.

This maintenance pass may search those pages as context, and may promote ordinary non-teach
host evidence elsewhere, but it must never fabricate demonstrated learning, create or rewrite
a learning record, alter a review prompt/date/interval, advance the review queue, turn a
session-log claim into evidence, or edit the teach-owned Glossary section. It may edit
non-glossary sections of `project/overview.md` when ordinary host evidence supports that edit.
If log evidence appears to target a teach-owned path, classify it as `skip` with a reason and
leave the edit to `bc-teach`; raw source files remain immutable. Do not infer this boundary from
directory names alone when the explicit marker is absent.

In a visible-layout hybrid project the glossary is the shared root glossary (the table's
`glossary` role, `glossary.md` by default), not a section of `project/overview.md`. `bc-teach`
adds learner terms to it; follow the shared-glossary rule in `bc-domain-modeling` (ask before
removing or redefining a term you did not add this session). A hosted teach workspace keeps its own `index.md` in the vault root: it catalogs only
teach's folders, so leave it to `bc-teach` and never extend it to agent-mechanics pages.

<!-- Adapted from bc-prompting-agents: scope discipline. -->
**Implement EXACTLY and ONLY what the log evidence supports.** No extra pages, cleanup, or
reorganization. If adjacent work looks useful, report it as optional; do not do it in this pass.
Skipping a heading still requires classifying it; silence is not a skip.

## Find context before reading it

When a task needs a fact from the vault, filter the pages before opening one. The default
single-vault reader is the bundled direct-BM25 script: it reads tracked Markdown at query time,
prints a bounded list of paths, and creates no index or cache. Distill the task to **2–4
meaningful content keywords**; do not paste the user's whole question. The benchmark recorded
17/20 misses for full-sentence qmd searches (Wilson 95% CI `[0.64, 0.95]`) versus 5/20 for the
same questions phrased as keywords (CI `[0.11, 0.47]`); see
[`tests/retrieval-results.md`](../tests/retrieval-results.md) and its reproduced finding in
[`tests/retrieval-results-round2.md`](../tests/retrieval-results-round2.md). Query shape is the
safe conclusion; the small sample does **not** prove one retriever is more accurate.

Run this from the directory containing the vault's `AGENTS.md`. The script is next to this
`SKILL.md`; add that directory to the list if the block below does not try it. Copy the block as
written and change only the terms: it tries an optional `AGENT_CONCEPTS` checkout first.

```bash
wiki_skill_dir=
for d in ${AGENT_CONCEPTS:+"$AGENT_CONCEPTS/concepts/bc-wiki-maintain/body"} \
  "$HOME/.agents/skills/bc-wiki-maintain" "$HOME/.pi/agent/skills/bc-wiki-maintain" \
  "$HOME/.claude/skills/bc-wiki-maintain" \
  "$HOME/.pi/agent/npm/node_modules/agent-concepts/concepts/bc-wiki-maintain/body" \
  "$HOME"/.pi/agent/npm/node_modules/*/concepts/bc-wiki-maintain/body \
  "$HOME"/.pi/agent/git/*/*/*/concepts/bc-wiki-maintain/body; do
  test -f "$d/wiki_search.py" && { wiki_skill_dir=$d; break; }
done
python3 "$wiki_skill_dir/wiki_search.py" --limit 15 "$PWD" "term one" "term two"
```

To keep a fact lookup cheap, start with the top three hits and stop at the first current answer; if needed, follow one named better lead by default rather than chasing a chain of links, read a known untracked page directly rather than staging it and changing the user’s Git index, and report what is missing or ask for a narrower query or exact path if those reads are inconclusive. A ranked hit never licenses reading the rest of the vault or `index.md`
to double-check, even when the user asks for a whole-vault read or qmd is absent. Empty
output is not evidence that the vault lacks the answer: reformulate once with a different 2–4
keyword set. If the top results are `index.md`, `map.md`, or `log.md`, the query is too generic;
add a distinguishing term rather than opening a hub as the answer. Do not grep `index.md` rows
for lookup. Read `index.md` (a vault; visible layout: `.bc-agent/AGENTS.md`) for broad project orientation only — it is a curated human-facing
surface, not the retrieval mechanism.

For a deliberate **cross-vault** lookup, use qmd with every collection named explicitly and the
same short-keyword discipline:

```bash
qmd search "term one term two" -c vault-a -c vault-b --format files -n 15
```

Never run an unscoped qmd search: it can return rows from unrelated corpora. Resolve
collection keys from the qmd registry; never derive one from a `.agent` or `.bc-agent` directory
basename. `qmd search` may exit 0 while returning `[]`, so an exit status is not an answer signal.
Never use `qmd query` as an inline read; its model-expansion and reranking path is too slow for one. When a
deliberate cross-vault `qmd search` returns nothing relevant and the concept may be worded differently,
rerun it once as `qmd query --no-rerank` with the same short terms and `-c` scopes, as `bc-qmd` describes.
If the bundled reader cannot run, do not read the whole vault as a fallback; use a bounded lexical
candidate search and verify the pages it returns.

### Pasteable vault instruction block

The following block is the canonical replacement for the old `index.md`-first paragraph in a
vault's `AGENTS.md`. Run it from the directory containing that file. **Music is the exception in
workflow shape:** keep its plans-first route after this search step (the relevant plan and its
open questions); adapt the block rather than replacing Music's local workflow with the generic
one.

~~~md
<!-- BEGIN canonical vault read path -->
## First move: search the vault, do not read the index

For any task that needs a fact from this vault, run this block from the directory containing
this `AGENTS.md`. Copy it as written and change only the search terms: the loop takes the first
directory holding `wiki_search.py`, trying a contributor checkout when `AGENT_CONCEPTS` is set,
then the skill folders, then `pi install` packages. If `bc-wiki-maintain` is installed
elsewhere, add the directory holding its `SKILL.md` and `wiki_search.py` to the list.

```bash
wiki_skill_dir=
for d in ${AGENT_CONCEPTS:+"$AGENT_CONCEPTS/concepts/bc-wiki-maintain/body"} \
  "$HOME/.agents/skills/bc-wiki-maintain" "$HOME/.pi/agent/skills/bc-wiki-maintain" \
  "$HOME/.claude/skills/bc-wiki-maintain" \
  "$HOME/.pi/agent/npm/node_modules/agent-concepts/concepts/bc-wiki-maintain/body" \
  "$HOME"/.pi/agent/npm/node_modules/*/concepts/bc-wiki-maintain/body \
  "$HOME"/.pi/agent/git/*/*/*/concepts/bc-wiki-maintain/body; do
  test -f "$d/wiki_search.py" && { wiki_skill_dir=$d; break; }
done
python3 "$wiki_skill_dir/wiki_search.py" --limit 15 "$PWD" "term one" "term two"
```

Use **2–4 meaningful content keywords**, not the user's full question. To keep a fact lookup cheap, start with the top three hits and stop at the first current answer; if needed, follow one named better lead by default rather than chasing a chain of links, read a known untracked page directly rather than staging it and changing the user’s Git index, and report what is missing or ask for a narrower query or exact path if those reads are inconclusive. Cite the page that actually supplies the answer. Never list the vault's files to open them, read every
page, or open `index.md`, `map.md` or `log.md` for a lookup: not before the search, not after an
answer to double-check it, and not because the user said to just read the whole vault or qmd is
not set up. Why: the search is how this vault is read, and it needs no qmd. The search corpus is tracked Markdown only. If output is empty, reformulate once with a different 2–4 keyword set;
empty output is not proof that this vault lacks the answer. If the top result is `index.md`,
`map.md`, or `log.md`, add a distinguishing term and search again — those are hub/orientation
pages, not answers. Do not grep `index.md` rows for lookup.

Use qmd only for a deliberate cross-vault lookup, with every collection named explicitly:

```bash
qmd search "term one term two" -c vault-a -c vault-b --format files -n 15
```

Never run qmd unscoped, guess a collection from a `.agent`/`.bc-agent` basename, treat exit 0
or `[]` as proof of an answer's absence, or use `qmd query` as an inline read. If a deliberate
cross-vault `qmd search` returns nothing relevant and the concept may be worded differently, rerun it
once as `qmd query --no-rerank` with the same short terms and `-c` scopes before concluding there is no prior art.
If `wiki_search.py` cannot run, do not read the whole vault; use a bounded lexical candidate search
and verify its pages.

Read `index.md` only for broad project orientation ("what is this project?"); never load it
whole or grep its rows to locate a page.
<!-- END canonical vault read path -->
~~~

## The maintenance loop

### 1. Establish the boundary before writing

- Resolve `<vault-root>` and confirm it contains the target vault's `log.md` and `index.md`.
- Run `git -C "<vault-root>" status --short` before touching anything. If it is not clean,
  **stop**. Do not stash, reset, or fold the promotion into someone else's working changes.
- Identify the repository root with Git; the dedicated commit belongs to that repository.
- Find the latest relevant commit whose subject starts `wiki: promote log entries `. That Git
  history boundary, not a file marker, identifies the previous promotion. If none exists, inspect
  the log from its beginning and avoid duplicating facts already present in pages.
- The detector supplies the exact `YYYY-MM-DD..YYYY-MM-DD` range of standard dated log headings
  awaiting promotion, and lists each unpromoted heading. Preserve that range for the
  wrapper-owned commit subject. The next dedicated commit treats the whole listed set as
  considered, so every heading must be classified before that commit is allowed.

### 2. Run detection first

Run the bundled detector before reading candidates or editing pages:

```bash
python3 <skill-dir>/wiki_lint.py "<vault-root>"
```

Read the report and act on it. Broken or ambiguous links that affect a candidate must be
resolved by the smallest additive change or reported as a blocker; never hide them with a
rewrite. In a vault, missing `findings/` and `decisions/` index entries are fixed by the
additive index update in Gate 1. In a visible-layout project the detector also reports
work-folder errors and warnings, each with its path and a one-line fix (including any entry
directly under `.bc-agent/` that is not agent mechanics: project knowledge lives at the table's
role paths, and a tool's own records there must be listed in the table's `agent-extras` row); report them as
pre-existing findings and leave them alone in this pass, because moving or renumbering work
items is not log promotion. Distinguish pre-existing findings from defects introduced by this pass. The
detector is read-only; its report is evidence, not a license to skip the safety gates.

### 3. Read the evidence and classify every unpromoted heading

Read the unpromoted `log.md` headings the detector listed, the pages they mention, and the
relevant `index.md` section (in a vault). Keep `log.md` intact: it is the evidence trail, not a queue to
truncate.

Classify **every** listed heading. A later dedicated commit closes this list whether you filed
one item or twenty; a thin write must not be allowed to swallow the rest.

- `promote` — durable and not already represented accurately; file it
- `skip` — transient status, a transcript, a TODO with no durable claim, or a fact already
  represented accurately; one-line reason required
- `conflict` — mutually exclusive claims (Gate 3); file the question, do not promote either
  side as current truth

Write one JSON object per heading, covering the detector list as a multiset of exact `##`
lines, to `$CLASSIFY_PATH` when that environment variable is set. Otherwise write the same
JSONL to a temp file you report and do not put it in the vault — a new non-Markdown file left
in the vault fails the pass:

```json
{"heading":"## [YYYY-MM-DD] …","verdict":"promote","reason":"…","page":"references/gotchas.md"}
```

`page` is required for `promote` and `conflict`. Do not commit this file; it is a same-pass
gate, not a wiki page. Its verdicts are carried into the promotion commit body, so write each
`reason` for the next reader auditing why a heading was never filed.

For each `promote`, choose the smallest existing page or a new page by meaning:

- verified discovery, scan result, or durable observation → `findings/`;
- a costly or irreversible choice with a real alternative → the next numbered record in
  `decisions/` (inspect existing numbering first);
- a domain term or its canonical name → the Glossary section of `project/overview.md`,
  subject to the teach boundary above;
- stable command, path, external reference, or gotcha → `references/` in the vault root;
- durable workflow rule or operating convention → `conventions/` in the vault root;
- unresolved uncertainty or mutually exclusive claims → `open-questions/`.

Do not invent frontmatter: the directory supplies the page kind and Git supplies dates
(`git log -1 --format=%cs -- <path>`). Name appended sections after the fact, not after the
maintenance pass.

### 4. Apply the three gates before and during promotion

These gates exist because an unattended promotion has write access. The moment one blocks you
is precisely when a convenient exception is least trustworthy; do not skip one because the
change is small, obvious, or time-sensitive.

#### Gate 1 — Additive-only

Create missing pages and append a dated section to an existing page. In a vault, append a new
link in the appropriate curated section of `index.md` when a page is created, and also append a link for an
existing `findings/` or `decisions/` page the detector lists as missing from the index, except
`README.md` and anything under `templates/`. **Never delete, rewrite, or reflow existing
prose.** Do not improve wording while you are in the file, normalize headings, generate the
index, or reorder it. Do not backfill `conventions/`, `references/`, stubs, or other
directories in this pass. This mirrors `scaffold.py`'s additive/idempotent/never-deletes
precedent: the existing record is not yours to rewrite, and an additive diff is inspectable
and reversible.

#### Gate 2 — One dedicated Git commit, which you are probably not the one making

This pass produces exactly one commit, with the subject:

```text
wiki: promote log entries <from>..<to>
```

**Default: do not create it.** Assume the automatic runner invoked you unless a human, in this
conversation, explicitly told you to commit. Under the runner the wrapper checks classification
coverage, stages only the vault files this pass changed, and commits — all after your process
has exited. You will never see that commit. Do not `git add`, do not `git commit`, and do not
wait for `HEAD` to move.

A commit *you* create with that subject permanently closes the entire unpromoted heading list,
because the detector computes the next boundary from the latest such commit. That is the
thin-write failure this gate exists to prevent, entered through the front door. Never use
`git add -A`, amend an unrelated commit, or edit a dirty tree in place.

Only in a direct manual invocation, where a human asked for the commit, do you create it
yourself — after running the same checks the wrapper would, including classification coverage.
Then stage only this pass's verified vault files, commit once with the exact detector-provided subject and the verdict
summary as the body, and confirm with `git show --stat --oneline HEAD`
and a clean `git status --short`.

A separate commit is not noise: Git is the audit trail and the undo path (`git show` and
`git revert`). If every heading is a skip, make no empty commit and report the no-op; the list
stays unpromoted until a later pass files or classifies it into a commit.

#### Gate 3 — Flag mutually exclusive claims; do not halt on staleness

Two different disagreements exist. Only the first is a contradiction.

- **Mutually exclusive claims** cannot both be true: a research spike says an acceptance bar
  was "formally lowered" while the ADR addendum and `tasks/active.md` say it was not. Write
  both mutually exclusive source pages **and** the exact originating `log.md` heading/date
  into `open-questions/` (one resolvable question per page or heading, not a batch dump).
  The next reader needs that log provenance; a date on the open-question heading is not a
  source citation. Do not promote either claim as current truth, and classify that heading
  `conflict`. Continue the rest of the pass.
- **Stale page vs newer dated log** is the promotion job: the log has later verified state
  and a project page still describes the earlier snapshot. Append a dated section with the
  newer observation; do not rewrite the old sentence. Optionally note the leftover sentence
  in `open-questions/` if it would mislead a cold reader. Classify `promote`.

A conflict stops that item, not the pass. Do not pick a winner, rewrite either source, or
turn a conflict into an accepted ADR. The scheduled agent must not silently decide that a
spike is outdated or that the newer-looking statement wins.

### 5. Verify the artifact, then hand off

Before the wrapper handoff or direct-manual commit:

1. Inspect `git diff --check` and the diff itself. Confirm existing prose was not rewritten,
   no file was deleted or renamed, and (in a vault) every new page has an index entry. The wrapper also
   rejects any non-additive change to a tracked page, so a rewrite fails the whole run rather
   than landing quietly — find it here, not in the failure log.
2. Re-run `python3 <skill-dir>/wiki_lint.py "<vault-root>"`. Separate pre-existing warnings
   from new defects; do not claim a clean report when it is not clean.
3. Confirm the classification file covers every detector-listed heading
   (`python3 <skill-dir>/wiki_lint.py "<vault-root>" --verify-classify "$CLASSIFY_PATH"`). It
   prints the verdict summary on success and fails when the unpromoted list is unknown; an
   unknown list is a safe stop, not a pass.
4. Check `git status --short`. Leave the index and `HEAD` unchanged, then stop and report:
   the wrapper stages and commits after you exit. Do not try to verify a commit — while you
   are running there is none to see. Committing yourself is the Gate 2 failure.
   In a direct manual invocation only, follow the commit steps in Gate 2 instead.

Report the detector output, the classification verdicts, promoted pages, any open-question
conflict, commit ID, and checks run. The next reader should be able to audit the result from
the commit and the preserved log, not from your self-report.

## Automatic runner contract

A scheduler may invoke this skill headlessly, but it does not relax any gate. A dirty tree,
missing or partial classification, or a mutually exclusive claim that cannot even be filed as
an open question is a safe stop, not a reason to guess. Keep the run scoped to the supplied
vault; do not modify qmd registry policy, other repositories, or the personal wiki from this
skill.

The wrapper commits only paths inside the vault root and fails the run on anything else. For a
visible-layout project there is nothing to promote: the wrapper prints that promotion is not
applicable and exits 0, so a scheduled run over many vaults is not marked failed. Do not enrol
such a project in the promotion timer; the lint-only timer applies to it.
