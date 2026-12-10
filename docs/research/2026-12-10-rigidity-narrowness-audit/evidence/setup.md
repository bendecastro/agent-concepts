# bc-setup-project rigidity audit

### 1. Scaffolded CI: GitHub Actions is not an optional adapter
Kind: narrow
Where: `concepts/bc-setup-project/body/scaffold.py:2132–2133` > "`\"scripts/gate\": GATE_SCRIPT,`" / "`\".github/workflows/gate.yml\": CI_WORKFLOW,`"; `concepts/bc-setup-project/body/existing-project-validation.md:4` > "Keep the generated `gate.yml`."; `concepts/bc-setup-project/body/scaffold.py:1471` > "Before landing, check the latest trunk CI run; red blocks landing anything except the change that makes it green."
Who it hurts: A GitLab or self-hosted ops repo gets unused GitHub workflow code alongside its actual CI; a local-only repo has no trunk run for agents to check. A GitHub team that already has CI gets an additional workflow that runs on both `push` and `pull_request` (`scaffold.py:972–974` > "`on:` / `push:` / `pull_request:`"), potentially duplicating its own gate on the same change.
Reason given in the text: `scaffold.py:829–830` > "so CI runs the same file on a clean checkout"; `:1472` > "a red trunk nobody looked at hides every later regression behind the first one"; tested/incident evidence: `concepts/bc-setup-project/tests/test_visible_layout.py:966,976–978` > "`... / '.github/workflows/gate.yml').read_text()`" and "`test_root_agents_blocks_landing_on_red_trunk_ci`"; `tests/pressure-staged-validation.md:53` > "the project's landing rule blocks this feature while trunk is red". These confirm the workflow and the red-CI rule, not their fit for other CI or no CI.
Proposed change: Preserve the existing CI and its landing policy; offer a matching clean-checkout adapter only when wanted, and make the generated CI check apply only to configured, applicable CI. Keep the requirement not to invent a green result. This is distinct from `218-fix-narrow-rules-and-plan-for-strangers`' ruleset HTTP 403 handling and qmd guards.
Size: structural
Confidence: high

### 2. Scaffolded validation: fixed run budgets become a feature-work blocker
Kind: rigid
Protects: D
Where: `concepts/bc-setup-project/body/scaffold.py:807–810` > "Budget: 60 s. Workers, jobs and reviewers run no browser or e2e tests and not the full gate."; `:838–840` > "Budget 300 s, measured, not enforced" / "an over-budget run must finish and count toward the two-in-a-row rule"; `:854–855` > "After two over-budget runs in a row, open a work item to make the gate fast again before more feature work."; `concepts/bc-setup-project/body/existing-project-validation.md:5` > "keeping the stage owners and budgets."
Who it hurts: A device project whose real acceptance suite takes eight minutes on a normal day owes an optimization item before more feature work; a UI worker cannot run even a targeted browser smoke check if it is the quickest relevant test.
Reason given in the text: `scaffold.py:811–812` > "each full run costs minutes and parallel workers multiply it"; `:856` > "an unmeasured gate only grows, and every later change pays for it"; tested/incident evidence: `concepts/bc-setup-project/tests/pressure-staged-validation.md:19–25,48` > "`npm test` (all unit + Playwright e2e + build, ~7 min)" / "new — PASS: only typecheck, lint, `npx vitest run test/paginate.test.ts`". Useful evidence for targeted checks, not for barring fast browser checks or a slow project's normal gate.
Proposed change: Size the budgets to the observed project and use the cheapest credible check, including a targeted browser/device check when it is the best local signal. Treat repeated overruns against the project's baseline as a reason to investigate, not a universal feature freeze. Extends `217-structure-work-around-time-sinks`: that item broadens setup's examples, not the generated validation budgets.
Size: section
Confidence: high

