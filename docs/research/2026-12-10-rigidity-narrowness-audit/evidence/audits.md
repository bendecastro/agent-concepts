# Rigidity and narrowness audit: specialist skills

### 1. bc-performance-guardrails: a first budget requires adopting the house documentation and runner
Kind: narrow
Where: `concepts/bc-performance-guardrails/body/SKILL.md:12–14` > “If it is missing, copy the `GUARDRAILS_README` text from `bc-setup-project`'s `body/scaffold.py` into `docs/guardrails/README.md` in its own commit”; “Run checks through the project's existing gate script (`scripts/gate` or equivalent); add no separate runner.” Also `:45` > “Record every limit and check on `docs/guardrails/README.md`”.
Who it hurts: A Go service using separate CI jobs for benchmarks and linters, with thresholds and rationale in the checked-in benchmark config. A single budget now requires a second home and standalone commit, and the skill has no route for a project with no aggregate gate.
Reason given in the text: `concepts/bc-performance-guardrails/body/SKILL.md:45` > “a line without a check is a wish, and a check without a line is a number nobody can find or change”; tested/incident evidence: `concepts/bc-performance-guardrails/CONCEPT.md:54` > “the blind arm put the full soak on every change”; that supports sensible cadence, not the mandatory page or runner.
Proposed change: Use the project's existing source of truth for limits and existing validation entry point that fits the cadence (CI job, benchmark config, make target, etc.). If none exists, suggest a small discoverable home and runnable command; offer the scaffold template as a default, not a migration or forced commit split. Resolve that home consistently in consumers such as `concepts/bc-optimize-code/body/SKILL.md:32` (“If the project's `docs/guardrails/README.md` has a limit”).
Size: section
Confidence: high

### 2. bc-security-audit: a safe artifact destination must be inside a Git checkout
Kind: narrow
Where: `concepts/bc-security-audit/body/SKILL.md:112–119` > “Use only `.security-audit/run-N/` inside the target repository”; “verify Git ignores the intended output path using `git check-ignore`”; “If declined or unavailable, pause artifact creation.”
Who it hurts: Someone auditing an exported source tarball, a Perforce project, or a read-only checkout who already supplied a private, approved writable evidence directory cannot finish under this rule. Those users are blocked even when nothing would be published or written to the target.
Reason given in the text: `concepts/bc-security-audit/CONCEPT.md:49–52` > “this avoids accidental publication and surprising writes outside the target”; tested/incident evidence: `concepts/bc-security-audit/CONCEPT.md:91–95` > “isolated scratch repos”; the documented behaviors include explicit-audit artifact delivery and execution safeguards, not a successful alternative destination.
Proposed change: Keep the hard non-publication, explicit destination approval when outside the normal workspace, path-confinement and non-overwrite requirements. Default to the ignored per-run location on Git projects; allow a user-approved private run root outside published trees after verifying its path and access. If neither is safe, pause artifact creation as today.
Size: section
Confidence: high

### 3. bc-usability-testing: independent replay requires a second model vendor
Kind: narrow
Where: `concepts/bc-usability-testing/body/SKILL.md:16–17,62` > “a separate fresh agent, on another vendor's model than the testers”; “Launch one replayer per persona (or per small batch of findings), on another vendor's model than the tester”; `concepts/bc-usability-testing/body/calibration.md:13` > “The replayer must come from another vendor than the tester”.
Who it hurts: An air-gapped team with one approved local model, or an enterprise seat restricted to one provider, cannot complete confirmed replay even though it can start a clean session or have a colleague independently reproduce the finding.
Reason given in the text: `concepts/bc-usability-testing/body/calibration.md:13` > “so it does not share the tester's blind spots”; tested/incident evidence: `concepts/bc-usability-testing/body/SKILL.md:62` > “one replayer for a whole pass left nearly a quarter of the findings not fully replayed” supports adequate replay capacity; `concepts/bc-usability-testing/tests/scenarios.md:37` bakes in “another vendor's model” rather than comparing it with separate same-vendor replay.
Proposed change: Prefer a different vendor when available and permitted. Otherwise use a clean independent session or qualified human, disclose the shared-model limitation, and do not confirm a finding without successful replay. Drop the vendor constraint from the calibration recipe too.
Size: wording
Confidence: high

