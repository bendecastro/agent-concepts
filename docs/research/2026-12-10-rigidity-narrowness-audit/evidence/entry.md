# Rigidity and narrowness audit: public entry points

### 1. README.md and pipeline.md: no first-session path without the software factory
Kind: narrow
Where: `README.md:71,82` > “## The workflow” / “Prepare your project with `/bc-setup-project`, talk through the plan with `/bc-plan-to-pipeline`, and let your agent build.” `README.md:93–103` > “**Once, when you start a project**” / “**For each idea**” / “**At the end of each session**”; `docs/guides/pipeline.md:49–53,82` > “Run `/bc-setup-project` once.” / “It follows the project's work rules in `.bc-agent/AGENTS.md`”.
Who it hurts: Someone editing a single research note or maintaining a small documentation site. They can install individual skills and find writing skills in `README.md:234` (“docs, clear writing, research, notes and learning”), but the advertised standard workflow goes straight to scaffolding, planning, review and merge; even the attended alternative assumes a queue.
Reason given in the text: `README.md:91` > “To keep a whole project healthy as agents work on it day after day”; `docs/guides/pipeline.md:84` > unattended “costs more tokens and takes longer than the same work done attended”; tested/incident evidence: none seen for presenting this as the entry workflow.
Proposed change: Lead with “For small or one-off work, use a single skill or a normal session: state the result, make the change, and check it in the way that fits the artifact. No scaffold, Git, tracker, kernel, or subagents are needed for that path.” Show one docs/research example above the workflow and label the existing loop an opt-in path for sustained queued software work; recommend session retrospective when there is a recurring problem, not by default after every session.
Size: section
Confidence: high

### 2. README.md and workflows.md: failing tests and three-level reports sound universal
Kind: rigid
Protects: R
Where: `README.md:35` > “Every change starts with a test watched failing before production code is written”; `docs/guides/workflows.md:38–41,46` > “When an agent changes code with these skills, the `bc-tdd` skill decides how it is tested” / “Every change gets them” / “Every change report shows a **Test levels** block with one line per level”.
Who it hurts: Someone fixing a broken Markdown link, correcting a generated artifact's provenance, or changing a comment in code. A link check, source comparison, or diff inspection can prove those results; an artificial regression test or three-line waiver report gives little additional assurance.
Reason given in the text: `docs/guides/workflows.md:44,46` > “examples cover the inputs someone thought of, a property searches for the ones nobody thought of” / “so a level cannot be skipped quietly”; tested/incident evidence: none seen for the front-door generalization beyond the TDD workflow. `concepts/bc-tdd/body/SKILL.md:74` itself says repository invariant scans “are legitimate **lints**, not behavioral coverage.”
Proposed change: “For behavior changes using `bc-tdd`, prove the regression test can fail and report the applicable test levels. For non-behavior changes, verify the actual artifact (e.g., check links or compare source evidence) and report the relevant result.” Keep the fail-first rule for real regression tests and the audit trail for required levels, not a block for unrelated work.
Size: wording
Confidence: high

### 3. install-packs.md and README.md: full-workflow bundles read as minimum requirements
Kind: narrow
Where: `README.md:415` > “For a smaller install (one skill plus the skills it needs)”; `docs/guides/install-packs.md:20` > “Each pack is one skill plus every skill it needs, directly or through another needed skill”; `docs/guides/install-packs.md:25,163` > “--skill bc-audit-performance … bc-plan-to-pipeline … bc-using-git-worktrees” / “--skill bc-pipeline-to-done … bc-qmd …”.
Who it hurts: A local performance investigation whose only goal is advice, or a pipeline user with no global search. They can mistake optional later branches for tool or skill prerequisites. `docs/guides/workflows.md:193` explicitly offers a temp report without a work layout, and `concepts/bc-pipeline-to-done/body/SKILL.md:69` makes the qmd path conditional: “If `qmd` is on PATH” and “Missing `qmd` or no covering collection needs no refresh.”
Reason given in the text: `docs/guides/install-packs.md:20` > “directly or through another needed skill”; tested/incident evidence: none seen that every listed dependency is required for each path. This extends `work/1-drafts/218-fix-narrow-rules-and-plan-for-strangers.md` (“Optional tools stay optional”) to how optional dependency branches are advertised, not to qmd setup behavior already planned there.
Proposed change: Describe packs as installing everything the workflow may call, including optional follow-up skills; label indispensable prerequisites separately. Offer one verified isolated skill command (e.g., `bc-plain-language`) and a project-local version without `-g`; retain full packs for people who want every workflow branch. Make the guide change at its source, since `docs/guides/install-packs.md:3` says “GENERATED … do not edit by hand.”
Size: section
Confidence: high

