# Requirements: move the note-format, SEO and herdr skills out of the public corpus

Planned 2026-12-21 from evidence (owner away; no interview). Every claim about the code is
anchored to a file and a quoted line as read at commit `11b84537`, and rechecked at `f1c49736`
for the plan-review revision. Machine-specific facts live in the owner's private note for this
item, if present (`~/.config/agent-concepts/docs/item-319-machine-notes.md`); this file names
no machine.

## Problem Statement

The public corpus is meant to be a software factory a stranger can install: skills that help
plan, build, review and run software work. Five concepts in it do something else. Three teach
note-taking file formats (`bc-obsidian-markdown`, `bc-obsidian-bases`, `bc-json-canvas`), one
advises on search visibility for websites (`bc-seo`), and one (`herdr`) is a pointer to a
third-party tool's own skill whose recorded claims are wrong. A stranger installing "all public
skills" gets all of them; the owner still wants them on his own machines.

## Solution

The five concepts, with their tests, provenance and raw sources, move to the owner's private
concepts folder, which already deploys alongside the public ones. The public repository drops
them from every current surface (concept folders, README, install lists, packages, deploy
aliases, guides, index, registry, generated lists and status page). The changelog tells people
who installed the four published skills that they are gone and how to remove leftover copies.
On each of the owner's machines, the deployed skill links point at the private copies before
the public ones disappear, so no skill goes missing and no link is left dangling.

## User Stories

1. As a stranger installing all public skills, I want only skills for software work, so that my agent's skill list is not padded with tools I did not ask for.
2. As a stranger who installed `bc-seo` or an Obsidian skill from v0.17.0, I want the changelog to say it was removed and how to remove my copy, so that I am not left with a skill that silently stops updating.
3. As a stranger who wants the Obsidian format skills, I want the changelog to point at the upstream skills they were adapted from, so that I can still get them.
4. As the owner, I want the five skills to keep working in every harness on each of my machines, so that the move costs me nothing in daily use.
5. As the owner, I want each moved concept's tests, test history and provenance kept with it, so that I can still re-test or refresh it later.
6. As the owner, I want the herdr concept's history and corrections (licence, upstream path, `herdr --skill`) kept in the private copy, so that the 2026-12-18 accuracy findings are not lost with the public folder.
7. As a maintainer running lint and the gate, I want no broken links, stale index entries or dangling deploy links after the move, so that the gate stays green.
8. As a maintainer cutting the next release, I want `scripts/release_check.py` to accept the removals, so that the release is not blocked on an unannounced disappearance.
9. As a reader of the README, I want the licensing paragraph to stop citing a public `herdr` concept that no longer exists, so that the README stays true.

## Implementation Decisions

Agent decisions are marked with their evidence and date (2026-12-21). None contradicts a
recorded decision; the two precedents relied on are commits `16a87cfb` and `ce83128a`.

1. **Copy first, delete second.** The private copies land (and every machine redeploys) before
   the public deletion is committed. Why: `scripts/deploy-local-skills.py` lets a private
   concept shadow a public one (`canonical.update(private)`), so with both present every deploy,
   from any checkout version, points the names at the private body; deleting first would leave
   links into a missing public body.
2. **The four old deploy aliases go** (`json-canvas`, `obsidian-bases`, `obsidian-markdown`,
   `seo`) — agent decision. The script exits when an alias target is not a public concept, and
   it checks before merging the private ones:
   `missing = sorted(set(DEPLOY_ALIASES.values()) - canonical.keys())` runs before
   `canonical.update(private)` (`scripts/deploy-local-skills.py`, `discover()`). Rejected:
   teaching the script to alias private concepts — a script change with tests to keep four
   pre-0.2.0 names (decision 0001 era) that only the owner uses.
3. **Existing alias links are left in place.** After the first-step redeploy they point at the
   private bodies (an alias resolves to `canonical[target]` after the private merge), so they
   keep working and never dangle. A later `deploy-local-skills.py --uninstall` followed by a
   plain deploy drops them. Agent decision; rejected: deleting them by hand on every machine.