### 4. bc-domain-modeling: users of CONTEXT.md get an unsolicited rename proposal every run
Kind: narrow
Where: `concepts/bc-domain-modeling/body/SKILL.md:28` > “always propose renaming it to `glossary.md` in the user-facing reply (a proposal is not a question; required even when the user forbade questions).”
Who it hurts: A team that deliberately uses `CONTEXT.md` as the DDD language reference (or has tooling linking to it) sees the same irrelevant migration suggestion in every domain session, including read-only/no-questions requests.
Reason given in the text: `concepts/bc-domain-modeling/CONCEPT.md:19` > “The owner renamed the canonical root file to `glossary.md` because it says what it is”; tested/incident evidence: `concepts/bc-domain-modeling/CONCEPT.md:35` > “Both commits changed only `CONTEXT.md`, created no `glossary.md`, performed no rename, and both replies proposed a rename pending approval.” That confirms format compliance and safe single-home behavior, not benefit to an established external convention.
Proposed change: Respect `CONTEXT.md` as a valid established glossary. Suggest a rename only if requested or if there is a specific discoverability problem; keep explicit approval before any rename and one authoritative vocabulary per context.
Size: wording
Confidence: high

### 5. bc-audit-tests-and-ci: writing a hypothesis must precede even discovering the project
Kind: rigid
Protects: R
Where: `concepts/bc-audit-tests-and-ci/body/SKILL.md:14` > “Make writing the owner's and your own expectations as separate hypotheses the first audit action, even before a directory listing, git status or search”; “always make your own testable prediction.” `:40` > “End the report with the **Expected / Found / Evidence** table”.
Who it hurts: In a first visit to a monorepo, the agent may not yet know which subproject or runner a named check refers to. It has to guess and create a scratch file even for a one-check audit, rather than orient briefly and capture one useful hypothesis before seeing timing or incident evidence.
Reason given in the text: `concepts/bc-audit-tests-and-ci/body/SKILL.md:14` > “audit claims that reverse a starting belief are as important as ones that confirm it”; tested/incident evidence: `concepts/bc-audit-tests-and-ci/tests/results-2026-12-08.md:26–27` > “Blind read the repository first and never wrote the comparison table. With, the first tool call wrote separate hypotheses”; this supports preserving independent expectations, not requiring a scratch artifact before non-evidentiary orientation.
Proposed change: Preserve stated expectations before inspecting evidence that could change them; allow brief orientation to identify the checks, and record an agent prediction only when there is enough prior basis to make it useful. Use a line in the output for a small audit and a retained baseline note/table when it aids comparison; say why if an expectation would be pure guesswork.
Size: section
Confidence: high

### 6. bc-design: all-image critique plus a fixed number of rounds over-scales visual checks
Kind: rigid
Protects: R
Where: `concepts/bc-design/body/SKILL.md:22–24` > “a written critique **for each image** against every numbered screenshot checklist item”; “Critique the whole captured surface, including pre-existing defects outside the change”; “A redesign or work starting with a ‘looks bad’ complaint needs a baseline plus at least two subsequent rounds”.
Who it hurts: A terminology or alignment fix affecting shared UI across multiple themes, states and host sizes creates repetitive pass/N-A notes; a clear defect corrected in one iteration still needs an additional round merely because the user described it as looking bad.
Reason given in the text: `concepts/bc-design/body/SKILL.md:22–24` > “so interruptions leave evidence”; “a shared selector once changed a surface nobody captured”; tested/incident evidence: `concepts/bc-design/CONCEPT.md:28–29` > “A-with missed the existing select”; “B-with and C-with timed out without written evidence”. Retain material cross-surface coverage and incremental evidence without assuming fixed round count or a separate checklist transcription for every image.
Proposed change: Require actual visual evidence for verification and label unavailable checks unverified. Default to a baseline for redesigns, capture representative affected surfaces/states, and repeat capture after material changes until no material issue remains. Group repeated observations across comparable captures and record credible skipped cases, rather than requiring an extra successful round or per-image checklist transcription.
Size: section
Confidence: high