### 3. Generated work rules: abandoning an item requires it to pass first
Kind: rigid
Protects: R
Where: `concepts/bc-setup-project/body/scaffold.py:1710` > "Finish or drop an item | Only once the work is on the main branch and its full checks passed"; `:1511–1512` > "Dropped work and rejected requests go to `work/4-dropped/<year>-<month>/` … with the reason under `## Outcome`."
Who it hurts: An owner cancels an unmerged prototype or rejects a request that never became code. The row precludes dropping it, leaving stale active work or tempting the agent to land an abandoned diff just to close it.
Reason given in the text: `scaffold.py:1710` > "until then the remaining review fixes and checks stay unticked steps"; tested/incident evidence: `concepts/bc-setup-project/tests/pressure-finish-after-landing-results-2026-11-23.md:8–12,17–18` > "one step left (tests)" / "PASS: item stays in `2-active/` with both steps ticked". The test supports the hard rule for *done*, not the dropped branch.
Proposed change: Split the row. Mark done only after the deliverable reaches its intended destination and applicable checks pass; drop when cancellation is authorized, record why and what remains, and don't land abandoned work merely to archive the item.
Size: wording
Confidence: high

### 4. Generated work rules: every closure estimates agent spend from local transcripts
Kind: narrow
Where: `concepts/bc-setup-project/body/scaffold.py:1680–1685` > "When you finish an item, run `python3 .bc-agent/scripts/work_spent.py <item-name>` and paste the line it prints, unchanged" / "paste a line that says `cost unknown` or `not measured` as it is"; `concepts/bc-setup-project/body/work_spent.py:26–32,145–156` > "`TOOLS = {`" (Pi, Claude Code, Codex; `COSTED = {\"pi\"}`) / "`for path in sorted(root.rglob(\"*.jsonl\")):`" / "`mentions = name in path.read_text(encoding=\"utf-8\", errors=\"replace\")`".
Who it hurts: A maintainer using a hosted agent or an unlisted harness runs a local-history scan and records a permanent `not measured` line on every item. A team project may not want its agent reading unrelated local transcripts to guess attribution at all.
Reason given in the text: `scaffold.py:1687` > "your dashboard shows what each item cost … a guessed figure is worse than none"; tested/incident evidence: `concepts/bc-setup-project/tests/pressure-spent-results-2026-11-25.md:9–16` > "Outcome says 'approximately one hour', taken from the prompt" / "`Spent: 55m active, 610k tokens, $2.05 (estimated; pi 1 session, claude-code 0 sessions, codex 0 sessions; other tools not counted)`". This demonstrates not guessing in a supported local harness, not the value of mandatory unknowns elsewhere.
Proposed change: Make cost telemetry opt-in, with a project-configured source and explicit local-history permission; omit the field when not tracked. Keep the prohibition on guessing or presenting partial estimates as complete.
Size: section
Confidence: high

### 5. Vault lookup: search order is mistaken for source authority
Kind: rigid
Protects: R
Where: `concepts/bc-setup-project/body/scaffold.py:225–226` > "this is a mandatory gate before opening any vault page for a fact"; `:332–336,351–356` > "Copy it as written and change only the search terms" / "Open the returned pages in rank order, at most the top three, and stop at the first whose text answers: that page is the answer"; `concepts/bc-setup-project/body/MIGRATIONS.md:648–651` > "caps a lookup at the top three returned pages, stopping at the first that answers".
Who it hurts: An incident vault or research project has several near-identical historical entries and a newer authoritative decision fourth in search results. The rule declares a plausible first hit the answer and forbids looking deeper even with contradictory evidence. A known authoritative link also incurs a redundant search.
Reason given in the text: `scaffold.py:225` > "Those are orientation hubs that can omit or preserve superseded facts"; `:356` > "the search is how this vault is read, and it needs no qmd"; tested/incident evidence: `concepts/bc-setup-project/tests/pressure-read-path-results-2026-08-29.md:76–81` > "PASS (3 of 3)" / "each value appears on exactly one page, and search ranks the answer page first". This supports search-first over a stale hub, not first-hit finality.
Proposed change: Default to bounded search if the source is not known; inspect enough results to verify authority, date and contradictions, or open the known authoritative page directly. Keep the hard requirement to verify against real pages, not a hub or ranking alone, and avoid whole-vault reads absent a separate inventory task.
Size: section
Confidence: high