4. **Raw sources move private with their concepts** — agent decision, following precedent
   `16a87cfb` ("Move environment-coupled concepts to private layer"), which moved
   `notebooklm`/`last30days` "plus their raw provenance snapshots" and removed their
   `CITATIONS.md` rows and index entries. They go to
   `~/.config/agent-concepts/docs/research/raw/ingested/<name>/`, the layout the private
   layer already uses (`last30days-skill-upstream/SOURCE.md` and others live there). Moving a
   raw source is bookkeeping, not an edit (`AGENTS.md`: "Moving a file between them (and
   updating links to it) is bookkeeping, not an edit — the immutability rule is about content.").
   File contents are copied byte for byte.
5. **Private concepts are not linted; the moved files are fixed by hand once.** Lint checks only
   this repository's `concepts/` (see Evidence, question 2), so relative paths in the moved
   files that point at public-only pages are rewritten as GitHub URLs (four: three links and
   one code-marked path, `bc-seo/CONCEPT.md:40` "manual bootstrap
   (`../../docs/guides/bootstrap.md`)"; listed in the plan). Found with `rg -n '\.\./'` over
   the five folders; the other hits are `../body/…` paths inside the concept and the body path
   below. Repo-relative mentions such as `scripts/deploy-local-skills.py` name this
   repository's files and stay. The body text is not changed. Why: the bodies have no links
   that break (the only path out of a body, `bc-seo/body/CITATIONS.md`'s
   `../../../docs/research/raw/ingested/seo-primary-sources/`, resolves inside the private tree
   because its layout mirrors this one).
6. **herdr: carry the history, not the pointer.** The public `CONCEPT.md` and `tests/` move into
   the existing private `herdr` folder; `body/UPSTREAM.md` is not carried (its licence and path
   claims are the wrong ones); the private `NOTE.md` is folded into the private `CONCEPT.md` and
   deleted, so there is one home for the facts. The private `body/SKILL.md` is unchanged (it is
   the pinned body whose hash the public `CONCEPT.md` records). Whether to refresh it from
   `herdr --skill` stays the owner's open question from the 2026-12-18 check; this item records
   it in the private `CONCEPT.md` and does not decide it.
7. **No changelog entry for herdr.** It was never a published skill: it has no public
   `body/SKILL.md`, so it is absent from `concepts/public-skills.json` and the packages.
8. **README install and uninstall lists drop the four names**, following precedent `ce83128a`
   (bc-qmd removal), which removed `bc-qmd` from both lists while they still named the previous
   release tag. The changelog entry carries the removal command for leftover copies.
9. **No version change in this item.** The version is set when a release is cut
   (`docs/guides/releasing.md` step 3).
10. **The build session redeploys on each of the owner's other machines over SSH, without
    pulling** — agent decision, 2026-12-21. Running it on every machine is covered by the
    owner's standing preference (in the owner's private preferences): after changing a setup
    script that must run on each machine, run it yourself on every reachable machine over SSH
    and report what ran where, rather than leaving it as a step for the owner. That preference
    also says to pull first; this item does not, because the deploy result is the same from
    the old checkout and the new code is not needed: the private seam (`PRIVATE_CONCEPTS`,
    `canonical.update(private)`) is already in the version those checkouts had at planning
    time (read with `git show <that commit>:scripts/deploy-local-skills.py`; the commit is in
    the owner's private note), so a deploy from it points every name at the private body. A
    pull would also be a write to a checkout this item does not otherwise touch, and pulling
    after step 4 is pushed is the ordinary update that the state model shows is safe (row V).
11. **An unreachable machine pauses the item; nothing is deleted** — agent decision by the
    parent session, 2026-12-21. Step 4 does not start until step 3's checks pass on every one
    of the owner's machines. If a machine cannot be reached, step 3 stays unticked and the
    item gets a `Needs owner:` line naming the machine generically (its name goes in the
    owner's private note) and what to run there. Why: going ahead would leave that machine's
    links pointing at public bodies that dangle once it pulls (state model, row P, "pulls the
    deletion"), a known break on the owner's own machine that buys nothing, since the deletion
    is not urgent. Rejected: deleting anyway with a note to fix that machine later.

### State model

Scope: the deploy links for the five names on each of the owner's machines, while the private
copies sync and the checkouts move from the current version (public bodies and aliases present)
to the new one (both gone). `~/.claude` is synced across the owner's machines, and
`~/.pi/agent/skills` resolves into a synced folder (inside the private repository), so links
written there by one machine arrive on the others; `~/.agents/skills` is per machine. The
private concepts folder reaches the other machines through the same sync, not through git.
`herdr` is outside the table: its links already point at the private body and no public body of
it is ever deployed.

Link states for one skill name on one machine: **P** points at a public body that exists;
**V** points at the private body; **D** points at a public body that no longer exists
(dangling); **N** no link.

| State | Private copy arrives on the machine (sync) | Deploy from the old checkout | Deploy from the new checkout | The machine's checkout pulls the deletion | A synced link written on another machine arrives |
| --- | --- | --- | --- | --- | --- |
| P (today, all machines) | Stays P until a deploy runs. | Before the private copy arrives: stays P. After: becomes V (private shadows public), aliases too. Step 3's arrival check (SHA-256 of each private body) orders the deploy after the arrival. | Not reachable: the new checkout only exists after the deletion commit, which step 4 makes only after every machine passes step 3 (decision 11). If it happens anyway: `bc-*` names become V (the script repoints its own links); aliases are left as they are, so they become D once the pull lands — remove those links by hand. | Becomes D. Prevented by order: steps 2 and 3 redeploy every machine before the deletion commit exists, and an unreachable machine pauses the item (decision 11). Recovery if it happens: deploy from the new checkout, then remove the alias links that stay D. | Takes the arriving target: V when written after a redeploy. |
| N | Stays N until a deploy runs. | Before the private copy arrives: becomes P (the deploy creates a link to the public body), which becomes D after the pull. Prevented by step 3's arrival check, as for P. After: becomes V, aliases too. | Before the private copy arrives: `bc-*` names and aliases stay N (no concept of that name). After: `bc-*` names become V; aliases stay N (the new alias map has none). Not reachable before step 3 for the same reason as P. | Stays N. | Takes the arriving target: V when written after a redeploy. |
| V | No change. | Stays V; aliases are re-created as V if absent. | `bc-*` names stay V; alias links are not touched (stay V). | Stays V: the pull does not touch the private folder. | Stays V (every writer after its redeploy writes V). |
| D | — | Not reachable after the redeploy. | `bc-*` names become V; aliases stay D: remove by hand. | — | — |
| V, but the private copy has not yet arrived on this machine (a synced link from another machine arrived first) | Resolves to V when the copy arrives. | — | — | Not reachable: the pull comes after the redeploy check on this machine. | — |

The last row is transient on the other machines between the build machine's redeploy and the
sync delivering the private folder; step 3 checks that the private copies arrived on each
machine before redeploying there, and lint on those machines is not run in that window by this
item. Two machines writing the same link into a synced folder write the same relative target,
so no conflict is expected; step 3 checks for `*sync-conflict*` entries in the skill folders
after the redeploys, because that expectation was not tested.

## Testing Decisions

No concept body changes, so no pressure test applies (the test rule covers changed discipline
rules; these bodies move unchanged and keep their recorded `tested:` dates). The checks are
mechanical and each can fail:

- `python3 scripts/lint.py` reports 0 ERROR: it fails on a stale index entry, a concept folder
  missing from `index.md`, a broken markdown link or inline path, a stale generated list or
  page, a public skill without a README row, and a dangling deploy link.
- The generated outputs are idempotent: with the step's changes staged, rerunning every
  `--write-*` command leaves `git diff --exit-code` clean (unstaged, `git diff` would always
  exit 1 and the check could not pass or fail on its merits).
- The prose edits lint does not read are checked with `rg -n -i 'herdr'` over `README.md`,
  `docs/guides/harnesses.md` and `concepts/bc-minimal-solution-ladder/CONCEPT.md`, which
  prints three lines today (`README.md:612`, `docs/guides/harnesses.md:80`,
  `concepts/bc-minimal-solution-ladder/CONCEPT.md:15`) and must print none.
- `scripts/release_check.py`'s `removed_skill_problems`, called on the v0.17.0 public list, the
  current list and the `[Unreleased]` section, returns `[]`; it returns
  ``skill `bc-seo` disappeared without an alias or CHANGELOG Removed entry`` when an entry is
  missing (ran 2026-12-21 against the current tree with `bc-seo` dropped from the set).
- Targeted tests for the touched scripts and lists, found by searching `scripts/tests/` for
  tests that read the committed lists or the alias map: `test_deploy_local_skills.py`,
  `test_public_skills.py`, `test_pi_package.py`, `test_plugin_manifests.py`,
  `test_install_packs.py`, `test_release_check.py`, `test_lint_skill_documentation.py`,
  `test_fresh_install_test.py`.
- The fresh-install test itself runs in CI: `.github/workflows/gate.yml` runs
  `python3 scripts/fresh_install_test.py`, and on macOS too because the push changes
  `package.json`, `.claude-plugin`, `.codex-plugin`, `concepts/public-skills.json` and
  `docs/guides/install-packs.md` (all in its `paths=(...)` list).
- Deploy links are checked on each machine with the plan's link-check loop, which compares
  `readlink -f` of every link (all eight names, in every deploy folder that exists) with
  `readlink -f` of the private body and prints `WRONG` for a wrong or missing link; the
  deploy script always creates a missing link (`link_dir()`), so a missing one means the
  deploy did not run.

## Out of Scope

- `bc-teach` and `bc-design-powerful-simplicity`: both stay public.
- Refreshing the herdr body from `herdr --skill` or vendoring it (owner question from the
  2026-12-18 check; recorded in the private `CONCEPT.md`).
- Cutting a release, setting the version, or changing README release-tag strings.
- Pushing either repository. The agent-concepts push follows the publish policy and the batch;
  the private repository's `AGENTS.md` says a commit range touching `.config/agent-concepts/`
  "is never pushed under rule-based authorization … — ask first".
- Incidental mentions of the tools that are not references to the concepts: `bc-handoff`'s
  "`intercom` (or a `herdr` pane)" row, the Herdr-pane incident in `bc-durable-subagents` and
  `bc-swarm`, "SEO copy" in `bc-plain-language` and `bc-unslop`, and the SEO-agent fixture names
  in `bc-wiki-maintain` tests.
- Historical records, which lint exempts and nobody rewrites: `.bc-agent/log.md`, `work/3-done/`,
  `work/4-dropped/`, dated research evidence, and recorded test results.
- A written scope rule for what may be added to the public corpus later.

## Further Notes

### Evidence

**Question 1: every current place that names the five.** Search: `rg -n --hidden -g '!.git' -i
'obsidian-markdown|obsidian-bases|json-canvas|bc-seo|\bseo\b|herdr'` over the whole repository,
then `rg` for paths into the concept and raw-source folders from files lint does not exempt.
Places the build changes:

- `README.md:247` `| [bc-seo](concepts/bc-seo/body/SKILL.md) | Helps a website get found in search engines and AI search. | automatically |`; `README.md:253`–`255`, the `bc-json-canvas`, `bc-obsidian-markdown` and `bc-obsidian-bases` rows; the install list (`README.md:443` "bc-handoff bc-idea-to-draft bc-improve-codebase-architecture bc-json-canvas \", `:444` "bc-minimal-solution-ladder bc-naming-things bc-obsidian-bases bc-obsidian-markdown \", `:448` "bc-self-improve bc-seo bc-setup-project …") and the same three lines of the uninstall list (`:465`, `:466`, `:470`); `README.md:612` "the public `herdr` concept works this way because upstream states no licence."
- `package.json:45`, `:48`, `:49`, `:64` (`pi.skills`, e.g. `"./concepts/bc-seo/body",`) and `:121`, `:124`, `:125`, `:140` (`files`, e.g. `"concepts/bc-seo/body/",`) — generated by `python3 scripts/lint.py --write-pi-package` (`scripts/pi_package.py`: `manifest["files"] = shipped_files(root)`).
- `.claude-plugin/plugin.json:40`, `:43`, `:44`, `:59` and `.codex-plugin/plugin.json` (same lines), e.g. `"./concepts/bc-json-canvas/body",` — generated by `--write-plugin-manifests`.
- `concepts/public-skills.json:111` `"bc-json-canvas": [],`, `:116`, `:117`, `:156` — generated by `--write-public-skills`.
- `docs/guides/install-packs.md:22` (the all-skills command naming `bc-json-canvas`, `bc-obsidian-bases`, `bc-obsidian-markdown`, `bc-seo`) — generated by `--write-install-packs` ("GENERATED from concepts/public-skills.json by `python3 scripts/lint.py --write-install-packs`").
- `docs/status.md:66` `| [herdr](../concepts/herdr/CONCEPT.md) | accuracy | 2026-12-18 | 2026-07-22 |` and `:70` (the passing list naming the four) — generated by `--write-status`.
- `scripts/deploy-local-skills.py:105` `"json-canvas": "bc-json-canvas",`, `:107` `"obsidian-bases": "bc-obsidian-bases",`, `:108` `"obsidian-markdown": "bc-obsidian-markdown",`, `:116` `"seo": "bc-seo",`; and the docstring example `:42` "deploy-local-skills.py --skip teach --skip seo", which would fail once `seo` is gone (`--skip` rejects unknown names: "--skip names no such concept").
- `docs/guides/harnesses.md:51` "Skills deployed for `bc-teach`, `bc-seo`, the workshop pipeline …"; `:55` "Existing `/bc-seo` retains its specialist-agent routing and now explicitly loads the canonical skill."; `:80` "The `herdr` reference skill was deployed 2026-07-22 …"; `:82` "The Obsidian format reference concepts `bc-obsidian-markdown`, `bc-obsidian-bases`, and `bc-json-canvas` were accuracy-checked …".
- `index.md:48` (`bc-seo`), `:50`–`51` (`herdr` and its Requires line), `:52`–`54` (the three Obsidian concepts); raw-source entries `:189`, the "Agent skill file.md" entry (a link to herdr.dev) reading "— Herdr agent-skill documentation clipping. Ingested → herdr reference concept …" (its code-marked path to the herdr concept's body/UPSTREAM.md breaks on deletion), `:206` "SEO agents snapshot (private-project directory under `docs/research/raw/ingested/`) …", `:207` `- [kepano-obsidian-skills/](docs/research/raw/ingested/kepano-obsidian-skills/) — immutable MIT snapshot …`, `:209` "seo-primary-sources/ — traced primary-documentation evidence base for the seo concept …".
- `docs/research/raw/ingested/CITATIONS.md:13` "| `Agent skill file.md` | [Agent skill file.md](https://herdr.dev/docs/agent-skill/) |  |", `:25` "| `project-b-seo-agents` | The user's own prior work on project B | Not third-party. |", `:27` "| `kepano-obsidian-skills` | [kepano/obsidian-skills](https://github.com/kepano/obsidian-skills) | MIT; …", `:42` "| `seo-primary-sources` | Official SEO documentation (Google, web.dev, W3C WAI, OpenAI) | …". The registry, not a raw source: precedent `16a87cfb` edited it.
- Three release audits that sit directly in `docs/research/`: `docs/research/2026-12-08-release-audit-0.10.0.md:39` (its results cell holds `[SEO](../../concepts/bc-seo/tests/pressure-trim-results-2026-12-08.md)` beside links to other concepts that stay), `docs/research/2026-12-08-release-audit-0.11.0.md:15` `[results](../../concepts/bc-seo/tests/pressure-rationale-results-2026-12-08.md)`, and `docs/research/2026-12-10-release-audit-0.16.0.md:40` `[Agreed outcome](../../concepts/bc-seo/tests/pressure-agreed-outcome-results-2026-12-10.md)` and `:61` `[Existing IDs results](../../concepts/bc-json-canvas/tests/pressure-existing-ids-results-2026-12-10.md)`. Not exempt from lint: `historical_record()` exempts dated research only for files inside a dated folder (`DATED.match(parts[2] if len(parts) > 3 else "")`), and these files sit directly in `docs/research/`. Precedent: the 0.16.0 table's `bc-qmd` row reads "Local registration." with no link. (The first plan missed the 0.10.0 and 0.11.0 rows; the plan review found them.)
- `.gitignore:20` "concepts/herdr/body/SKILL.md" (under "Upstream-maintained skill bodies installed locally, never vendored here.").
- `concepts/bc-minimal-solution-ladder/CONCEPT.md:15` "Precedent split: `herdr` and `notebooklm` keep upstream bodies verbatim (they are references to someone else's tool)" — a design note (not a body) that implies both are public concepts; `notebooklm` already moved private in `16a87cfb`.
- `CHANGELOG.md` `[Unreleased]` (gains `### Removed`).

Completeness check for lint (2026-12-21, at `f1c49736`, read-only): a script that imports
`scripts/lint.py` and walks `workspace_markdown()` exactly as `lint_links()` and
`lint_inline_paths()` do (skipping `historical_record()` files and the eight folders
themselves, and including open items' Outcome sections), treating the eight folders as deleted,
lists every markdown link and code-marked path that would break. It found 21, all in files the
step changes: `README.md` (4 table links), `index.md` (5 concept links, the
`kepano-obsidian-skills/` link and 2 code-marked herdr `UPSTREAM.md` paths), `docs/status.md`
(5, regenerated), and the four audit links above. This item's own two files break none.

Checked and not affected: `concepts/relationships.json` names none of the five (0 matches), and
none has a `RELATIONSHIPS.md`; `glossary.md`, `docs/decisions/`, `.github/` and `scripts/tests/`
name none of them; `skills/` holds alias stubs only for `bc-delegate-investigation`,
`bc-pipeline-to-done`, `bc-plan-to-pipeline`, `bc-triage` and `bc-ui-design`. `work/order.md:46`
and `work/README.md:31` name this item, not the concepts.

**Question 2: what lint, `--status` and the deploy script do with private concepts.**

- Deploy: `scripts/deploy-local-skills.py` sets `PRIVATE_CONCEPTS = CONFIG_HOME / "agent-concepts" / "concepts"` and discovers `PRIVATE_CONCEPTS.glob("*/body/SKILL.md")`; "A private concept of the same name wins". A private concept needs only `body/SKILL.md` to deploy. A `CONCEPT.md` is optional, but if present its frontmatter is read: `marked_undeployed()` holds a concept whose `deployed:` is `no`, so the moved `CONCEPT.md` files must keep their dated `deployed:` values.
- Lint: `lint_concepts()`, `lint_status()` and `--status`/`--write-status` read only `ROOT / "concepts"`; private concepts get no frontmatter, provenance, test or index checks. `lint_deploy_symlinks()` checks every link in the three skill folders, private ones included: a missing target is "dangling deploy symlink" (ERROR). `link_checkout()` returns `None` for private links ("The checkout a deploy link deploys from, or None for private-concept and other links").
- Between the two build steps, lint warns (not errors) "deploy symlink for local concept points outside concepts/" for the four names, because a public folder of that name still exists while its link points at the private body; `herdr` produces the same warning today.
- herdr comparison: the public concept has `CONCEPT.md`, `body/UPSTREAM.md` and two tests, and no `body/SKILL.md` (ignored by `.gitignore:20`), so it was never deployed from this repository. The private one has `NOTE.md` and `body/SKILL.md`; that body's SHA-256 is `0786182f02ebf92708e09d82d79e4614d1a9c30bfc337643cc2af1d0fb9db29f`, equal to the public `CONCEPT.md` "Vendored body SHA-256: `0786182f…b29f`". To carry over: the public `CONCEPT.md` (status frontmatter, design decisions, provenance with the pinned commit and hash, test history) and both test files. Not carried: `body/UPSTREAM.md`, whose claims `tests/pressure-post-test-edits-results-2026-12-18.md` found wrong: check 3 "**fail**: `LICENSE` was added upstream on 2026-03-27 (`a57b9728`) … `Cargo.toml` declares `AGPL-3.0-or-later`, and the file says Herdr is dual-licensed"; check 4 "**fail** at upstream `HEAD`: moved to `skills/herdr/SKILL.md`"; check 5 "the installed CLI (`herdr 0.9.5`) prints its own skill with `herdr --skill`". The private `NOTE.md` repeats one claim the check disproved: "Herdr ships no skill file of its own (single binary)". The ideas line this item absorbs was already deleted at filing (`git show 11b84537 -- work/0-ideas.md`: "-- herdr concept: the no-licence claim is wrong …").
- The private folder: `~/.config/agent-concepts` is a symlink into a private git repository (find it with `readlink -f ~/.config/agent-concepts`; its remote is private per `gh repo view`). That repository's `AGENTS.md` requires staging by path and never staging others' drift, and forbids pushing a commit range touching the agent-concepts folder under rule-based authorization; it had unrelated uncommitted changes at planning time. The quoted rules, the drift and its commit-subject style are in the owner's private note for this item.
- The machines: `~/.claude` is synced across the owner's machines; `~/.pi/agent/skills` resolves into a synced folder inside the private repository (git-ignored there); `~/.agents/skills` is per machine. On the other machines (read over SSH, 2026-12-21) the agent-concepts checkout was clean on `master` at an older commit that already has the private seam, and `~/.agents/skills` held `bc-seo`, `seo`, `json-canvas`, `obsidian-bases` and `obsidian-markdown` links through a legacy path that resolves to that checkout; `herdr` already pointed at the private body. Machine names, commit and paths: the owner's private note. The script treats such links as its own: `is_own_link()` compares `os.path.realpath(link)`, and `test_link_through_a_symlinked_path_to_this_checkout_is_own_and_repointed` covers it. A plain deploy leaves a link to a missing concept alone (`test_alias_link_to_a_concept_missing_here_is_left_alone`), and creates a missing link (`link_dir()`: `link.symlink_to(target_text)` when the link does not exist).

**Question 3: where tests, provenance and raw sources go.** Each concept folder moves whole
(body, `CONCEPT.md` with its Provenance, and `tests/`, including recorded results) to
`~/.config/agent-concepts/concepts/<name>/`. Raw sources move to
`~/.config/agent-concepts/docs/research/raw/ingested/`: `kepano-obsidian-skills/` (13 files, an
MIT snapshot), `project-b-seo-agents/` (`SOURCE.md` only: "the user's own prior work"), and
`seo-primary-sources/` (`SOURCE.md` only). The herdr clipping is citation-only (no file under
`docs/research/raw/`); its URL stays in the private `CONCEPT.md`'s Provenance. The deciding rule
is the precedent `16a87cfb` plus the `AGENTS.md` layer rule that moving a raw file is
bookkeeping; the immutability rule only forbids changing content. Nothing else in the current
tree links to these three folders (search: `rg` for each folder name outside the folder itself
found only `index.md`, `CITATIONS.md`, the moving concepts, `.bc-agent/log.md` and this item).

**Question 4: what install and release tooling assert about the skill list.**
`scripts/fresh_install_test.py` checks "the installed skill list equals the expected list
(`concepts/public-skills.json`, or for a pack the pack's skill plus every skill it needs)" for
each install method, so it follows the regenerated list. `scripts/pi_package.py`,
`scripts/plugin_manifests.py` and `scripts/install_packs.py` each fail lint when their output
differs from `concepts/public-skills.json` (for example "`files` does not match …; run
scripts/lint.py --write-pi-package"). `lint_skill_documentation()` errors on a public skill
without a README row ("missing skill table row in README.md") but not on an extra row, so the
four rows must be removed by hand. Nothing checks the README install lists against the public list.

**Question 5: changelog and version.** `docs/guides/releasing.md` § Renaming and removing skills:
"At removal, write a separate ``- `<old-name>`: <reason>`` entry under `### Removed` in that
release." `scripts/release_check.py` `previous_release_problems()` compares the previous tag's
`concepts/public-skills.json` with the current one and reports "skill `{name}` disappeared
without an alias or CHANGELOG Removed entry"; the v0.17.0 list holds all four (`git show
v0.17.0:concepts/public-skills.json`: `"bc-json-canvas": [],` … `"bc-seo": [],`). So the build adds
four entries under `### Removed` in `[Unreleased]`, each starting with the backticked name and a
colon. The guide names no version bump for a removal; the precedent `bc-qmd` removal shipped in
`## [0.16.7]`, a patch. The version is set at release time (releasing step 3) and is not part of
this item.

Does a `### Removed` heading under `[Unreleased]` pass every changelog check? Yes (checked
2026-12-21, read-only). Nothing in `scripts/lint.py`, `scripts/gate` or the workflows parses
the changelog's headings: `rg -n -i changelog` over them finds only `scripts/release_check.py`
and `.github/workflows/release.yml:108`, whose `awk` copies a tagged release's section as the
release notes. `release_check.py` reads `### Removed` sections with
`re.findall(r"^### Removed\s*\n(.*?)(?=^## |^### |\Z)", changelog, re.M | re.S)`, and
`scripts/tests/test_release_check.py` already passes on exactly this shape:
`` "## [Unreleased]\n### Removed\n- `bc-old`: removed.\n" `` returns `[]` (its lines 228–229). The two other tests that
write a `CHANGELOG.md` (`test_release_check.py`, `test_body_freshness.py`) build their own in a
temporary root. `[Unreleased]` today holds `### Changed` and `### Added`; `### Removed` has one
earlier use (the `bc-qmd` entry).
