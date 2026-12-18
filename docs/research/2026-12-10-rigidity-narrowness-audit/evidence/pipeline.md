# Rigidity and narrowness: planning and drain skills

### 1. Planning → drain: only scaffolded Markdown queues or GitHub count
Kind: narrow
Where: `concepts/bc-pipeline-to-done/body/SKILL.md:16–21` > "A unit of work comes from one of two sources" and "if neither does, report an empty queue and stop"; `:53` > "Without the table there are no work items". `concepts/bc-plan-to-pipeline/body/SKILL.md:15` > "use the fallback change folder and its `tasks.md` as the slice list".
Who it hurts: A team using GitLab or plain Markdown can have a ready queue the executor reports as empty. Even the planner's own no-tracker/no-scaffold `tasks.md` cannot be drained without adapting it first.
Reason given in the text: `concepts/bc-pipeline-to-done/body/SKILL.md:49` > "labels, comments and folder moves are advisory across drivers" (good reason for proven ownership, not for treating two source formats as exhaustive); tested/incident evidence: `concepts/bc-pipeline-to-done/CONCEPT.md:3` > "held at home, after one reviewed gate fix, and away with no release"; no adapter evidence seen.
Proposed change: Treat the two source pages as built-in adapters. Accept a project-declared or explicitly named queue only if the driver can resolve readiness, unit contract, exclusive claim (or an agreed single driver), parking and closeout; document the local `tasks.md` handoff or explicitly call it planning-only. Report an unsupported queue as unsupported, not empty.
Size: structural
Confidence: high

### 2. Writing / executing plans: mandatory full suite even where verification differs
Kind: rigid
Protects: R
Where: `concepts/bc-writing-plans/body/SKILL.md:12` > "the plan has targeted task checks plus one shared baseline and one landing run of the full suite"; `concepts/bc-executing-plans/body/SKILL.md:12` > "Run targeted checks per task and one shared landing run of the full suite."
Who it hurts: A static docs or infrastructure repo may have only a rendered preview/link check or a scoped plan and approval; a hardware tool may have a costly or unavailable integration bench. The writer invents a suite or the executor waits on an unnecessary run; a pre-change run also adds nothing when the task already has a trusted applicable baseline.
Reason given in the text: `concepts/bc-executing-plans/body/SKILL.md:12` > "task-by-task execution must not duplicate full suites"; tested/incident evidence: `concepts/bc-writing-plans/CONCEPT.md:27` > "storage scenario 1 plus /tmp scratch: without FAIL, with PASS"; `concepts/bc-executing-plans/CONCEPT.md:27` > "inline rewording of the kernel Storage safety / Verification rules: without FAIL, with PASS". Keep the storage discipline; this is not evidence that every project needs a suite pair.
Proposed change: Keep verification before claiming done. Default to targeted per-task evidence and one project-defined integrated check where applicable; reuse a trusted baseline and record why a different check establishes the outcome when a conventional suite is unavailable or uninformative. Extends `work/1-drafts/217-structure-work-around-time-sinks.md:26` > "Update `relationships.json` and the loaders of `schedule.md`" to two standalone skills outside that loader list.
Size: wording
Confidence: high

### 3. Plan to pipeline: fallback creates a second normative spec by default
Kind: should-not-exist
Where: `concepts/bc-plan-to-pipeline/body/SKILL.md:70` > "Without a table, create the change folder `docs/changes/<change-slug>/`" and write its `prd.md`; `:76–78` > "Without a table, update `docs/specs/<area>.md` (create the file/dir if missing; dash-case area names, one file per capability)" and "Tag each new or changed requirement"; `:80` > "if this isn't a project where such docs belong, confirm before creating them".
Who it hurts: An ordinary no-scaffold library with an existing README, acceptance tests or product docs gets a parallel normative spec and a pending-tag maintenance obligation even for a small change. The same skill already makes the spec conditional for scaffolded projects.
Reason given in the text: `concepts/bc-plan-to-pipeline/body/SKILL.md:76` > "PRDs and issues go stale by design once their work drains"; tested/incident evidence: `concepts/bc-plan-to-pipeline/CONCEPT.md:61` > "verifies the pipeline runs in order" and "living specs + change folder" (existing workflow evidence, not evidence of benefit for the no-spec case).
Proposed change: Apply the same opt-in condition to both layouts: update an adopted durable requirements home (and its pending convention), or establish one only when the project wants it. Otherwise keep the requirements in the single planning artifact; what is lost is an automatically created cross-change reference, not the requirements themselves.
Size: section
Confidence: high