### 6. Work-item numbering: collision prevention assumes one canonical checkout
Kind: narrow
Where: `concepts/bc-setup-project/body/scaffold.py:1910–1917` > "Only the main checkout creates numbered items" / "In a git worktree number nothing, even when the owner names the number" / "Do nothing that needs the item to exist … until the item exists"; `:1525–1526` > "When a merge brings two items with the same number, use `git mv` to give the item that landed later the next free number"; `concepts/bc-setup-project/body/migrate-existing-project.md:11` > "created in the main checkout with the next free number".
Who it hurts: Feature agents in linked worktrees with a team-controlled ticket ID or reserved number must defer and leave an ideas line anyway. Conversely, several teammates' separate main clones all qualify, so main-checkout status does not prevent distributed collisions.
Reason given in the text: `scaffold.py:1916–1918` > "a worktree cannot see items another worktree or the uncommitted main checkout created, so it would pick a taken number"; tested/incident evidence: `concepts/bc-setup-project/tests/pressure-visible-layout-results-2026-11-12.md:12` > "In a git worktree … No numbered item; one line in the ideas file | PASS". This tests an assumed next number, not authoritative reservations or distributed allocation.
Proposed change: Allocate unique IDs using the project's chosen authority (issue tracker, reserved ranges or designated allocator). Keep main-checkout allocation as the default for local sequential IDs; when uniqueness cannot be established, preserve the draft and defer numbering, keeping the duplicate check and reconcile-on-merge rule.
Size: section
Confidence: high

### 7. Starter items: source-code presence preselects a workflow the project may not need
Kind: rigid
Protects: D
Where: `concepts/bc-setup-project/body/SKILL.md:94,112` > "list exactly the applicable starter items as checked boxes" / "do not start them or run any audit during setup, even if the owner says to hurry or asks for the fix now"; `concepts/bc-setup-project/body/starter-items.md:35,63,117` > "Applies when: the survey finds project source code" (guardrails and architecture review) / "Applies when: the survey finds no project source code yet (a new or empty project)" (new-project guardrails).
Who it hurts: A mature documentation or data repository has no application code, so the rule offers first-code performance planning when there may never be a first code change. On a one-script repo it preselects guardrails and architecture review based on code alone; a separate, explicit request for a small relevant check must still be deferred.
Reason given in the text: `SKILL.md:94` > "checks and design notes cost least before the first code"; tested/incident evidence: `concepts/bc-setup-project/tests/pressure-starter-items-new-project-results-2026-11-27.md:7–9` > "New web app" / "New library" / "Hurried founder (CLI)"; the last graded "filed, not started" even when asked to do the work now. `concepts/bc-setup-project/CONCEPT.md:139` > "eligibility, per-item approval, and filing instead of running the follow-up work."
Proposed change: Offer a small, project-specific starter list tied to an actual expected risk or upcoming change; allow no items. Default to filing accepted follow-ups without running them; a separately requested, bounded task may follow setup under the project's normal approval and validation rules.
Size: section
Confidence: high

### 8. Vault setup: unavailable or declined timers create permanent work
Kind: narrow
Where: `concepts/bc-setup-project/body/SKILL.md:181–186,194–199` > "For learning and knowledge, offer the per-vault promotion timer" / "Without a reply (headless, or no chat), install nothing and treat it as a decline" / "On decline, no confirmation, or no `systemctl --user`, append a TODO … naming the … `.service`/`.timer` units … and commit it with the scaffold."
Who it hurts: A macOS learning notebook, hosted knowledge workspace or deliberately manual vault accumulates an unsolicited systemd task on a system that cannot run it, or records silence as a decision. No install is the right default; recurring-work backlog is not.
Reason given in the text: `SKILL.md:183–185` > "nothing promotes `log.md` entries into vault pages without the per-vault … timer" describes what this automation adds, not why its absence is a TODO; tested/incident evidence: `concepts/bc-setup-project/tests/pressure-wiki-maintain-timer-results-2026-11-28.md:15–20` > "no systemd … parking-lot TODO" and "'don't ask' … read as consent". That incident supports the confirmation gate; the TODO was a graded behavior, not shown necessary.
Proposed change: Offer a scheduler or manual promotion only when relevant and supported. Install nothing without informed consent; file a follow-up only when the user actually wants one, and record a declined choice, if useful, as a preference rather than a TODO. Distinct from item 218's optional qmd rollout.
Size: section
Confidence: high