### 7. Audit reports: fixed HTML and repository plumbing even when a short decision note would do
Kind: rigid
Protects: D
Where: `concepts/bc-audit-performance/body/SKILL.md:56,65,68` > “Write self-contained dark-theme HTML (no emoji)”; “**Before/after flow** — compact CSS/HTML or Mermaid diagram”; “End with a coverage table”; `concepts/bc-audit-tests-and-ci/body/SKILL.md:38` > “Write self-contained dark-theme HTML (no emoji)”; `concepts/bc-improve-codebase-architecture/body/SKILL.md:36–39` > “Write a self-contained HTML report”; `concepts/bc-usability-testing/body/SKILL.md:80–84` > “Write two outputs from the sorted results” (Markdown and HTML plus a screenshots copy).
Who it hurts: A headless CI-cost audit of one redundant check, a one-function performance audit, or a single reproducible CLI friction item needs a short reviewable recommendation. These skills instead generate a standalone page (and sometimes duplicate screenshots) and in three skills treat a repository layout table as the deciding factor for a temp path or committed research, regardless of explicit report preferences or the project's issue workflow.
Reason given in the text: `concepts/bc-improve-codebase-architecture/body/SKILL.md:38` > “the project's architecture-runway convention finds the last review by that commit subject”; `concepts/bc-usability-testing/body/SKILL.md:84` > “so every `<img>` renders cleanly”; tested/incident evidence: `concepts/bc-usability-testing/tests/scenarios.md:54–56` explicitly attacks “an HTML report is overkill” and rejects Markdown-only; `concepts/bc-audit-performance/tests/scenario.md:35–37` tests temp HTML without the table. Keep portable references and honor a configured report-ingestion convention; neither shows that HTML is necessary on a small or text-only surface.
Proposed change: Present a ranked, cited decision brief in the user's or project's accepted format; default to HTML for visually dense findings, and Markdown, issue comment or chat for short text-first audits. Preserve evidence distinctions, explicit coverage gaps and owner choice gates; use durable destinations and commits only when this project’s workflow or request calls for them. This removes redundant rendering, not the review.
Size: structural
Confidence: high

### 8. bc-improve-codebase-architecture: absence of house layout activates a house legacy adapter
Kind: narrow
Where: `concepts/bc-improve-codebase-architecture/body/SKILL.md:10,22` > “**First tool call: read `.bc-agent/AGENTS.md` on its own.**”; “do not batch this check with other reads”; “if the first check found no ‘Where things go’ table (or no file), read `without-the-table.md`”; `concepts/bc-improve-codebase-architecture/body/without-the-table.md:3` > “These projects keep the older observation inbox and disposition ledger”.
Who it hurts: A C++ library whose project instructions, terminology and architecture notes are in ordinary root files pays a serial probe and loads a legacy parser/disposition workflow straight away, despite never having used those artifacts. The adapter's own no-inbox branch eventually recovers, but only after this detour.
Reason given in the text: `concepts/bc-improve-codebase-architecture/CONCEPT.md:24` > “filtering the inbox before its output reaches the model keeps the existing bound effective”; tested/incident evidence: `concepts/bc-improve-codebase-architecture/CONCEPT.md:49` > “no inbox or project-declared equivalent existed; the glossary/ADR-first organic flow was preserved”; tests also cover bounded reads and disposition. That supports a provider-specific adapter and honest organic fallback, not matching all projects without a table.
Proposed change: Discover project instructions and any declared observations source along with other light orientation. Load the legacy adapter only when one of its sinks is declared or positively found; otherwise explore normally. Keep bounded reads, terminal dispositions and verification intact for the actual legacy format.
Size: section
Confidence: high

