---
name: bc-setup-project
description: Scaffold a project's agent workspace (visible work/ and docs/ folders plus .bc-agent/ mechanics, or a .bc-agent vault for learning/knowledge) and a repo-root AGENTS.md so a repo is ready for the plan→issues→drain workflow. Run once per project before /bc-draft-to-ready.
disable-model-invocation: true
argument-hint: "[project-slug] (defaults to the repo directory name)"
---

# Init Agent Workspace

Adaptively initialize project-local agent context.

If `~/.config/agent-concepts/overlays/bc-setup-project.md` exists, read it for this machine's tool names.

- **Code, ops and hybrid use the visible layout.** Work items live in `work/` (`0-ideas.md`, then
  `1-shelved/` for work the owner sets aside outside routine planning ([upgrade](MIGRATIONS.md#shelved-work)),
  `1-drafts/` for drafts, `1-ready/` for work an agent can start, `2-active/`, `3-done/<year>-<month>/`, `4-dropped/<year>-<month>/`), decisions and research in
  `docs/decisions/` and `docs/research/`, the vocabulary in `docs/glossary.md`; `.bc-agent/` holds
  agent mechanics only (instructions, map, log, conventions, references, templates, scripts) and git-ignored session handoffs. Why: people
  browse the repository, not a hidden folder, so knowledge kept out of sight goes stale.
  Project-specific skills and agents go to `.agents/skills/local-<name>/` and
  `.agents/agents/local-<name>.md`, created on first need.
- **The "Where things go" table in `.bc-agent/AGENTS.md` is the single home for these paths.**
  When you or another skill need a location, look the role up there instead of assuming it. Why:
  a project with a justified exception then changes one table, not every skill.
- **Learning and knowledge keep the `.bc-agent/` vault.** Why: `bc-teach` reads exact vault paths;
  changing them is a separate plan.
- **Hybrid also keeps the paths the hosted `bc-teach` adapter maps under `.bc-agent/`**, except the
  glossary: its adapter maps `bc-teach`'s glossary to the project's `docs/glossary.md`, so a hybrid
  project has one glossary, shared by the project and the learner (see the `bc-teach` skill's `HOSTING.md`).

## Operating modes and wiki archetypes

Default to **recon → targeted grill → proposed init plan → scaffold**. Do not blindly scaffold a non-empty folder.

Modes:
- **Recon-only**: when the user wants to inspect/understand the folder first, stop after the environment summary and recommended questions.
- **Plan init**: for empty, ambiguous, or existing projects, inspect first, grill enough to adapt the workspace, and present a concrete init/migration plan before writing.
- **Apply scaffold**: run the deterministic scaffold after the user accepts the plan or when the folder is clearly fresh and the user explicitly asked to initialize now.
- **Migration assist**: for old/messy projects, propose how existing docs/files could seed the roles in the "Where things go" table (learning/knowledge: `.bc-agent/`); move/copy files only after explicit approval.

Archetypes:
- **code** — default project execution workspace: work items (a plan or feature is one item), decision records, research including architecture reviews, validation, commands, architecture-runway nudge tracking, `/bc-draft-to-ready` → `/bc-ready-to-done`.
- **ops** — operational/system workspace: the code layout plus `docs/components/` (verified state of real systems); findings go to `docs/research/`, plans are work items, and open questions are work-item steps, planned items or ideas lines (the rule is in the generated `.bc-agent/AGENTS.md`); evidence before plan.

### Learning archetype adapter

- **learning** — bc agents helping the human learn. The generated
  `.bc-agent/references/teach-skill.md` is an explicit thin adapter for the existing
  standalone `bc-teach` skill. The marker, its vault and hybrid path maps and the paths a
  hosted workspace never creates have one home, the `bc-teach` skill's `HOSTING.md`; load it
  before changing the adapter text in `scaffold.py`, and keep the two in step. The adapter points
  at teach; it does not copy pedagogy, auto-run initialization, or migrate standalone files.
  A host choice alone never migrates state; teach's separate explicit migration operation is
  destructive and verifies every destination before deleting standalone originals. `questions/`
  is for open questions only, not a second review queue or evidence store.
- **knowledge** — LLM-maintained knowledge graph: immutable `raw/`, compiled `wiki/sources`, `wiki/entities`, `wiki/concepts`, `wiki/syntheses`, and a wiki log.
- **hybrid** — the ops layout plus a hosted `bc-teach` workspace, for a folder that both ships or operates something and supports learning. The scaffold adds exactly the paths the teach adapter maps under `.bc-agent/` (`learning/`, `sources/`, `concepts/`, `questions/`, `sessions/`, and the teach catalog `index.md`); do not add a parallel learning state tree. Its adapter maps `bc-teach`'s glossary to the project's `docs/glossary.md`, shared: `bc-teach` adds the terms the learner needs and does not remove or redefine project terms without asking. Project work still goes where the table says, not into the teach paths.

## Process

1. **Locate the project.** Find the repo root (`git rev-parse --show-toplevel`). If choosing a new root, read the user's preferences file when one exists and names a default project location, and suggest that location; otherwise ask. Why: the user decides where projects live, and their preferences file is that decision's one home. If the chosen root is inside a folder replicated by a file-sync tool, warn before scaffolding: the tool replicates `.git` file by file, so two machines can corrupt the repository or leave conflict copies inside it. If not a git repo, ask whether to initialize here, use the folder, or choose another root. Pick the slug from the argument or directory name; confirm ambiguity.

2. **Recon before grilling.** Inspect the environment before asking questions. Keep it bounded; do not crawl huge dependency/build output directories. Check at least:
   - Git state: repo root, branch, dirty status, remotes, existing `AGENTS.md`, existing `.bc-agent/`, `docs/glossary.md` or root `glossary.md`, docs/plans/ADRs. For legacy glossary discovery, follow `bc-domain-modeling`’s legacy glossary rule.
   - GitHub readiness, only when a remote points at GitHub: whether `gh` exists/auths and whether `gh repo view` works. Without a GitHub remote, skip this check and say nothing about `gh` in the survey. Why: a note about an unauthenticated `gh` in a project with no GitHub is noise to a newcomer. Check [default-branch protection](#optional-github-default-branch-protection) before presenting the plan.
   - Project shape: empty/near-empty vs active vs old/messy; package/build/deploy markers (`package.json`, lockfiles, `pyproject.toml`, `Cargo.toml`, `go.mod`, Docker/Compose, CI, infra, scripts, Makefile/justfile, README).
   - Identify the current CI provider and workflow files or external build configuration. A GitHub remote is not evidence of GitHub Actions.
   - For an existing project with no CI, find the local validation commands the project already uses: check the README, package scripts, Makefile/justfile, then tool configuration and standard commands it supports (e.g. `pyproject.toml` or `Cargo.toml`). Note the declared toolchain, full-suite vs targeted commands, actual source/test/build paths, any known failures, and whether release checks exist. Do not infer a check just from a language marker.
   - If the project plans new code, ask in the grill whether it will have a user-facing UI or CLI. If you find existing source code, check for a user-facing UI or CLI and, with a GitHub remote, open GitHub issues (`gh issue list` when available). Use the signals in [starter-items.md](starter-items.md); a failed issue lookup is not evidence of open issues.
   - Existing knowledge to seed: README, docs, issue templates, architecture notes, validation commands, deployment notes, old plans/specs.
   - **Kernel in the current harness (read-only).** Check the harness's active package/plugin settings and the always-on instruction files it actually loads (respect overridden config paths and session flags). An enabled kernel package, a matched `<!-- agent-kernel:begin vN -->` / `<!-- agent-kernel:end vN -->` block, or a `# Agent Kernel` heading in loaded instructions counts. On Codex the SessionStart hook must also be trusted; a disabled plugin, a checkout on disk, or a kernel in another harness does not count. If you cannot inspect the active sources, say what you could not verify rather than guessing. If present, say nothing about it.
   - **If missing, report it once in the survey, with only the matching install instructions below.** Setup is per project; the kernel belongs to the harness and is optional. Do not run an install command, change settings or instructions, or write any project files in response to this finding. Whatever the owner answers, setup goes on, and scaffolding still needs its normal approval.
     - Pi: `pi install npm:agent-concepts`, the package with every skill and the kernel. If it is already installed, turn its kernel extension back on in `pi config`. For the kernel alone, use the "Other harnesses" command with `~/.pi/agent/AGENTS.md`.
     - Claude Code: `claude plugin marketplace add bendecastro/agent-concepts#v<version>`, then `claude plugin install agent-kernel@agent-concepts --scope user`. <!-- standalone-allow: optional kernel install offer -->
     - Codex: `codex plugin marketplace add bendecastro/agent-concepts --ref v<version>`, then `codex plugin add agent-kernel@agent-concepts`. Review and trust its SessionStart hook with `/hooks`. <!-- standalone-allow: optional kernel install offer -->
     - OpenCode: use the "Other harnesses" command with `~/.config/opencode/AGENTS.md`, then restart the server.
     - Other harnesses: `npx -y agent-concepts kernel install <instructions-file>`, naming the file that harness actually loads (needs Node.js and Python 3.9 or later; not Windows).
     - `<version>` is the newest release, printed by `npm view agent-concepts version`. Tell the owner to start a fresh session after installing. If they accept, give them the commands to run themselves. If they decline, write no note about it, now or after the scaffold: a project without the kernel is a normal one.

3. **Summarize state, choose an archetype, then grill adaptively.** Start by telling the user what you found, what mode you recommend, and which archetype seems to fit. Ask targeted questions one at a time unless the user asks for a full questionnaire. The first fork is purpose: is this workspace mainly for shipping code, operating a system, learning/research, personal knowledge capture, or a hybrid?

   For an **empty or near-empty folder**, establish intent before scaffolding: app/library/config/tooling/content/research; code vs ops vs learning vs knowledge; expected dev/build/deploy shape; GitHub issues vs local planning first; whether to create only agent docs or also propose project source layout; initial feature/mission if known.

   For an **existing active project**, integrate without disruption: which docs are authoritative; whether existing docs should be referenced, copied, or left in place; whether an existing root `AGENTS.md` remains primary; validation/build/test commands agents may trust; deploy/publish actions allowed, forbidden, or manual-only.

   For an **operational/system workspace**, identify components, findings/evidence, decisions, open questions, and planned work. Ask what real-world actions agents may do vs only document for the human.

   For a **learning workspace**, ask the subject, desired outcome, current level, preferred learning cadence, source material, and whether to invoke the `bc-teach` skill for multi-session tutoring records.

   For a **knowledge-graph workspace**, ask the domain boundary, source-ingest policy, raw immutability expectations, entity/concept granularity, and whether this is personal cross-project knowledge or project-local knowledge.

   For an **old/messy project being revived**, treat init as a reconciliation step: cleanup/continuation/archive/rewrite goal; authoritative old plans/specs/ADRs; which files could seed which role in the "Where things go" table (for learning or knowledge vaults: `project/`, `research/`, `decisions/`, `learning/`, `sources/`, `concepts/`, `raw/`); rejected old work belongs in the dropped-work folder with its reason; whether file moves are allowed now or should become a migration plan; what must not be touched.

4. **Propose the init plan before writing.** For Claude Code, include a relative `CLAUDE.md` symlink to `AGENTS.md` in the proposal if that entry is missing, so both read one file. Name the root, slug, mode, selected archetype, files that will be created, existing files that will be preserved, any manual merge needed for `AGENTS.md`, any existing files proposed for later migration, and open decisions. If the plan includes moving/copying existing docs, separate that from the scaffold and require explicit approval.
   For first-time code, ops or hybrid setup, propose only starter items supported by the survey using [starter-items.md](starter-items.md). Show each as an unchecked option with the survey finding and why the work would help. Source code alone is not a reason to propose or preselect an item. Propose `see-your-work` if the survey shows a need for a view beyond the item files. Choosing none is valid; approving setup is not approval of any starter item.
   For code, ops and hybrid, keep existing CI. If GitHub Actions is already configured, include its gate workflow in the plan. If there is no CI and the project uses or plans to use GitHub, offer to add a GitHub Actions workflow for the gate; leave it out unless the owner accepts. For other or no CI, the local gate still works without a GitHub workflow.
   For indexed setup or migration, offer [Sequence coordination](MIGRATIONS.md#sequence-coordination) separately: leave unmarked, standalone for one local writer, or managed for a shared dashboard. Before an approved enrollment read that procedure. A refresh, force, staged migration or request to run work never opts in. Leave the marker commit to the owner; register only after verifying that commit.

   Include any applicable [default-branch protection](#optional-github-default-branch-protection) line in this plan, including on an existing project's refresh or migration.
   Apply `bc-naming-things` when choosing domain or public code names: list them in the init plan and persist glossary entries only after plan approval.
   For code, ops and hybrid, ask whether the project has a product-level specification. Create `docs/PRD.md` only on yes; a feature's requirements belong in its work item, and `ARCHITECTURE.md` is created when the project first needs one. Why: an empty placeholder looks like knowledge and is not; the table already names both homes.

5. **Safe to re-run / plug into an existing project.** The script is **additive and idempotent**: it creates only the files that are missing, leaves every existing file untouched (an existing root `AGENTS.md` is preserved verbatim and flagged for a manual pointer-merge), and **never deletes anything** (the only exceptions are the explicit migrations below). An existing root `glossary.md` stays in use instead of creating a second glossary. Use `--dry-run` when previewing an existing or messy project. Existing files are overwritten only when explicitly forced (`--force` for files under `.bc-agent/`, `--force-root` for a root `AGENTS.md` without a coordination marker) — don't use those unless the user asks. Nothing else is ever overwritten, not even with `--force`: `docs/glossary.md`, `work/` and `docs/` hold the project's own content.
   If setup offers to move a root glossary, ask the owner before passing `--move-glossary`. Without explicit consent, keep it in place. See [Move the root glossary](MIGRATIONS.md#move-the-root-glossary).
   Before introducing external waits in an existing project, follow [Cross-project blockers](MIGRATIONS.md#cross-project-blockers); additive setup does not upgrade existing files.
   Before proposing indexed carry-on rules, read `work-entry.md` in the installed sibling `bc-handoff`. If missing, request the current `bc-setup-project` pack; don't substitute pickup. For existing instructions offer the [reviewed entry edit](MIGRATIONS.md#indexed-work-entry), never apply it silently.

   A project still using `work/1-planned/` needs the explicit [drafts and ready migration](MIGRATIONS.md#drafts-and-ready-work-folders), not another scaffold run.

   For code, ops and hybrid, when earlier-layout paths exist under `.bc-agent/` (`tasks/`, `decisions/`, `research/`, `components/`, `plans/`, `conventions/planning-workflow.md` and similar), the script writes nothing, names the paths it found and exits non-zero. Why: two sets of homes for the same knowledge would both look current. Tell the user that moving the project to the visible layout is a separate, explicit migration (see **Migrate an existing project** below). Only if the user wants the new files beside the old ones anyway, re-run with `--allow-earlier-layout`: it creates the missing files, leaves every existing file untouched and repeats the note. The shipped [migration guide](MIGRATIONS.md) describes manual upgrade steps. If the script prints **Upgrade notes for existing files left untouched**, treat them as follow-up work for the current agent: inspect the named files and merge the smallest safe pointer by hand (for indexed entry, only after review) rather than assuming the scaffold alone upgraded old instructions.

6. **Scaffold.** Run the bundled script (it lives next to this file):
   ```
   python3 <skill-dir>/scaffold.py --root "<repo-root>" --slug "<slug>" --archetype "<code|ops|learning|knowledge|hybrid>"
   ```
   Pass `--add-github-actions` only for an accepted offer to add that workflow. Leaving it out preserves the default of using the project’s existing CI.
   When previewing the files an archetype creates, read [scaffold-output.md](scaffold-output.md).

   Fill `## Step costs` in `.bc-agent/AGENTS.md` with only slow steps the project has (such as full validation, release waits, device builds, data backfills, long reviews, or decisions that need a person). Record elapsed time and its run evidence from existing records or from checks already required for this setup; use `not measured` when no such run was timed. Never start a benchmark just to fill the table. Preserve existing measured rows unless newer evidence supersedes them.

   **File accepted starter items after the scaffold.** Copy their text from [starter-items.md](starter-items.md) into the named `work-drafts` or `work-ready` role, filling the stage and date and taking the next item number under its work-item rules. Use an empty `work/order.md` for the first ranking if needed. Write the item files first; run `python3 .bc-agent/scripts/work_index.py --place` to place their names without reordering existing entries. Regenerate the index and check. File the items; do not start them or run any audit during setup, even if the owner says to hurry or asks for the fix now.

   To opt out of spend estimates, remove `.bc-agent/scripts/work_spent.py`; setup will not restore it once the work layout exists.

7. **Fill validation and layout from recon; apply upgrade notes.** For an existing code, ops or hybrid project, read [existing-project-validation.md](existing-project-validation.md). For any gate installation, including a gate-only request, read `GATE_SCRIPT` and the Full gate section of `VISIBLE_VALIDATION` in [scaffold.py](scaffold.py) and adapt that template. In the summary, name the failed input or condition; a stage name, “check failed” or an exit status alone is not a reason. On a new project the stub stays red until the first real test or build command lands; never turn it green with a no-op.

8. **Wire publish authorization (offer).** `/bc-ready-to-done` needs this repo authorized in `publish.yaml` for AFK push. Detect the remote (`git remote get-url origin`). Draft a rule for this repo and branch. Use the existing schema or, for a first policy, fill in `version: 1`, `default: deny` and `rules: [{id: push, scope: {paths: ["<absolute root>"], remotes: ["<origin>"]}, branches: ["<branch>"], allow: [git_push], when: [after_agent_commit, only_agent_authored_changes]}]` on separate lines. Show it to the user and **offer to append it** to `~/.config/agent-concepts/publish.yaml` after they confirm. Never push that change (self-amendment immunity) — leave the user to push it. If they decline, record a line in `work/0-ideas.md` for the visible layout, or `tasks/parking-lot.md` for legacy learning/knowledge vaults.

For step 9, `wiki_lint.py`, `INSTALL-TIMER.md` and `runner/` sit next to the installed `bc-wiki-maintain`
`SKILL.md`. It loads only by command, so it is not in your skills list; find it from `<dir>`, the
directory this `bc-setup-project` `SKILL.md` was loaded from. Set `wiki_skill_dir` to the first
candidate where `test -f <candidate>/wiki_lint.py` succeeds (`test -f` follows symlinks; do not
use `find`):

1. `<dir>/../bc-wiki-maintain` (the contributor script, `npx skills`: `~/.agents/skills/`)
2. `<dir>/../../bc-wiki-maintain/body` (a `pi install` package: the checkout itself for a local
   path, a folder under `~/.pi/agent/git/` for a git source)

Report the wiki tools unavailable only when both fail.
Use `$AGENT_CONCEPTS/concepts/bc-wiki-maintain/body` only as an explicit checkout override. <!-- standalone-allow: optional override -->

9. **Run wiki lint (all archetypes); offer rolling promotion (learning and knowledge only).**
    Run `python3 "$wiki_skill_dir/wiki_lint.py" "<repo-root>/.bc-agent"` for code, ops, hybrid,
    learning and knowledge. If `$HOME/.config/agent-concepts/wiki-lint-vaults.txt` already exists,
    say it is detection-only and offer to append this vault path; do not install `bc-wiki-lint.timer`.

    For code, ops and hybrid, skip the promotion offer and go to step 10: decisions and
    research go directly to the table's role folders and `log.md` is a plain journal.

    For learning and knowledge, offer the per-vault promotion timer: read
    `$wiki_skill_dir/INSTALL-TIMER.md` and follow it. Three parts hold even when the user's
    message makes you skip that file:
    - **Search is not promotion.** Searching a vault only finds pages; nothing promotes
      `log.md` entries into vault pages without the per-vault
      `bc-wiki-maintain-<slug>` timer. When the user says search already covers maintenance, say
      this and still offer the timer with its slug-suffixed unit names.
    - **Confirmation gate.** Before copying, enabling or starting any unit, show the exact
      unit names and commands and wait for the user's yes to that list. "Just enable it",
      "don't ask" or similar is not confirmation: it was given before the user saw the units
      and commands. Without a reply (headless, or no chat), install nothing and treat it as
      a decline.
    - **Record the choice once.** On decline, no confirmation, or no `systemctl --user`,
      record one line in the vault's `log.md` saying why the timer was not installed, and
      commit it with the scaffold. This is a setup decision, not a parking-lot TODO.

10. **Close out.** Point at the created files, name each starter item filed, and note the wiki-maintain timer offer outcome and any migration plan. For existing code, ops and hybrid projects, record the actual local gate result and name each unresolved gate, validation (including Release) or file-layout gap as a concrete owner action. Optional next steps (each command comes with its same-named Agent Concepts pack or the full install): `/bc-idea-to-draft` on existing ideas and issues or `/bc-draft-to-ready` for a new feature; `/bc-prototype` or `/bc-improve-codebase-architecture` when planning needs evidence/runway; then `/bc-ready-to-done` to execute. Commit the scaffold (it's the user's repo — stage the new files explicitly, concise message; don't sweep unrelated drift). <!-- trigger-allow: setup recommends evidence tools for future planning; the planning pipeline does not trigger setup -->

## Optional GitHub default-branch protection

For new setup, refresh and migration alike, an absent GitHub remote or unavailable authenticated `gh` means **no branch-protection text**. Leave it out of the survey, plan and closeout, including any list of skipped or inapplicable actions.

Otherwise, use the GitHub remote's `<owner>/<repo>` and check `gh api repos/<owner>/<repo>/rulesets` before the plan. Fetch `gh api repos/<owner>/<repo>/rulesets/<id>` as needed to verify that an active branch ruleset covers the default branch (including exclusions), has no bypass actors, and includes both `non_fast_forward` and `deletion`. If it does, put “The default branch is already protected against force pushes and deletion, with no bypass.” in the survey findings and end this step. Make no offer and omit the resolved option from the rest of the plan and closeout. If the check fails or the result is inconclusive, report that in one line and do not offer a write.

If no such ruleset exists, include one **unchecked** opt-in line in the plan: “Protect the GitHub default branch from force pushes and deletion, with no bypass; direct pushes still work (teams can separately choose required pull requests or status checks).” Do not ask a separate question after scaffolding. Approving the overall plan or asking to initialize now is not consent to this action: only apply it if the owner ticks or explicitly accepts that line.

After consent, run this once, substituting the repository from the plan:

```sh
gh api --method POST "repos/<owner>/<repo>/rulesets" --input - <<'JSON'
{"name":"protect default branch","target":"branch","enforcement":"active","conditions":{"ref_name":{"include":["~DEFAULT_BRANCH"],"exclude":[]}},"rules":[{"type":"non_fast_forward"},{"type":"deletion"}]}
JSON
```

On HTTP 403, report GitHub's message in one line: call it a plan limit only if the message says so (such as “Upgrade to GitHub Pro”); otherwise report missing admin rights. Report any other failure in one line. Do not retry or fail setup over this optional action.

## Migrate an existing project

Include the [default-branch protection](#optional-github-default-branch-protection) check and applicable plan line even when going straight to a migration preview.

For projects already using visible `work/1-planned/`, follow [Drafts and ready work folders](MIGRATIONS.md#drafts-and-ready-work-folders). The migration mode previews by default; `--apply` stages, never commits.

For code, ops or hybrid projects moving from the earlier `.bc-agent/` vault to the visible layout, read [migrate-existing-project.md](migrate-existing-project.md) first. Migration no longer adds a GitHub Actions workflow unless the project already has Actions configured or you pass `--add-github-actions` for an accepted offer.

## Notes
- The project workspace is separate from the personal `~/Wiki`.
- If the repo already has a root `AGENTS.md`, the script preserves it — merge in the "read `.bc-agent/AGENTS.md` first" pointer rather than clobbering hand-written instructions.