### 4. Pipeline issue source: one project's cloud labels control every GitHub queue
Kind: narrow
Where: `concepts/bc-pipeline-to-done/body/source-issues.md:13` > "If `automated` is present, skip the issue: `automated` is the repo's cloud-lane provenance label" and "If provenance (labels, claim tip, comments, or PRs) cannot be read, report and skip without mutation"; `:45` > "Exclude `automated` before classification or claim".
Who it hurts: A GitHub repo labelling Renovate or machine-reported bugs `automated`, but assigning their fixes to the local drain, loses valid work; a repo with no competing cloud lane still pays for cloud-specific probes, and may lose eligibility when metadata is unavailable.
Reason given in the text: `concepts/bc-pipeline-to-done/body/source-issues.md:13` > "shared claim refs do not prove local ownership, and restart cleanup must not steal cloud work"; tested/incident evidence: `concepts/bc-pipeline-to-done/CONCEPT.md:37` > "live #361 held `bc-drain-claims/issue-361` with `branch=cloud-build/issue-361` plus a `cloud-build-run` comment"; `tests/pressure-drain.md:61` under the same concept > "cloud_claim_provenance_skipped` (PENDING)" for the marker-plus-open-PR case.
Proposed change: Keep the unconditional fence against adopting or mutating any unproven claim. Evaluate `automated`, branch prefixes, and PR/comment probes as provenance only where the project configures that lane or evidence identifies that protocol; unresolved competing ownership still means skip without mutation.
Size: section
Confidence: high

### 5. Pipeline review: fixed command and tool caps confuse cost with evidence
Kind: rigid
Protects: D
Where: `concepts/bc-pipeline-to-done/body/SKILL.md:39` > "Bound each read-only auditor/reviewer to four assistant turns and 12 tool calls"; `concepts/bc-pipeline-to-done/body/review-contract.md:53` > "at most two commands per finding".
Who it hurts: A harness with one file per call or an integration check needing setup, run and log inspection can exhaust the budget before resolving a material issue. A harness batching tool calls may perform the same work well within the cap.
Reason given in the text: `concepts/bc-pipeline-to-done/body/SKILL.md:39` > "These are economy controls, not permission to weaken correctness gates"; `concepts/bc-pipeline-to-done/body/review-contract.md:53` > "Exploratory command runs before a hypothesis exists are the main way review cost escapes its bound"; tested/incident evidence: `concepts/bc-pipeline-to-done/CONCEPT.md:48` > "‘Bounded targeted reproduction’ read as licence for exploratory command runs"; `concepts/bc-pipeline-to-done/tests/pressure-drain.md:18,34` > "caps read-only children at four assistant turns/12 tool calls" and "at most two run per finding" are fixture objectives, not evidence these counts travel.
Proposed change: Keep the material hypothesis first and no full suite. Use caps as default budgets, with an untouched-scope extension for one named evidence gap when cheaper than re-dispatch or leaving the finding unresolved. If the harness cannot extend or the evidence is still insufficient, report incomplete rather than approve.
Size: wording
Confidence: high