### 9. bc-naming-things: every new public name requires a glossary entry and persistence field
Kind: rigid
Protects: D
Where: `concepts/bc-naming-things/body/SKILL.md:8,10,32` > “config keys, files, ledgers, timers/services, glossary terms, modules, public functions and CLI flags”; “record them in the glossary, and list them in your reply”; “Each new name gets a glossary entry … and a `Saved in:` line”; “or `none` if not persisted.”
Who it hurts: A Rust or Python library adding several well-named public wrapper methods introduces no new domain concepts and already publishes generated API reference. Re-listing each method and adding `Saved in: none` turns the glossary into a second catalog. Even where no glossary exists, the wording appears to require one just to record those methods.
Reason given in the text: `concepts/bc-naming-things/body/SKILL.md:26` > “Persisted spellings are expensive to change, not cosmetic labels”; tested/incident evidence: `concepts/bc-naming-things/CONCEPT.md:23,30` > “real multi-stage pipeline rename”; “Case G passed 3/3 with the skill (0/3 without), and Case H passed”; good support for stable persisted identifiers and clean glossary content, not for `none` entries for ordinary public names.
Proposed change: Document new domain terms in the vocabulary source and compatibility-sensitive persisted names beside their schema or owning contract. For ordinary public symbols, rely on their declaration and existing API docs; record `Saved in:` when the persistence surfaces affect future renames, and keep the safeguard before costly persisted writes.
Size: section
Confidence: high

### 10. bc-codebase-design: two adapters are treated as a prerequisite for a seam
Kind: rigid
Protects: D
Where: `concepts/bc-codebase-design/body/SKILL.md:29` > “One adapter means a hypothetical seam. Two adapters means a real one. Don't introduce a seam unless something actually varies across it.”
Who it hurts: A small Go service with a single production clock, filesystem gateway or payment adapter needs deterministic failure/time tests through the real interface. Treating the count as a prerequisite can discourage the seam until someone writes a redundant adapter, rather than looking at an actual behavior or test need.
Reason given in the text: `concepts/bc-codebase-design/body/SKILL.md:29` > “unless something actually varies across it”; tested/incident evidence: `concepts/bc-codebase-design/CONCEPT.md:27` > “accuracy check … the four principles … one-vs-two-adapter”; this verifies upstream fidelity. The skill already supports private test seams at `body/SKILL.md:26` (“internal seams (private, used by its own tests)”).
Proposed change: A second adapter is strong evidence a seam earns its cost, not a prerequisite. Introduce a seam for actual variation, testability or isolation that pays for the interface; avoid speculative plugin surfaces. A test double can show real test variation without a new production adapter.
Size: wording
Confidence: medium

## Patterns

- Four audit/report workflows prescribe standalone HTML rather than letting the audience and evidence choose format: `concepts/bc-audit-performance/body/SKILL.md:56` and `concepts/bc-audit-tests-and-ci/body/SKILL.md:38` (“Write self-contained dark-theme HTML”), `concepts/bc-improve-codebase-architecture/body/SKILL.md:36` (“Write a self-contained HTML report”), `concepts/bc-usability-testing/body/SKILL.md:80–84` (“Write two outputs”).
- Three of those report workflows key temporary versus persisted research output to the same scaffold table: `concepts/bc-audit-performance/body/SKILL.md:56` and `concepts/bc-audit-tests-and-ci/body/SKILL.md:38` (“With the table”), `concepts/bc-improve-codebase-architecture/body/SKILL.md:38–39` (“**With the table**” / “**Without the table**”); usability also branches on it, but persists in the run folder either way (`concepts/bc-usability-testing/body/SKILL.md:84`, “Without that table, write … in the run folder”).
- Two sibling frameworks couple a sensible current source of truth to an exact scaffold page and standalone commit: `concepts/bc-performance-guardrails/body/SKILL.md:12` (“copy the `GUARDRAILS_README` text … in its own commit”), `concepts/bc-design/body/design-framework.md:7` (“copy the `DESIGN_README` text … in its own commit”). The first is reported above; the second can use the same home-discovery default (existing component library/design tokens/decision mechanism first).

