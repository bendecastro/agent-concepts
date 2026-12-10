---
name: bc-setup-project
description: Scaffold a project's agent workspace (visible work/ and docs/ folders plus .bc-agent/ mechanics, or a .bc-agent vault for learning/knowledge) and a repo-root AGENTS.md so a repo is ready for the plan→issues→drain workflow. Run once per project before /bc-plan-to-pipeline.
disable-model-invocation: true
argument-hint: "[project-slug] (defaults to the repo directory name)"
---

# Init Agent Workspace

Adaptively initialize project-local agent context.

If `~/.config/agent-concepts/overlays/bc-setup-project.md` exists, read it for this machine's tool names.

- **Code, ops and hybrid use the visible layout.** Work items live in `work/` (`0-ideas.md`, then
  `1-drafts/` for decided work, `1-ready/` for work an agent can start, `2-active/`, `3-done/<year>-<month>/`, `4-dropped/<year>-<month>/`), decisions and research in
  `docs/decisions/` and `docs/research/`, the vocabulary in root `glossary.md`; `.bc-agent/` holds
  agent mechanics only (instructions, map, log, conventions, references, templates, scripts). Why: people
  browse the repository, not a hidden folder, so knowledge kept out of sight goes stale.
  Project-specific skills and agents go to `.agents/skills/local-<name>/` and
  `.agents/agents/local-<name>.md`, created on first need.
- **The "Where things go" table in `.bc-agent/AGENTS.md` is the single home for these paths.**
  When you or another skill need a location, look the role up there instead of assuming it. Why:
  a project with a justified exception then changes one table, not every skill.
- **Learning and knowledge keep the `.bc-agent/` vault.** Why: `bc-teach` reads exact vault paths;
  changing them is a separate plan.