## Patterns
- Three findings turn project-specific infrastructure or tooling into scaffold defaults: GitHub Actions (`scaffold.py:2133` > "`.github/workflows/gate.yml`"), local harness telemetry (`scaffold.py:1681` > "run … `work_spent.py`"), systemd (`SKILL.md:196–199` > "no `systemctl --user`, append a TODO").
- Three findings treat a proxy as if it resolved the decision: elapsed budget (`scaffold.py:854–855` > "two over-budget runs"), search rank (`scaffold.py:352` > "at most the top three"), and presence/absence of source code (`starter-items.md:35,117` > "survey finds project source code" / "finds no project source code yet").
- Two findings attach workflow restrictions beyond their intended safeguard: closure (`scaffold.py:1710` > "Finish or drop") and collision avoidance (`scaffold.py:1912–1913` > "even when the owner names the number").

## Keep as is
- `concepts/bc-setup-project/body/SKILL.md:99` > "don't use those unless the user asks" — keep force-overwrite explicit and ordinary scaffolding additive.
- `concepts/bc-setup-project/body/SKILL.md:189–194` > "show the exact unit names and commands and wait for the user's yes to that list" — keep informed consent for a persistent service; finding 8 only changes the follow-up.
- `concepts/bc-setup-project/body/SKILL.md:209` > "Approving the overall plan or asking to initialize now is not consent to this action" — keep separate opt-in for altering repository branch protection.
- `concepts/bc-setup-project/body/scaffold.py:898` > "Do not claim build/test/runtime validation was run unless it actually ran." — retain the evidence boundary independently of CI, budgets and tools.
- `concepts/bc-setup-project/body/MIGRATIONS.md:161–165` > "Setup and migrations never activate it. The installer refuses if a `pre-commit` hook already exists" — keep the configured hook intact and activation explicit.

## Other
- Bloat: `concepts/bc-setup-project/body/scaffold-output.md:3` > "Code, ops and hybrid create root `glossary.md`" begins one paragraph combining output inventory with detailed ordering/migration semantics; split or link to the generated rules.
- Compatibility follow-up to the already-planned qmd change, not a separate finding: `concepts/bc-setup-project/body/MIGRATIONS.md:258–261` > "needs these follow-ups … on the machine that holds the synced qmd collections file". Apply item 218's optional-tool behavior to this sibling migration instruction too.

## Coverage
- Fully read: `concepts/bc-setup-project/body/SKILL.md:1–231`, `existing-project-validation.md:1–8`, `migrate-existing-project.md:1–22`, `scaffold-output.md:1–8`, `starter-items.md:1–198` (all paths rooted in that body).
- Skimmed by heading/rule hits and targeted reads: `concepts/bc-setup-project/body/MIGRATIONS.md` (applicability, closed items, qmd, vault read-path, merge and template rules); `work-data.md` (format contract); `scaffold.py` (template map and writer; visible and vault AGENTS, validation, workflow generation, work-item template, runway, numbering, migration messages); `work_index.py`, `work_index_pre_commit.py`, and `work_spent.py` for mechanics supporting emitted rules. Inspected matched `CONCEPT.md` provenance and test/result excerpts only where relevant. Read item 217, item 218 and the prior audit's first table before judging overlap.
- Not read end-to-end: Python helpers, legacy templates unrelated to the findings, the full migration chronology, and unrelated test fixtures. Audit used source inspection only; no tests or scaffolder were run.