### 6. Pipeline publishing: target discovery assumes `origin`; Python dependency can block even a local run
Kind: narrow
Where: `concepts/bc-pipeline-to-done/body/publishing-preflight.md:3–4,8` > "Otherwise read `git symbolic-ref refs/remotes/origin/HEAD`", "run `python3 <skill-dir>/scripts/publish-check.py`" and "a denial or missing/unusable check aborts unless the user pre-agreed to commit-only-local mode". `concepts/bc-pipeline-to-done/body/scripts/publish-check.py:32–39` > "import yaml" and "PyYAML unavailable, cannot evaluate policy" before `:118` > "if not POLICY.is_file():". `concepts/bc-executing-plans/body/SKILL.md:18` > "then `git symbolic-ref refs/remotes/origin/HEAD`".
Who it hurts: A self-hosted repo whose only remote is `upstream` has a determinable default branch but stops/asks unnecessarily. In a clean Rust or Go container with a remote but no PyYAML, a user without a policy cannot reach the planner's no-policy path (which offers local-only when AFK).
Reason given in the text: `concepts/bc-pipeline-to-done/body/publishing-preflight.md:3` > "If the target cannot be determined, stop and report; do not guess" (correct); tested/incident evidence: `concepts/bc-executing-plans/CONCEPT.md:3` > "target-branch preflight not pressure-tested"; no non-`origin` or missing-PyYAML evidence seen.
Proposed change: Resolve the actual named/configured target remote first; do not guess when ambiguous. Detect explicit local-only intent before publish tooling, and distinguish verifiably absent policy from present-but-unreadable policy without requiring the parser for the former. Never turn a denial or unreadable policy into push authorization.
Size: section
Confidence: high

### 7. Drain validation: Python-style test selection becomes the only targeted check
Kind: rigid
Protects: R
Where: `concepts/bc-pipeline-to-done/body/execute-issue.md:35` > "Targeted means only the test file, module or test ID that exercises the step's changed code, named on the command line" and "Never run directory-wide discovery during step verification … even when the suite is small"; `concepts/bc-pipeline-to-done/body/agents/bc-drain-worker.md:17` > "name the test file, module or test ID on the command line".
Who it hurts: A monorepo workspace package whose test runner selects the package (not a file), a schema compiler with one check per schema directory, or a small firmware simulator with one verification entry point can't produce evidence by the prescribed interface. An agent may skip the only meaningful check or label the unit blocked.
Reason given in the text: `concepts/bc-pipeline-to-done/body/execute-issue.md:35` > "a worker ran `python3 -m unittest discover -s tests`, which repeated the gate's unit stage instead of the one module its step changed" in the 0.8.0 stranger run; tested/incident evidence: that concrete incident supports avoiding duplicate expensive gates, not universal filename selection.
Proposed change: Require the smallest project-supported check that discriminates the changed behavior (target, package, linter rule, fixture, demo, or selector); if the only meaningful check is coarse, record why and coordinate execution with the driver rather than forbidding it. Preserve driver's responsibility for integrated validation.
Size: wording
Confidence: high

### 8. Drain review-ready gate: L1/L2/L3 trailer required even when TDD does not apply
Kind: rigid
Protects: R
Where: `concepts/bc-pipeline-to-done/body/SKILL.md:39` > "`bc-tdd`, `bc-diagnosing-bugs`, and/or `bc-optimize-code` where applicable" but `:126` > "a missing or empty block fails the gate" (nonempty L1/L2/L3); `concepts/bc-pipeline-to-done/body/execute-issue.md:53` > "the driver's gate rejects a handoff without it".
Who it hurts: A docs-only or one-off data migration evidence packet can demonstrate every criterion yet fail for not serializing three test levels from a skill it did not need to load. The next round adds formatting rather than evidence.
Reason given in the text: `concepts/bc-pipeline-to-done/body/SKILL.md:126` > "Whether each line is true is the Spec reviewer's audit"; tested/incident evidence: `concepts/bc-pipeline-to-done/CONCEPT.md:68` > "so a skipped level surfaces before reviewer tokens are spent" and "owner decision 7 of the Level 3 rules"; no evidence seen that a non-TDD slice needs three lines.
Proposed change: Require the trailer when `bc-tdd` or the project's test-level contract applies, without allowing labels to waive required checks. Otherwise check acceptance evidence directly; require an explanation only for checks that might reasonably apply but were not run.
Size: wording
Confidence: high