### 4. README.md and workflows.md: fresh-agent review advertised for every change
Kind: rigid
Protects: R
Where: `README.md:47` > “A separate fresh agent reviews every change for spec fidelity and code quality”; `docs/guides/workflows.md:79–82` > “before merging, after a major task, after a complex bug fix, or when you are stuck” / “the base commit or branch to compare against” / “two separate reports”.
Who it hurts: One-person projects, harnesses without children, and projects reviewing a before/after artifact outside Git. Starting a fresh agent for every typo is unnecessary; the Git-only directions also omit an existing input path: `concepts/bc-code-review/body/SKILL.md:23` says “the named diff source if no Git base is available,” and `:32` permits requester-stated requirements without a written spec.
Reason given in the text: `concepts/bc-code-review/body/SKILL.md:38` > “An author's narrative biases a reviewer toward acceptance”; tested/incident evidence: none seen for applying independent review to every ordinary edit. `docs/guides/pipeline.md:88` already distinguishes “tier 1 uses one combined reviewer” from two axes for tier 2, even in unattended runs.
Proposed change: Describe independent review as useful for material attended changes and required when the chosen workflow or project requires it. Show an explicit before/after or patch as a review input; for a trivial attended change, show direct verification and do not call it independent review. Keep unattended approval gates intact.
Size: wording
Confidence: high

### 5. workflows.md and README.md: setup promises software CI for every project type
Kind: narrow
Where: `docs/guides/workflows.md:52–56` > “once per project, before you plan work in it” / “code, operations, learning, knowledge or a mix” / “a `scripts/gate` check script that fails until you fill in your project's checks, a CI workflow that runs it”; `README.md:151` > “an automatic check on every change”.
Who it hurts: A personal learning/knowledge project that does not want a failing gate, GitHub CI or code-style lifecycle folders. The setup description hides a supported alternative: `concepts/bc-setup-project/body/scaffold-output.md:3` says “Code, ops and hybrid … create an executable `./scripts/gate` stub” and “Learning and knowledge keep the existing vault including Obsidian metadata.”
Reason given in the text: `docs/guides/workflows.md:54` > “It shows a plan before writing anything”; tested/incident evidence: none seen for the unqualified guide promise.
Proposed change: Separate the archetypes in the output list, explicitly call setup optional for using standalone skills, and show a knowledge-only example alongside a code project. Point at the setup preview for the authoritative file list.
Size: wording
Confidence: high

### 6. pipeline.md: trunk landing is buried as a safety rule instead of an applicability limit
Kind: narrow
Where: `docs/guides/pipeline.md:35,106` > “shipped (trunk)” / “**Trunk-based, not PR-per-slice** — so dependency-ordered slices see prior work, and it matches what `publish.yaml` authorizes”; `README.md:73–85` > “Merged” / “other agents review every step before merging”.
Who it hurts: A protected-branch team whose changes must enter through an approved pull request. The feature-loop pitch sounds general, but the unattended driver integrates onto its target branch and pushes it; authorization or approval to push does not substitute for the team's PR checks. `docs/guides/pipeline.md:86,88` calls out local-only commits and push to the “preflight-recorded target branch”, not PR creation.
Reason given in the text: `docs/guides/pipeline.md:106` > “so dependency-ordered slices see prior work”; tested/incident evidence: none seen for PR-only team use. Adjacent to `work/1-drafts/218-fix-narrow-rules-and-plan-for-strangers.md` (“Team repositories in `bc-pipeline-to-done`”), but the planned moved-tip/rejected-push recovery is not a PR-first landing path.
Proposed change: State up front that the unattended driver requires Git and supports local-only or authorized target-branch landing, not automatic PR-first delivery. For PR-first teams, recommend standalone planning and review with the team's own branch/PR process. Keep authorization and exact-diff approval hard.
Size: wording
Confidence: high

