# Move the note-format, SEO and herdr skills out of the public corpus

Why: The public corpus is becoming a software factory anyone can install, and five concepts in it do not help plan, build, review or run software work: `bc-obsidian-markdown`, `bc-obsidian-bases` and `bc-json-canvas` (note-taking file formats), `bc-seo` (search visibility for websites) and `herdr` (a 12-line pointer to a third-party tool's own skill, whose status line records stale claims). No concept has a relationship edge to or from any of them.
Done when: the five concepts live in the owner's private concepts folder with their bodies, tests, provenance and raw sources, still deploy on each of the owner's machines, and are gone from this repository's current tree: `concepts/`, the README skill table and install lists, `package.json`, the plugin manifests, the alias map in `scripts/deploy-local-skills.py`, `docs/guides/install-packs.md`, `docs/guides/harnesses.md`, `index.md`, `docs/research/raw/ingested/` and its `CITATIONS.md`, and the generated skills list and status page; the changelog tells people who installed them that they were removed and how to remove their copies; `python3 scripts/lint.py` reports 0 ERROR.
Stage: next
Blocked by: nothing
Kind: chore
Source: owner decision 2026-12-21, in the session that scoped the public corpus (owner picked "the six plus bc-teach" and kept `bc-design-powerful-simplicity` public; later the same day: "actually let's leave the teach skill in", so `bc-teach` stays public too)
Who else runs this: a stranger on the Pi package or a Claude Code or Codex plugin — the next update stops shipping the four skills, and the changelog's Removed entries say so; a stranger who copied all public skills with `npx skills` — the copies stay and stop updating, and each Removed entry gives the remove command (and, for the Obsidian three, the upstream they came from).
Planned: bc-draft-to-ready 2026-12-21
Dependencies: none new
Planned by: claude-code · claude-opus-5-5
Weight: keeps the public install list to software work, as the owner decided → one chore item that copies, redeploys, then deletes, following the precedents `16a87cfb` (concepts and raw sources moved private) and `ce83128a` (bc-qmd removal); generated files come from the existing `scripts/lint.py --write-*` commands; no script logic changes. Rejected: teaching the deploy script to alias private concepts (a tested script change for four pre-0.2.0 names), and keeping the raw sources public (evidence for concepts no longer here, against the `16a87cfb` precedent).
State model: requirements.md § State model (deploy links on each of the owner's machines, synced folders, old and new checkouts)
Plan review: reviewer then re-reviewer and fix-verifier (claude-code, fresh contexts), approved 2026-12-21 after two rounds of changes
Rounds: 2 blocking reviews, 0 replans
Held by: pi 01a298e7 since 2026-12-21 14:05 UTC

Requirements, decisions and the evidence for every claim below: [requirements.md](requirements.md). Machine-specific facts (which machines, how to reach them, their checkout paths and versions, the private repository's rules) are in the owner's private note for this item, if present: `~/.config/agent-concepts/docs/item-319-machine-notes.md`. This item names no machine; "the build machine" is the one the integrating session runs on, and "the other machines" are the rest of the owner's machines.

Shell names used in the checks:
- `PRIV=~/.config/agent-concepts` (the owner's private concepts folder; the git repository that holds it is found with `readlink -f ~/.config/agent-concepts`, and `git -C "$PRIV"` runs inside it).
- The link check for one skill link: `[ "$(readlink -f <link>)" = "$(readlink -f ~/.config/agent-concepts/concepts/<bc-name>/body)" ]`, where `<bc-name>` is the link's own name, or for an alias the `bc-` name it stands for (`seo` → `bc-seo`, `json-canvas` → `bc-json-canvas`, `obsidian-bases` → `bc-obsidian-bases`, `obsidian-markdown` → `bc-obsidian-markdown`). As a loop over every deploy folder that exists, printing nothing when all links are right:
  `for d in ~/.agents/skills ~/.claude/skills ~/.pi/agent/skills; do [ -d "$d" ] || continue; for p in bc-seo:bc-seo seo:bc-seo bc-json-canvas:bc-json-canvas json-canvas:bc-json-canvas bc-obsidian-bases:bc-obsidian-bases obsidian-bases:bc-obsidian-bases bc-obsidian-markdown:bc-obsidian-markdown obsidian-markdown:bc-obsidian-markdown; do n=${p%%:*}; c=${p#*:}; [ "$(readlink -f "$d/$n")" = "$(readlink -f ~/.config/agent-concepts/concepts/$c/body)" ] || echo "WRONG $d/$n"; [ -e "$d/$n/SKILL.md" ] || echo "MISSING $d/$n"; done; done`
  A missing link prints `WRONG` too, so the loop fails on a deploy that did not run. `MISSING` catches a link whose target has not arrived yet: `readlink -f` prints an empty string for both sides then, and they would compare equal.

## Steps

- [x] Review the state model
  Blocked by: nothing
  Covers: user stories 4 and 7
  Done when: an independent reviewer (a fresh agent, not the planner) has checked the table in requirements.md § State model for missing link states, events, orderings and version pairings across the owner's machines (old and new checkout; delivery order of the synced skill folder and the synced private folder), every cell names one outcome, and the reviewer approved it; the `Review:` line is recorded under this step.
  Out of scope: building anything.
  Review: approved by bc-drain-reviewer 2026-12-21
  Gate: pass no code gate needed at 43751f9d 2026-12-21

- [ ] Copy the five concepts and their raw sources into the private layer, then redeploy on the build machine
  Blocked by: Review the state model
  Covers: user stories 4, 5, 6
  Who runs it: the integrating session on the build machine, in the main checkout, not a worktree worker: it writes outside this repository, into the git repository that holds `~/.config/agent-concepts` (find it with `readlink -f ~/.config/agent-concepts`). Before writing there, check for live sessions working in that repository, as the owner's instructions require before writing to a repository, and read its `AGENTS.md` (the owner's private note for this item quotes the rules that apply).
  What:
    1. Record `git -C "$PRIV" status --short` (the drift that was there before).
    2. Copy the concept folders bc-seo, bc-obsidian-markdown, bc-obsidian-bases and bc-json-canvas whole (`cp -a`) from this repository's concepts folder to `$PRIV/concepts/<name>/`. None of these four names exists there yet.
    3. Copy the raw-source folders kepano-obsidian-skills, project-b-seo-agents and seo-primary-sources whole from this repository's docs/research/raw/ingested folder to `$PRIV/docs/research/raw/ingested/<name>/` (the folder exists and already holds `last30days-skill-upstream/` and others). Contents are not edited.
    4. In the private copies only, rewrite the four relative paths that point at pages staying public as full GitHub URLs, `<web URL>/blob/master/<repo path>`, where `<web URL>` is `git remote get-url origin` without the trailing `.git`: the link `(../../../docs/guides/pressure-test-harness.md)` in `bc-seo/tests/pressure-agreed-outcome.md:3`; the `(../../docs/research/2026-12-10-rigidity-narrowness-audit/README.md)` links in `bc-seo/CONCEPT.md:13` and `bc-json-canvas/CONCEPT.md:13`; and the code-marked path `` `../../docs/guides/bootstrap.md` `` in `bc-seo/CONCEPT.md:40` (written as a link to the URL). Bodies are not changed.
    5. herdr: copy the public herdr concept's `CONCEPT.md` and `tests/` folder into the existing private `$PRIV/concepts/herdr/`. Do not copy `body/UPSTREAM.md`; do not change the private `body/SKILL.md`. In the private `CONCEPT.md`: keep the frontmatter values (`test_kind: accuracy`, `test_status: partial`, `tested: 2026-12-18`, `deployed: 2026-07-22`); replace the design decision "Reference the upstream body; do not vendor it" and the Requirements sentence "The body is not vendored here (upstream states no licence)" with what holds now: a private copy of the body pinned at commit `08640bb3` (hash unchanged); upstream added a `LICENSE` on 2026-03-27 (`AGPL-3.0-or-later`, dual-licensed, per the 2026-12-18 check); upstream's skill moved to `skills/herdr/SKILL.md`; `herdr` 0.9.5 prints its current skill with `herdr --skill`, which differs from the pinned body; and whether to refresh or deploy through `herdr --skill` is an open owner question. Fold the content of the private `NOTE.md` into it (refresh and hash-check guidance; drop its disproved "Herdr ships no skill file of its own") and delete `NOTE.md`. Update the Deploy targets section to say the links point at this private body.
    6. Commit in that repository, staging only the new and changed paths by name (`git -C "$PRIV" add <path>…`, never a folder that holds others' drift). Subject, for example: `Move bc-seo, the Obsidian format skills and herdr's history into the private layer`. No co-author trailer. Do not push.
    7. On the build machine, from this checkout: `python3 scripts/deploy-local-skills.py --dry-run`, then `python3 scripts/deploy-local-skills.py`.
  Done when:
    - `diff -r concepts/<name> "$PRIV/concepts/<name>"` for each of the four shows only the four rewrites of item 4, and `diff -r` for each raw-source folder shows no difference.
    - The private `herdr/` holds `CONCEPT.md`, `body/SKILL.md` (SHA-256 still `0786182f02ebf92708e09d82d79e4614d1a9c30bfc337643cc2af1d0fb9db29f`) and both test files, and no `NOTE.md`; `rg -n 'states no licence|ships no skill file' "$PRIV/concepts/herdr"` finds nothing.
    - `git -C "$PRIV" show --name-only --format= HEAD` and `git -C "$PRIV" show --name-only --format= --relative HEAD` print the same number of lines (nothing outside the private concepts folder), and every `--relative` line starts with `concepts/` followed by one of bc-seo, bc-obsidian-markdown, bc-obsidian-bases, bc-json-canvas or herdr, or with `docs/research/raw/ingested/` followed by one of kepano-obsidian-skills, project-b-seo-agents or seo-primary-sources; `git -C "$PRIV" status --short` still shows every line recorded in item 1.
    - The deploy run prints `NOTE: private concept(s) override the library's:` naming `bc-json-canvas`, `bc-obsidian-bases`, `bc-obsidian-markdown` and `bc-seo`.
    - On the build machine, the link-check loop above prints nothing.
    - `python3 scripts/lint.py` in this repository reports 0 ERROR ("deploy symlink for local concept points outside concepts/" warnings are expected for the four `bc-` names, one per deploy folder, until the public folders go; lint warns only for link names that match a folder in `concepts/`, so the aliases raise none).
  Out of scope: any change to this repository except this item's tick and result lines; changing any skill body; pushing the private repository (its `AGENTS.md` forbids pushing a commit range that touches the agent-concepts folder under rule-based authorization — ask first).

- [ ] Redeploy on the owner's other machines
  Blocked by: Copy the five concepts and their raw sources into the private layer, then redeploy on the build machine
  Covers: user story 4
  Who runs it: the integrating session on the build machine, over SSH to each of the owner's other machines, before the next step's deletion commit exists. The owner's private note for this item, if present, lists the machines, their SSH aliases, checkout paths and SHA-256 command; without it, add `Needs owner: list the machines this item must redeploy on` and stop. Requirements decision 10 records why this runs on the owner's machines and why it does not pull.
  What, on each of the other machines:
    1. Confirm the private copies arrived through the sync: the SHA-256 of `~/.config/agent-concepts/concepts/<name>/body/SKILL.md` for each of bc-seo, bc-json-canvas, bc-obsidian-markdown and bc-obsidian-bases equals the build machine's. If not yet, wait for the sync and recheck; do not deploy before (state model, row N and row P).
    2. In that machine's agent-concepts checkout: `python3 scripts/deploy-local-skills.py --dry-run`, then without `--dry-run`. Do not pull or otherwise change that checkout (requirements decision 10).
  Done when, on each of the other machines and then once more on the build machine:
    - the link-check loop above prints nothing;
    - `find -H ~/.claude/skills ~/.pi/agent/skills ~/.agents/skills -maxdepth 1 -name '*sync-conflict*'` prints nothing (the synced skill folder received the same links from several machines; a conflict copy means two writes disagreed).
  If a machine cannot be reached (agent decision by the parent session, 2026-12-21; requirements decision 11): leave this step unticked, record the machine's name, date and error in the owner's private note, and add to the header `Needs owner: one of the owner's machines (named in the owner's private note for this item) could not be reached for the step "Redeploy on the owner's other machines"; on it, run python3 scripts/deploy-local-skills.py from its agent-concepts checkout without pulling, then tell the integrating session to re-run this step's checks`. The next step does not start and nothing is deleted until every machine passes.
  Out of scope: pulling, committing or pushing on the other machines; removing the old alias links (they keep working, pointing at the private bodies; requirements decision 3).

- [ ] Remove the five concepts from the public repository
  Blocked by: Redeploy on the owner's other machines
  Covers: user stories 1, 2, 3, 7, 8, 9
  What (anchors and quoted lines in requirements.md § Evidence, question 1):
    1. `git rm -r` these folders (written without code marks here so that lint, which checks code-marked paths in open items, does not flag this item once they are gone): concepts/bc-seo, concepts/bc-obsidian-markdown, concepts/bc-obsidian-bases, concepts/bc-json-canvas, concepts/herdr, docs/research/raw/ingested/kepano-obsidian-skills, docs/research/raw/ingested/project-b-seo-agents, docs/research/raw/ingested/seo-primary-sources.
    2. `scripts/deploy-local-skills.py`: delete the four alias lines `"json-canvas"`, `"obsidian-bases"`, `"obsidian-markdown"`, `"seo"`; change the docstring example `deploy-local-skills.py --skip teach --skip seo` to `deploy-local-skills.py --skip teach --skip bc-wiki-maintain`.
    3. `.gitignore`: delete the line concepts/herdr/body/SKILL.md and its two-line comment ("Upstream-maintained skill bodies installed locally, never vendored here. / See each concept's body/UPSTREAM.md."), since no public concept has an `UPSTREAM.md` left.
    4. `README.md`: delete the four skill-table rows; delete `bc-json-canvas`, `bc-obsidian-bases`, `bc-obsidian-markdown` and `bc-seo` from the install and the uninstall command and rewrap the continuation lines; in § Provenance and licensing, delete the clause "Where a body could not be written independently, the concept points upstream instead; the public `herdr` concept works this way because upstream states no licence." (no public concept points upstream any more; § Private concepts already covers bodies that cannot be published). Leave the release tag strings alone.
    5. `docs/guides/harnesses.md`: line 51, drop `` `bc-seo`, `` from the list; line 55, delete the sentence "Existing `/bc-seo` retains its specialist-agent routing and now explicitly loads the canonical skill."; delete the paragraphs at lines 80 (`herdr`) and 82 (Obsidian format concepts).
    6. `index.md`: delete the concept entries at lines 48 (`bc-seo`), 50–51 (`herdr` and its Requires line) and 52–54 (the Obsidian three); delete the raw-source entries at lines 189 (`Agent skill file.md`), 206 (SEO agents snapshot), 207 (`kepano-obsidian-skills/`) and 209 (`seo-primary-sources/`).
    7. `docs/research/raw/ingested/CITATIONS.md`: delete the rows for `Agent skill file.md`, `project-b-seo-agents`, `kepano-obsidian-skills` and `seo-primary-sources`.
    8. Three release audits that sit directly in `docs/research/` (lint checks their links): replace each link into a deleted concept folder with plain text, e.g. "results moved with the concept to a private layer, 2026-12-21", as the 0.16.0 table's `bc-qmd` row already reads "Local registration." without a link. The links: `docs/research/2026-12-08-release-audit-0.10.0.md:39` (the `[SEO](…pressure-trim-results-2026-12-08.md)` link only; the row's other links stay), `docs/research/2026-12-08-release-audit-0.11.0.md:15` (`[results](…pressure-rationale-results-2026-12-08.md)`), and `docs/research/2026-12-10-release-audit-0.16.0.md:40` and `:61`.
    9. `concepts/bc-minimal-solution-ladder/CONCEPT.md:15`: change "Precedent split: `herdr` and `notebooklm` keep upstream bodies verbatim" to "Precedent split: upstream tool references (now private concepts) keep upstream bodies verbatim"; the rest of the sentence stays.
    10. `CHANGELOG.md`, under `## [Unreleased]`, after its existing `### Changed` and `### Added` sections, add a `### Removed` section with four entries, each starting `` - `<name>`: `` so `scripts/release_check.py` counts it, written for people who install the skills. Suggested text: "- `bc-seo`: removed from the public skills, which now cover planning, building, reviewing and running software work; website search advice is outside that. The Pi package and the plugins stop shipping it on your next update; a copy installed with `npx skills` stays and gets no more updates (remove it with `npx skills remove -g -a <agent> -y --skill bc-seo`)." and, for `bc-obsidian-markdown`, `bc-obsidian-bases` and `bc-json-canvas`, the same with "Obsidian note formats are outside that" and a pointer to [kepano/obsidian-skills](https://github.com/kepano/obsidian-skills), the upstream these were adapted from. No entry for `herdr` (never a published skill; requirements decision 7). No lint, gate or test checks the changelog's format beyond `release_check.py` (requirements § Evidence, question 5).
    11. Regenerate, in this order: `python3 scripts/lint.py --write-public-skills`, `--write-pi-package`, `--write-plugin-manifests`, `--write-install-packs`, `--write-status`.
    12. Append a `.bc-agent/log.md` entry: `## [2026-12-DD] implement | move note-format, SEO and herdr concepts private`, 1–3 lines naming the five concepts, the three raw sources, the private destination and the precedent `16a87cfb`.
  Done when:
    - `rg -n --hidden -g '!.git' -g '!.bc-agent/log.md' -g '!work/3-done/**' -g '!work/4-dropped/**' -g '!docs/research/**' -g '!work/README.md' -g '!work/*/319-*/**' 'bc-seo|bc-obsidian-markdown|bc-obsidian-bases|bc-json-canvas|"seo"|"json-canvas"|"obsidian-(bases|markdown)"|concepts/herdr|kepano-obsidian-skills|project-b-seo-agents|seo-primary-sources'` prints only lines in `CHANGELOG.md` (the four new Removed entries and older release sections); `rg -n 'concepts/(bc-seo|bc-json-canvas|bc-obsidian|herdr)' docs/research/*.md` prints nothing; `rg -n 'kepano-obsidian-skills|project-b-seo-agents|seo-primary-sources|Agent skill file' docs/research/raw/ingested/CITATIONS.md` prints nothing.
    - `rg -n -i 'herdr' README.md docs/guides/harnesses.md concepts/bc-minimal-solution-ladder/CONCEPT.md` prints nothing (the three prose edits of items 4, 5 and 9 happened; lint does not read prose).
    - Stage this step's changes (`git add -A` when the tree holds nothing else; otherwise by path), rerun the five `--write-*` commands of item 11, then `git diff --exit-code` exits 0 (regeneration changed nothing), and `concepts/public-skills.json` has none of the four names.
    - This snippet prints `[]` (it prints `` skill `bc-seo` disappeared without an alias or CHANGELOG Removed entry `` when an entry is missing):
      `python3 -c "import json,re,subprocess,sys; sys.path.insert(0,'scripts'); import release_check as r; old=set(json.loads(subprocess.run(['git','show','v0.17.0:concepts/public-skills.json'],capture_output=True,text=True,check=True).stdout)['skills']); new=set(json.load(open('concepts/public-skills.json'))['skills']); u=re.search(r'^## \[Unreleased\][^\n]*\n(.*?)(?=^## |\Z)',open('CHANGELOG.md').read(),re.M|re.S).group(1); print(r.removed_skill_problems(old,new,u))"`
    - `python3 scripts/lint.py` reports 0 ERROR.
    - `python3 -m pytest -q scripts/tests/test_deploy_local_skills.py scripts/tests/test_public_skills.py scripts/tests/test_pi_package.py scripts/tests/test_plugin_manifests.py scripts/tests/test_install_packs.py scripts/tests/test_release_check.py scripts/tests/test_lint_skill_documentation.py scripts/tests/test_fresh_install_test.py` passes (or the machine's guarded pytest runner).
    - On the build machine, `python3 scripts/deploy-local-skills.py --dry-run` exits 0 (no "Alias target(s) missing"), and the link-check loop above prints nothing.
  Out of scope: setting the version or cutting a release; README release-tag strings; changing any other concept body; the incidental tool mentions listed in requirements § Out of Scope; historical records.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Local full gate, about 7 min (`.bc-agent/AGENTS.md` Step costs) | 1 | Once on the integrated tree after the last step, by the integrating session; the earlier steps change no file the gate reads except lint's deploy-link checks, which their own Done-when lines run | Yes, with any other items landed in the same batch | Write the `.bc-agent/log.md` entry and the item's Outcome draft |
| CI after the push, 2 min 31 s on Ubuntu (Step costs); the macOS fresh-install job also runs because the push changes install files: unknown | 1 | One push for the batch | Yes, with the batch push | None needed from this item |
| Sync of the private folder to each of the owner's other machines before step 3 deploys there: unknown | 1 per machine | Step 3 must not deploy before the private copies arrive | No | Nothing from step 4: it starts only after step 3 is ticked on every machine. Work on other items |

## Notes

- After this item lands and the other machines pull, their deploy links stay valid (state model, row V); the old alias links remain as working extra names until someone runs `deploy-local-skills.py --uninstall` and a plain deploy on that machine.
- Pushed history and released npm versions keep the bodies; none of them is secret.

## Outcome