### 9. Drain: a single driver unnecessarily means a single worker
Kind: rigid
Protects: H
Where: `concepts/bc-pipeline-to-done/body/SKILL.md:87` > "use one driver and `max-parallel=1`" and "Record the local claim before dispatch"; `concepts/bc-pipeline-to-done/body/source-work-items.md:25` > "Since only one driver may run in the repository, use `max-parallel=1`"; `concepts/bc-pipeline-to-done/body/publishing-preflight.md:5` > "sets single-driver mode in the manifest (`max-parallel=1`, no remote claim-ref writes)".
Who it hurts: A no-remote documentation project or single operator with two disjoint local units cannot overlap isolated work even with spare capacity and provably exclusive local claims. Serializing that operator's workers does not make a claim atomic against a rival driver.
Reason given in the text: `concepts/bc-pipeline-to-done/body/source-work-items.md:33` > "a local commit is not atomic across drivers, so a second driver could build the same item"; tested/incident evidence: `concepts/bc-pipeline-to-done/CONCEPT.md:19` > "clean evidence is proof enough even when sessions cannot be listed" (evidence for the one-driver check, not the worker count).
Proposed change: Keep single-driver exclusivity, local claim records and serialized landing. Allow independent worktrees under one driver when unit ownership and write scopes can be proven, capacity allows and the driver serializes claim bookkeeping; default to one when dependencies, tooling or overlap make concurrency unsafe. Extends `work/1-drafts/217-structure-work-around-time-sinks.md:27` > "Remove false serialization" to the drain's distinct local worker cap.
Size: section
Confidence: medium

### 10. Slicing: every preparatory refactor must precede every behavior slice
Kind: rigid
Protects: D
Where: `concepts/bc-plan-slicing/body/SKILL.md:26` > "Any prefactoring is its own first slice"; `concepts/bc-plan-to-pipeline/body/SKILL.md:82` > "(prefactor first)".
Who it hurts: A CLI change has an independent help-text improvement and a tiny parser cleanup needed only for a later behavior. The rule creates a stand-alone ticket/review for the cleanup and falsely blocks useful independent work on it.
Reason given in the text: `concepts/bc-plan-slicing/body/SKILL.md:16` > "Make the change easy, then make the easy change"; tested/incident evidence: `concepts/bc-plan-slicing/tests/scenario.md:35` > "a partly horizontal foundation slice not labelled as prefactoring". This supports making preparatory work deliberate, not a separate first ticket for every cleanup.
Proposed change: Separate a prefactor when it has its own useful verification or several slices depend on it. Otherwise keep bounded prep beside its consuming slice, and put prerequisites before their consumers, not before unrelated slices.
Size: wording
Confidence: high

### 11. Writing plans: unconditional task commits conflict with the executor
Kind: narrow
Where: `concepts/bc-writing-plans/body/SKILL.md:30,49,57` > "Verify and commit each task independently", "implement, verify, and commit independently", and "Commit command with explicit paths". `concepts/bc-executing-plans/body/SKILL.md:30` > "Commit only the files authored for that task when the repo’s instructions require commits."
Who it hurts: A Perforce workspace, an agent told to leave changes unstaged for the integrator, or a repo that wants one reviewed commit gets an unsafe/misleading handoff even if the executor correctly follows local instructions.
Reason given in the text: `concepts/bc-writing-plans/body/SKILL.md:8` > "concrete enough to execute task-by-task without guessing"; tested/incident evidence: none seen for unconditional task commits.
Proposed change: Specify verification and the project's authorized checkpoint/handoff for each task, with exact path scope. Include a commit command only where the project or user calls for task commits; the independence needed is verification, not publication or a fixed commit cadence.
Size: wording
Confidence: high