### 7. README.md: performance guardrails sound slower than the tested cadence
Kind: rigid
Protects: D
Where: `README.md:59` > “Speed, size and layering limits live in `docs/guardrails/README.md` and run on every change”.
Who it hurts: A project with a device performance run or full-data benchmark that takes minutes or costs money. The overview implies paying for it on every change, even though the skill allows a short check and defers the full test.
Reason given in the text: `README.md:59` > “so fixes stay fixed”; tested/incident evidence: `concepts/bc-performance-guardrails/CONCEPT.md:54` says “Terra low held A–D after one cadence tune; the blind arm put the full soak on every change.” `concepts/bc-performance-guardrails/body/SKILL.md:30` says “the full form **before a release** or **on demand**” for slow dynamic checks.
Proposed change: “Run cheap guardrail checks on changes; run slow checks at a cadence that fits the cost and risk.” Keep explicit approval for relaxing an owner-set limit, separate from check cadence.
Size: wording
Confidence: high

### 8. bootstrap.md and harnesses.md: manual users inherit contributor instructions
Kind: narrow
Where: `docs/guides/bootstrap.md:3` > “contributors … and agents that cannot load skills on their own”; `:49–50` > “do not copy or edit deployed outputs” / “any canonical changes are made in <agent-concepts>/”; `:55,81` > “record the exact path in `harnesses.md` and the concept `CONCEPT.md`” / “After first real use, update `harnesses.md`”. `docs/guides/harnesses.md:107` > “**Record every real deploy.** … update this file, the concept's `CONCEPT.md`, and `index.md`.”
Who it hurts: A manual harness user following a pinned read-only skill source while editing their own project. The Codex prompt makes it sound as though project edits go into the skill checkout, and the Gemini/OpenCode directions imply consumer use entails maintaining the upstream docs.
Reason given in the text: `docs/guides/harnesses.md:5` > “The canonical copy of each concept (the one that is edited) is `concepts/<name>/body/`”; tested/incident evidence: none seen for asking consumers to maintain that record. Canon protection is relevant to skill maintenance, not normal use of skill instructions.
Proposed change: Give manual users just a release-pinned read-only source, the requested task and their own project scope. Put edit-canon and record-deployment directions under a contributor-only label; make compatibility feedback optional for consumers.
Size: section
Confidence: high

## Patterns
- Three findings turn the full software setup into a broad entry expectation: workflow/scaffold, archetype outputs, and trunk landing (1, 5, 6; see “Prepare your project”, “once per project”, and “Trunk-based”).
- Three findings flatten verification into universal ceremony or cadence: tests/report, independent review, and performance checks (2, 4, 7; “Every change starts”, “reviews every change”, “run on every change”).
- Two findings collapse user modes: a full install pack sounds like a minimum, and manual consumption sounds like contribution (3, 8; “every skill it needs” and “update `harnesses.md`”).

## Keep as is
- H — `docs/guides/pipeline.md:105` > “commits locally and pushes nothing when they cannot” authorize it; don't infer permission to publish.
- H — `docs/guides/harnesses.md:73–74` > “Paste it only into the waiting login prompt, never into chat or logs”; the URL contains a credential.
- R — `docs/guides/pipeline.md:88` > “every review approves the exact final diff”; preserve this for unattended landings rather than accepting approval of an older diff.
- R — `docs/guides/workflows.md:156` > “every candidate is then checked by a fresh reviewer, because advisors agreeing is not proof”; applies to a full audit rather than everyday work.

## Other
- Stale cross-page signal: `README.md:102–103` suggests self-improvement “At the end of each session” without a Pi caveat, while `docs/guides/workflows.md:113` says it “reads Pi's session logs, so it works only with Pi” and suggests it after friction.
- Contributor history in the compatibility guide obscures quick lookup: `docs/guides/harnesses.md:54,90` juxtaposes “no separate … deploy needed on this machine” and a passage about rules being “propagated … to all five global instruction files.” Move historical deployment details out of the consumer-facing matrix or label them explicitly.

## Coverage
- Read fully: `docs/guides/bootstrap.md`, `docs/guides/pipeline.md`, `docs/guides/workflows.md`; audit brief, both already-planned work items and the prior narrowness audit's first table.
- Skimmed with topic searches and line-range reads: `README.md` (intro/workflow, catalog, install, kernel and contributor sections), `docs/guides/harnesses.md` (setup, matrix, portability rules, bootstrap and deployment history), `docs/guides/install-packs.md` (introduction, generated recipes, relevant pack examples). Targeted corroboration only in the cited concept bodies; no skill bodies were in the assigned audit scope.
- Not read: the rest of the corpus or test transcripts; no runtime or install testing performed.