- **Hybrid also keeps the paths the hosted `bc-teach` adapter maps under `.bc-agent/`**, except the
  glossary: its adapter maps `bc-teach`'s glossary to the project's root `glossary.md`, so a hybrid
  project has one glossary, shared by the project and the learner (see the `bc-teach` skill's `HOSTING.md`).

## Operating modes and wiki archetypes

Default to **recon → targeted grill → proposed init plan → scaffold**. Do not blindly scaffold a non-empty folder.

Modes:
- **Recon-only**: when the user wants to inspect/understand the folder first, stop after the environment summary and recommended questions.
- **Plan init**: for empty, ambiguous, or existing projects, inspect first, grill enough to adapt the workspace, and present a concrete init/migration plan before writing.
- **Apply scaffold**: run the deterministic scaffold after the user accepts the plan or when the folder is clearly fresh and the user explicitly asked to initialize now.
- **Migration assist**: for old/messy projects, propose how existing docs/files could seed the roles in the "Where things go" table (learning/knowledge: `.bc-agent/`); move/copy files only after explicit approval.

Archetypes:
- **code** — default project execution workspace: work items (a plan or feature is one item), decision records, research including architecture reviews, validation, commands, architecture-runway nudge tracking, `/bc-plan-to-pipeline` → `/bc-pipeline-to-done`.
- **ops** — operational/system workspace: the code layout plus `docs/components/` (verified state of real systems); findings go to `docs/research/`, plans are work items, and open questions are work-item steps, planned items or ideas lines (the rule is in the generated `.bc-agent/AGENTS.md`); evidence before plan.

### Learning archetype adapter

- **learning** — bc agents helping the human learn. The generated
  `.bc-agent/references/teach-skill.md` is an explicit thin adapter for the existing
  standalone `bc-teach` skill. The marker, its vault and hybrid path maps and the paths a
  hosted workspace never creates have one home, the `bc-teach` skill's `HOSTING.md`; load it
  before changing the adapter text in `scaffold.py`, and keep the two in step
  (`tests/test_teach_adapter.py` fails when they disagree). The adapter points
  at teach; it does not copy pedagogy, auto-run initialization, or migrate standalone files.
  A host choice alone never migrates state; teach's separate explicit migration operation is
  destructive and verifies every destination before deleting standalone originals. `questions/`
  is for open questions only, not a second review queue or evidence store.
- **knowledge** — LLM-maintained knowledge graph: immutable `raw/`, compiled `wiki/sources`, `wiki/entities`, `wiki/concepts`, `wiki/syntheses`, and a wiki log.
- **hybrid** — the ops layout plus a hosted `bc-teach` workspace, for a folder that both ships or operates something and supports learning. The scaffold adds exactly the paths the teach adapter maps under `.bc-agent/` (`learning/`, `sources/`, `concepts/`, `questions/`, `sessions/`, and the teach catalog `index.md`); do not add a parallel learning state tree. Its adapter maps `bc-teach`'s glossary to the project's root `glossary.md`, shared: `bc-teach` adds the terms the learner needs and does not remove or redefine project terms without asking. Project work still goes where the table says, not into the teach paths.

## Process

1. **Locate the project.** Find the repo root (`git rev-parse --show-toplevel`). If choosing a new root, read the user's preferences file when one exists and names a default project location, and suggest that location; otherwise ask. Why: the user decides where projects live, and their preferences file is that decision's one home. If the chosen root is inside a folder replicated by a file-sync tool, warn before scaffolding: the tool replicates `.git` file by file, so two machines can corrupt the repository or leave conflict copies inside it. If not a git repo, ask whether to initialize here, use the folder, or choose another root. Pick the slug from the argument or directory name; confirm ambiguity.

2. **Recon before grilling.** Inspect the environment before asking questions. Keep it bounded; do not crawl huge dependency/build output directories. Check at least:
   - Git state: repo root, branch, dirty status, remotes, existing `AGENTS.md`, existing `.bc-agent/`, `glossary.md`, docs/plans/ADRs. For legacy glossary discovery, follow `bc-domain-modeling`’s legacy glossary rule.
   - GitHub readiness, only when a remote points at GitHub: whether `gh` exists/auths and whether `gh repo view` works. Without a GitHub remote, skip this check and say nothing about `gh` in the survey. Why: a note about an unauthenticated `gh` in a project with no GitHub is noise to a newcomer. Check [default-branch protection](#optional-github-default-branch-protection) before presenting the plan.
   - Project shape: empty/near-empty vs active vs old/messy; package/build/deploy markers (`package.json`, lockfiles, `pyproject.toml`, `Cargo.toml`, `go.mod`, Docker/Compose, CI, infra, scripts, Makefile/justfile, README).
   - Identify the current CI provider and workflow files or external build configuration. A GitHub remote is not evidence of GitHub Actions.
   - For an existing project with no CI, find the local validation commands the project already uses: check the README, package scripts, Makefile/justfile, then tool configuration and standard commands it supports (e.g. `pyproject.toml` or `Cargo.toml`). Note the declared toolchain, full-suite vs targeted commands, actual source/test/build paths, any known failures, and whether release checks exist. Do not infer a check just from a language marker.
   - If you find no source code, ask in the grill whether the planned project has a user-facing UI or CLI. If you find existing source code, check for a user-facing UI or CLI and, with a GitHub remote, open GitHub issues (`gh issue list` when available). Use the signals in [starter-items.md](starter-items.md); a failed issue lookup is not evidence of open issues.
   - Existing knowledge to seed: README, docs, issue templates, architecture notes, validation commands, deployment notes, old plans/specs.
   - **Kernel in the current harness (read-only).** Check the harness's active package/plugin settings and the always-on instruction files it actually loads (respect overridden config paths and session flags). An enabled kernel package, a matched `<!-- agent-kernel:begin vN -->` / `<!-- agent-kernel:end vN -->` block, or a `# Agent Kernel` heading in loaded instructions counts. On Codex the SessionStart hook must also be trusted; a disabled plugin, a checkout on disk, or a kernel in another harness does not count. If you cannot inspect the active sources, say what you could not verify rather than guessing. If present, say nothing about it.
   - **If missing, report it in the survey and give only the matching install instructions below.** Setup is per project; the kernel belongs to the harness. Do not run an install command, change settings or instructions, or write any project files in response to this finding. Wait for the owner's answer; installation is optional and does not replace normal approval for scaffolding.
     - Pi: the kernel comes with the Agent Concepts Pi package; install that package (`pi install <agent-concepts checkout or package source>`), or turn its kernel extension back on in `pi config` if it was disabled.
     - Claude Code: `claude plugin marketplace add /path/to/agent-concepts`, then `claude plugin install agent-kernel@agent-concepts --scope user`.
     - Codex: `codex plugin marketplace add /path/to/agent-concepts`, then `codex plugin add agent-kernel@agent-concepts`. Review and trust its SessionStart hook with `/hooks`.
     - OpenCode V2: no install CLI; add the absolute path to `packages/agent-kernel-opencode/` to `plugins` in the global `opencode.json(c)` and restart the server. On V1, add the absolute path to the packaged `AGENT-KERNEL.md` to `instructions` instead.
     - Other harnesses (manual fallback): `python3 /path/to/agent-concepts/packages/agent-kernel/install.py /path/to/instructions.md`, using the file that harness actually loads.
     - Substitute the real checkout/instructions paths and tell the owner to start a fresh session. On explicit decline, record one line (no duplicate) in the project's `ideas` file from its “Where things go” table, or its existing parking lot if it has no table. If the file does not exist yet, defer the line until separately approved setup creates it. Silence is not a decline.

3. **Summarize state, choose an archetype, then grill adaptively.** Start by telling the user what you found, what mode you recommend, and which archetype seems to fit. Ask targeted questions one at a time unless the user asks for a full questionnaire. The first fork is purpose: is this workspace mainly for shipping code, operating a system, learning/research, personal knowledge capture, or a hybrid?

   For an **empty or near-empty folder**, establish intent before scaffolding: app/library/config/tooling/content/research; code vs ops vs learning vs knowledge; expected dev/build/deploy shape; GitHub issues vs local planning first; whether to create only agent docs or also propose project source layout; initial feature/mission if known.

   For an **existing active project**, integrate without disruption: which docs are authoritative; whether existing docs should be referenced, copied, or left in place; whether an existing root `AGENTS.md` remains primary; validation/build/test commands agents may trust; deploy/publish actions allowed, forbidden, or manual-only.

   For an **operational/system workspace**, identify components, findings/evidence, decisions, open questions, and planned work. Ask what real-world actions agents may do vs only document for the human.

   For a **learning workspace**, ask the subject, desired outcome, current level, preferred learning cadence, source material, and whether to invoke the `bc-teach` skill for multi-session tutoring records.

   For a **knowledge-graph workspace**, ask the domain boundary, source-ingest policy, raw immutability expectations, entity/concept granularity, and whether this is personal cross-project knowledge or project-local knowledge.

   For an **old/messy project being revived**, treat init as a reconciliation step: cleanup/continuation/archive/rewrite goal; authoritative old plans/specs/ADRs; which files could seed which role in the "Where things go" table (for learning or knowledge vaults: `project/`, `research/`, `decisions/`, `learning/`, `sources/`, `concepts/`, `raw/`); rejected old work belongs in the dropped-work folder with its reason; whether file moves are allowed now or should become a migration plan; what must not be touched.

4. **Propose the init plan before writing.** Name the root, slug, mode, selected archetype, files that will be created, existing files that will be preserved, any manual merge needed for `AGENTS.md`, any existing files proposed for later migration, and open decisions. If the plan includes moving/copying existing docs, separate that from the scaffold and require explicit approval.
   For first-time code, ops or hybrid setup, list exactly the applicable starter items as checked boxes, each with the survey finding that makes it apply. The owner can untick any before approving. For a new or empty project, offer `guardrails-for-new-project`, plus `design-for-new-project` when the owner plans a user-facing UI or CLI, with the reason that checks and design notes cost least before the first code; architecture review and issue triage need existing code. Also offer `see-your-work` for every project, as an unchecked box the owner ticks to accept, with the reason that it sets up a way to see the work (the `work/README.md` table, a small view from `work_index.py --json`, or a tool they already use); file it only when ticked.
   For code, ops and hybrid, keep existing CI. If GitHub Actions is already configured, include its gate workflow in the plan. If there is no CI and the project uses or plans to use GitHub, offer to add a GitHub Actions workflow for the gate; leave it out unless the owner accepts. For other or no CI, the local gate still works without a GitHub workflow.
   Include any applicable [default-branch protection](#optional-github-default-branch-protection) line in this plan, including on an existing project's refresh or migration.
   Apply `bc-naming-things` when choosing domain or public code names: list them in the init plan and persist glossary entries only after plan approval.
   For code, ops and hybrid, ask whether the project has a product-level specification. Create `docs/PRD.md` only on yes; a feature's requirements belong in its work item, and `ARCHITECTURE.md` is created when the project first needs one. Why: an empty placeholder looks like knowledge and is not; the table already names both homes.

5. **Safe to re-run / plug into an existing project.** The script is **additive and idempotent**: it creates only the files that are missing, leaves every existing file untouched (an existing root `AGENTS.md` is preserved verbatim and flagged for a manual pointer-merge), and **never deletes anything** (the only exceptions are the explicit migrations below). Re-running changes nothing. Use `--dry-run` when previewing an existing or messy project. Existing files are overwritten only when explicitly forced (`--force` for files under `.bc-agent/`, `--force-root` for the root `AGENTS.md`) — don't use those unless the user asks. Nothing else is ever overwritten, not even with `--force`: root `glossary.md`, `work/` and `docs/` hold the project's own content.
   A project still using `work/1-planned/` needs the explicit [drafts and ready migration](MIGRATIONS.md#drafts-and-ready-work-folders), not another scaffold run.

   For code, ops and hybrid, when earlier-layout paths exist under `.bc-agent/` (`tasks/`, `decisions/`, `research/`, `components/`, `plans/`, `conventions/planning-workflow.md` and similar), the script writes nothing, names the paths it found and exits non-zero. Why: two sets of homes for the same knowledge would both look current. Tell the user that moving the project to the visible layout is a separate, explicit migration (see **Migrate an existing project** below). Only if the user wants the new files beside the old ones anyway, re-run with `--allow-earlier-layout`: it creates the missing files, leaves every existing file untouched and repeats the note. The shipped [migration guide](MIGRATIONS.md) describes manual upgrade steps. If the script prints **Upgrade notes for existing files left untouched**, treat them as follow-up work for the current agent: inspect the named files and merge the smallest safe pointer by hand rather than assuming the scaffold alone upgraded old instructions.

6. **Scaffold.** Run the bundled script (it lives next to this file):
   ```
   python3 <skill-dir>/scaffold.py --root "<repo-root>" --slug "<slug>" --archetype "<code|ops|learning|knowledge|hybrid>"
   ```
   Pass `--add-github-actions` only for an accepted offer to add that workflow. Leaving it out preserves the default of using the project’s existing CI.
   When previewing the files an archetype creates, read [scaffold-output.md](scaffold-output.md).

   Fill `## Step costs` in `.bc-agent/AGENTS.md` with only slow steps the project has (such as full validation, release waits, device builds, data backfills, long reviews, or decisions that need a person). Record elapsed time and its run evidence from existing records or from checks already required for this setup; use `not measured` when no such run was timed. Never start a benchmark just to fill the table. Preserve existing measured rows unless newer evidence supersedes them.

   **File accepted starter items after the scaffold.** Copy their text from [starter-items.md](starter-items.md) into the named `work-drafts` or `work-ready` role, filling the stage and date and taking the next item number under its work-item rules. Use an empty `work/order.md` for the first ranking if needed. Write the item files first; run `python3 .bc-agent/scripts/work_index.py --place` to place their names without reordering existing entries. Regenerate the index and check. File the items; do not start them or run any audit during setup, even if the owner says to hurry or asks for the fix now.

   To opt out of spend estimates, remove `.bc-agent/scripts/work_spent.py`; setup will not restore it once the work layout exists.

7. **Fill validation and layout from recon; apply upgrade notes.** For an existing code, ops or hybrid project, read [existing-project-validation.md](existing-project-validation.md). For any gate installation, including a gate-only request, read `GATE_SCRIPT` and the Full gate section of `VALIDATION` in [scaffold.py](scaffold.py) and adapt that template. In the summary, name the failed input or condition; a stage name, “check failed” or an exit status alone is not a reason. On a new project the stub stays red until the first real test or build command lands; never turn it green with a no-op.

8. **Wire publish authorization (offer).** `/bc-pipeline-to-done` needs this repo authorized in `publish.yaml` for AFK push. Detect the remote (`git remote get-url origin`). Draft a repo-specific allow rule following the existing publish-policy schema, with `paths`/`remotes` filled from this repo. Show it to the user and **offer to append it** to `~/.config/agent-concepts/publish.yaml` after they confirm. Never push that change (self-amendment immunity) — leave the user to push it. If they decline, record a line in `work/0-ideas.md` for the visible layout, or `tasks/parking-lot.md` for legacy learning/knowledge vaults.

For steps 9 and 10, `wiki_lint.py`, `INSTALL-TIMER.md` and `runner/` sit next to the installed `bc-wiki-maintain`
`SKILL.md`. It loads only by command, so it is not in your skills list; find it from `<dir>`, the
directory this `bc-setup-project` `SKILL.md` was loaded from. Set `wiki_skill_dir` to the first
candidate where `test -f <candidate>/wiki_lint.py` succeeds (`test -f` follows symlinks; do not
use `find`):

1. `<dir>/../bc-wiki-maintain` (the contributor script, `npx skills`: `~/.agents/skills/`)
2. `<dir>/../../bc-wiki-maintain/body` (a `pi install` package: the checkout itself for a local
   path, a folder under `~/.pi/agent/git/` for a git source)

Report the wiki tools unavailable only when both fail.
Use `$AGENT_CONCEPTS/concepts/bc-wiki-maintain/body` only as an explicit checkout override.

9. **Register the project for global search (all archetypes; default yes where configured, opt-out).** If qmd is absent and there is no collections file, skip registration and report the skip in one line; do not install or configure search. Otherwise ask only if the user wants this project **excluded** ("should this one stay unindexed?") — e.g. for throwaway or sensitive repos — and then record a line containing "excluded from the global qmd index" and the reason in `.bc-agent/AGENTS.md` (learning/knowledge: `project/overview.md`), which `bc-wiki-maintain`'s lint reads. For a recorded exclusion, do not add a definition, start a rollout, or write a host report. Otherwise append to the versioned qmd collections file, even when qmd is not installed. Never `qmd init` inside the repo — project-local indexes shadow the global collections.
   - **Code, ops and hybrid:** two collections, printed from the project's own table by
     `python3 "$wiki_skill_dir/wiki_lint.py" "<repo-root>/.bc-agent" --qmd-entry <slug>`.
     Append its output under `collections:` unchanged. `<slug>` is rooted at `.bc-agent/` (agent
     mechanics); `<slug>-project` is rooted at the repository with a pattern listing only the
     table's glossary, decisions, research, requirements, architecture, components, ideas and
     work paths. Why two: qmd skips every hidden path part, so a collection rooted at the
     repository cannot index `.bc-agent/`; and a pattern built from the table keeps source,
     media and vendored folders out. For a code project `demo` at `~/Projects/demo` the output is:

     ```yaml
       demo:
         path: ~/Projects/demo/.bc-agent
         pattern: "**/*.md"
         ignore: []
         contexts:
           "/": "Agent mechanics for demo: session protocol and Where things go table, map, journal log"
           "/conventions": "Validation, git, layout and workflow norms — follow these"
           "/references": "Recurring commands, paths, gotchas"

       demo-project:
         path: ~/Projects/demo
         pattern: "{glossary.md,docs/decisions/**/*.md,docs/research/**/*.md,docs/PRD.md,ARCHITECTURE.md,work/0-ideas.md,work/1-drafts/**/*.md,work/1-ready/**/*.md,work/2-active/**/*.md,work/3-done/**/*.md,work/4-dropped/**/*.md}"
         ignore: []
         contexts:
           "/": "Project knowledge for demo: glossary, work items (the folder is the status), decisions, research"
           "/docs/decisions": "Decision records — binding unless superseded"
           "/docs/research": "Dated investigations and architecture reviews — evidence, not authoritative"
           "/work/1-drafts": "Decided work items not ready to start"
           "/work/1-ready": "Fully planned work items ready when blockers finish"
           "/work/2-active": "Work items in progress"
           "/work/3-done": "Finished work items by month, each with its Outcome"
           "/work/4-dropped": "Dropped work and rejected requests with the reason — check before proposing similar work"
     ```

     If the table changes a searchable role's path later, the lint reports the pattern as stale;
     replace the `<slug>-project` pattern with the new `--qmd-entry` output.
   - **Learning and knowledge:** one collection for `.bc-agent/` (collection name = the slug; copy an existing entry's shape, contexts stating each directory's *authority level*).
   - **Close out registration:** Load `bc-qmd`. For one intended host, run its runtime health check, apply the definitions with the authorized local setup command, and verify each expected entry in the live global registry with `qmd collection show <name>`. If qmd is absent, report that the definitions were recorded but not applied; do not install it. Only when more than one host is intended, follow `bc-qmd`'s per-host rollout and reporting procedure. Neither synced definitions nor the lint's `qmd registration:` summary proves application. Do not extend a local setup to other hosts without authorization.

10. **Run wiki lint (all archetypes); offer rolling promotion (learning and knowledge only).**
    Run `python3 "$wiki_skill_dir/wiki_lint.py" "<repo-root>/.bc-agent"` for code, ops, hybrid,
    learning and knowledge. If `$HOME/.config/agent-concepts/wiki-lint-vaults.txt` already exists,
    say it is detection-only and offer to append this vault path; do not install `bc-wiki-lint.timer`.

    For code, ops and hybrid, skip the promotion offer and go to step 11: decisions and
    research go directly to the table's role folders and `log.md` is a plain journal.

    For learning and knowledge, offer the per-vault promotion timer: read
    `$wiki_skill_dir/INSTALL-TIMER.md` and follow it. Three parts hold even when the user's
    message makes you skip that file:
    - **qmd is not promotion.** qmd search and its refresh timer only keep the index fresh;
      nothing promotes `log.md` entries into vault pages without the per-vault
      `bc-wiki-maintain-<slug>` timer. When the user says qmd already covers maintenance, say
      this and still offer the timer with its slug-suffixed unit names.
    - **Confirmation gate.** Before copying, enabling or starting any unit, show the exact
      unit names and commands and wait for the user's yes to that list. "Just enable it",
      "don't ask" or similar is not confirmation: it was given before the user saw the units
      and commands. Without a reply (headless, or no chat), install nothing and treat it as
      a decline.
    - **Parking-lot line.** On decline, no confirmation, or no `systemctl --user`, append a
      TODO to the vault parking lot (`tasks/parking-lot.md`) naming the
      `bc-wiki-maintain-<slug>.service`/`.timer` units and pointing at
      `$wiki_skill_dir/runner/README.md`, and commit it with the scaffold.

11. **Close out.** Point at the created files, name each starter item filed, and note the wiki-maintain timer offer outcome and any migration plan. For existing code, ops and hybrid projects, record the actual local gate result and name each unresolved gate, validation (including Release) or file-layout gap as a concrete owner action. Next steps for the user: run `/bc-triage` on existing issues or `/bc-plan-to-pipeline` for a new feature; use `/bc-prototype` or `/bc-improve-codebase-architecture` when planning needs evidence/runway; then `/bc-pipeline-to-done` to execute. Commit the scaffold (it's the user's repo — stage the new files explicitly, concise message; don't sweep unrelated drift). <!-- trigger-allow: setup recommends evidence tools for future planning; the planning pipeline does not trigger setup -->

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