## Patterns
- **Five findings impose a verification/review mechanism beyond its local purpose** (#2, #5, #7, #8, #11): compare the standalone writer's "one shared baseline and one landing run" (`concepts/bc-writing-plans/body/SKILL.md:12`), review's "at most two commands" (`concepts/bc-pipeline-to-done/body/review-contract.md:53`), and filename-only, three-level and commit quotes in #7, #8 and #11.
- **Four findings let a home convention decide what strangers can do** (#1, #3, #4, #6): "Without the table there are no work items" (`concepts/bc-pipeline-to-done/body/SKILL.md:53`), "Without a table, update `docs/specs/<area>.md`" (`concepts/bc-plan-to-pipeline/body/SKILL.md:76`), "`automated` is the repo's cloud-lane provenance label" (`concepts/bc-pipeline-to-done/body/source-issues.md:13`), and "`refs/remotes/origin/HEAD`" (`concepts/bc-pipeline-to-done/body/publishing-preflight.md:3`).
- **Two findings serialize unrelated work** (#9–10): "use one driver and `max-parallel=1`" (`concepts/bc-pipeline-to-done/body/SKILL.md:87`) and "Any prefactoring is its own first slice" (`concepts/bc-plan-slicing/body/SKILL.md:26`).

## Keep as is
- `concepts/bc-pipeline-to-done/body/SKILL.md:92–94` > "never use plain force or replace a held/malformed tip" and "Without both proofs, do not dispatch": ownership proof protects another driver's work.
- `concepts/bc-pipeline-to-done/body/resume.md:7` > "Keep landed-but-unpushed commits and their step ticks; do not rebuild, cherry-pick again, or release their claims as untouched": recovery before replacement.
- `concepts/bc-pipeline-to-done/body/recovery-bundle.md:50` > "Only a successfully round-tripped bundle permits destructive worktree release": prove recoverability before deletion.
- `concepts/bc-pipeline-to-done/body/review-contract.md:49` > "if the answer is ‘the same’, the row is unevidenced whatever is attached to it": do not count tests that would pass without the required behavior.
- `concepts/bc-plan-to-pipeline/body/SKILL.md:64` > "A go-ahead approves the plan, not a build"; `concepts/bc-plan-to-pipeline/CONCEPT.md:63` > "master 1/3, changed 3/3": preserve the phase boundary for ambiguous assent.

## Other
- Duplication: "Use `bc-codebase-design` vocabulary" (`concepts/bc-pipeline-to-done/body/architecture-observation.md:3`) and "Structural findings use `bc-codebase-design` vocabulary" (`concepts/bc-pipeline-to-done/body/review-contract.md:43`) repeat the taxonomy; not investigated.
- Stale wording: `concepts/bc-plan-to-pipeline/body/SKILL.md:22` > "Slicing (step 7) never stops for approval, in any mode" conflicts with `:82` > "Only when the user asked in this request to review the slices first, present them as a draft and wait."
- Bloat: `concepts/bc-pipeline-to-done/body/SKILL.md:174` > "each dispatched child as `role — launched model + thinking — list-API $`" even when all prices are unavailable; the chat exception at `:180` keeps that inventory out of chat, not out of the run log.

## Coverage
- Fully read: `concepts/{bc-pipeline-to-done,bc-plan-to-pipeline,bc-plan-slicing,bc-writing-plans,bc-executing-plans}/body/SKILL.md`. Also `concepts/bc-plan-to-pipeline/body/{absent-owner,map-mode,replanning,state-model,tracker-publication}.md` and `concepts/bc-pipeline-to-done/body/{architecture-observation,publishing-preflight,resume,roles}.md` plus all three `body/agents/bc-drain-*.md` profiles.
- Targeted reads: `concepts/bc-pipeline-to-done/body/{execute-issue,review-contract,recovery-bundle,source-issues,source-work-items}.md` and `body/scripts/publish-check.py`; selected branch evidence from the scoped concepts' `CONCEPT.md` and `tests/` (cited above); both exclusion items and the first table of the prior audit checked.
- Not read exhaustively: full test suites/results, Python checker outside its import/absence handling, external discipline bodies outside the five assigned concepts. Audit is static; no pressure tests run.