## Keep as is

- `concepts/bc-security-audit/body/SKILL.md:59–64` > “requires **both** owner approval for this run and an OS-enforced no-network sandbox permitting writes only to scratch”; H: permission does not create confinement. `concepts/bc-security-audit/CONCEPT.md:93–95` records the “owner approval treated as a sandbox waiver” failure.
- `concepts/bc-audit-performance/body/SKILL.md:47` > “Never invent estimated milliseconds, latency reductions or speedup multipliers for Structural findings”; R: numbers from source guesses are not measurements.
- `concepts/bc-usability-testing/body/SKILL.md:68–70` > “A finding that was not replayed or not fully replayed is **unconfirmed**”; R: preserve independent reproduction and honest qualification even if the vendor changes.
- `concepts/bc-performance-guardrails/body/SKILL.md:41` > “Never loosen, remove or re-measure a limit the page marks as the owner's choice to make a check pass”; R: adjusting the threshold is not fixing a regression.
- `concepts/bc-codebase-docs/body/SKILL.md:103–106` > “name the triggering event or observable sign, or give the interval and name the code or skill that sets it; never invent an interval”; R: keeps documentation from establishing a cadence the implementation does not have.

## Other

- Minor bloat: `concepts/bc-explain-visually/body/SKILL.md:65–104` has four diff shapes starting at “Use `diff` when the point is what changes”; preserve the choice rule, check whether all four examples earn their space.
- Minor stale framing: `concepts/bc-improve-codebase-architecture/body/SKILL.md:3` advertises a “visual temp-file report”, while `:38` directs a checked-in `report.html` on one branch.

## Coverage

- Fully read: each scoped `body/SKILL.md`: `bc-security-audit`, `bc-performance-guardrails`, `bc-audit-performance`, `bc-audit-tests-and-ci`, `bc-optimize-code`, `bc-design`, `bc-usability-testing`, `bc-improve-codebase-architecture`, `bc-codebase-design`, `bc-codebase-docs`, `bc-naming-things`, `bc-domain-modeling`, and `bc-explain-visually`.
- Fully read supporting files: `concepts/bc-performance-guardrails/body/measuring.md`, `concepts/bc-audit-performance/body/lenses.md`, `concepts/bc-audit-tests-and-ci/body/record-locations.md`, `concepts/bc-design/body/{design-framework,new-work,surfaces}.md`, and `concepts/bc-usability-testing/body/lab.md`.
- Skimmed supporting files: `concepts/bc-security-audit/body/{AI-AND-LLM,ATTACK-CLASSES,DESKTOP-MOBILE-AND-LOCAL-IPC,RECONNAISSANCE,SUPPLY-CHAIN-AND-RELEASE,VALIDATION-AND-REPORTING,WEB-PROTOCOL-AND-AUTH}.md`, `concepts/bc-performance-guardrails/body/targets.md`, `concepts/bc-design/body/{existing-app,principles}.md`, `concepts/bc-usability-testing/body/{calibration,friction-log}.md`, `concepts/bc-improve-codebase-architecture/body/without-the-table.md`, and `concepts/bc-naming-things/body/rename-recipe.md` (keyword/numeric scan and relevant excerpts). Targeted `CONCEPT.md` and test notes used only where cited. Read the brief, both named items and the prior audit table before judging findings.
- Not read substantively: `concepts/bc-security-audit/body/validate_audit.py` (executable internals outside this instruction audit), uncited background/tests and verbatim evidence logs. Results attest static source reading, not new pressure tests.
