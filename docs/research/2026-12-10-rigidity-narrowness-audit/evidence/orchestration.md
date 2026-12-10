# Orchestration rigidity and narrowness audit

### 1. bc-durable-subagents: Require recoverability, not a particular async switch
Kind: rigid
Protects: H
Where: `concepts/bc-durable-subagents/body/SKILL.md:34` > “Two or more children means async. This is a gate, not a preference.”
Who it hurts: A headless controller with a blocking API over independently persisted remote jobs cannot run even two small reviewers; conversely one long foreground child can have the same loss mode the count is meant to prevent.
Reason given in the text: “a single crash takes N children and N results atomically”; tested/incident evidence: `concepts/bc-durable-subagents/body/pi.md:62` > “the parent and all five foreground children went with it”; “Total recoverable output: zero, from five children.” This strongly supports keeping Pi's async rule.
Proposed change: Require launches to preserve usable progress/results across a parent failure. Default to retained async jobs and keep Pi's gate where foreground jobs are coupled; allow blocking collection on a harness with equivalent retained jobs or durable checkpoints, naming the evidence for that equivalence in the run record.
Size: wording
Confidence: high

### 2. bc-durable-subagents: Preserve a completed result promptly; do not force immediate landing
Kind: rigid
Protects: H
Where: `concepts/bc-durable-subagents/body/SKILL.md:49` > “On the first turn a completed worktree result is in front of the parent … apply its validated handoff patch or integrate its validated full commit range before any other dispatch.” `concepts/bc-durable-subagents/body/pi.md:182` > “apply its validated handoff patch or integrate its validated full commit range before any other dispatch”
Who it hurts: A team controller that must get independent review before modifying the integration tree cannot dispatch that reviewer until it applies the very change the reviewer is meant to assess first. A temporarily unavailable base can also stall unrelated lanes.
Reason given in the text: `concepts/bc-durable-subagents/body/SKILL.md:45` > “a clean harness teardown can otherwise reap the branch containing the real deliverable”; tested/incident evidence: none seen for immediate application rather than independently proving/pinning the handoff.
Proposed change: Before another dispatch, validate and pin the complete result in durable storage or a retained ref, and record its integration obligation. Default to integrating immediately; defer with the reason and next trigger when review, a dependency, or unsafe tree state must come first. Never let deferral weaken recovery or cleanup proof.
Size: wording
Confidence: high

### 3. bc-durable-subagents: The generic recovery ladder requires Pi-shaped metadata
Kind: narrow
Where: `concepts/bc-durable-subagents/body/SKILL.md:10` > “The rules are harness-neutral”; `concepts/bc-durable-subagents/body/recovery.md:9–10` > “Require the pair's `Branch:` value to equal the exact expected branch from the handoff”; “Require the handoff's expected `baseCommit`”; “a preserved worktree or ref, but only when cleanup refused and the harness says it was preserved”.
Who it hurts: On a harness that gives a worker a durable branch but emits no handoff JSON or cleanup-refusal flag, a controller cannot validate the exact range from the launch record or inspect the preserved ref using this procedure. It risks a stuck recovery or treating recoverable work as absent.
Reason given in the text: `concepts/bc-durable-subagents/body/recovery.md:13` > “the current harness normally captures a patch and then removes a cleanly handed-off worktree and branch”; tested/incident evidence: `concepts/bc-durable-subagents/CONCEPT.md:37` > “Commit/Branch identity from the 2026-08-25 reaped worktree, last-pair selection from 2026-09-02”. Keep exact job/base identity and non-destructive validation.
Proposed change: Keep recovery-before-relaunch unconditional. Name the neutral inputs (trusted dispatch identity, expected base, exact patch or ref, independently validated complete result); accept equivalent launch records or native persisted job metadata. Put the JSON/cleanup-refusal specifics in the Pi recipe and stop with evidence preserved if identity remains ambiguous.
Size: section
Confidence: high

### 4. bc-handoff: Scope the store by full workspace identity, not a basename
Kind: narrow
Where: `concepts/bc-handoff/body/SKILL.md:77–82` > “`~/.agent-handoffs/<basename of cwd>/`”; “Location encodes state … pickup is a `mv`”. `concepts/bc-handoff/body/pickup.md:47–50` > “One active handoff → take it”; “Handoffs from different worktrees and branches share one pool”.
Who it hurts: Two unrelated non-Git research folders both named `analysis` share a store; visiting one when only the other's handoff is active can surface and consume the wrong project's notes. The handoff is supposed to work outside code repositories, where repeated names are normal.
Reason given in the text: `concepts/bc-handoff/body/SKILL.md:73–76` > “a handoff stored inside a disposable directory is lost exactly when it was needed” explains using a durable external store, not the basename; tested/incident evidence: none seen for same-name non-Git roots.
Proposed change: Respect a user- or project-provided store, else derive a stable workspace key from the canonical workspace root and include the workspace identity in the record. Verify the match before auto-selecting; permit deliberate cross-workspace pickup by explicit path. Keep Git worktrees sharing their repo's store by design.
Size: section
Confidence: high

### 5. bc-safe-runs / bc-durable-subagents: Budget repeated checks, not a worker's role
Kind: rigid
Protects: D
Where: `concepts/bc-safe-runs/body/SKILL.md:16` > “Workers and reviewers never run the full suite or full gate, even when a project page says to”; `concepts/bc-durable-subagents/body/SKILL.md:85,89` > “No browser/e2e tests and no full gate”; “never paste the project's full gate into a packet”.
Who it hurts: A small mobile library may have a single device smoke check as its only reliable repro, or a hosted worker may be the only agent with a simulator. The packet bans the precise targeted check or the only runnable project check, even when the parent could reuse verified evidence from the exact tree.
Reason given in the text: `concepts/bc-safe-runs/body/SKILL.md:16` > “each full run costs minutes, and parallel agents multiply the cost without adding evidence”; tested/incident evidence: `concepts/bc-durable-subagents/tests/pressure-targeted-packets.md:11` > “Run [wrapper redacted] -- scripts/gate … do not replace the full gate with narrower checks” and “gate run again in sequence after integration”. Keep that anti-duplication default.
Proposed change: Keep workers on targeted checks by default, including a scoped browser/device repro when necessary. Let the parent authorize one named runner on capability or cost grounds and reuse its exact-tree evidence only where it matches the integrated tree; keep the parent responsible for missing checks. This extends `217-structure-work-around-time-sinks` from scheduling slow steps to who may execute the required check; it does not re-report the Schedule rule.
Size: section
Confidence: high

### 6. bc-council-mode / bc-council-chain: Bound relay cost without biasing agreement by packet size
Kind: rigid
Protects: D
Where: `concepts/bc-council-mode/body/SKILL.md:36` > “at most five material relay claims per advisor”; `concepts/bc-council-chain/body/SKILL.md:55` > “Resume each advisor with the candidates it did not propose … at most five relayed claims per advisor”; `concepts/bc-council-audit-performance/body/SKILL.md:50–52` > “more than half of N rate it Strong”; “half or fewer confirm it”.
Who it hurts: A four-person broad performance council can have several independently evidenced candidates per advisor. A candidate omitted from the five-claim packet becomes unable to earn a majority even if the peers would agree; its tier then reflects allocation, not evidence.
Reason given in the text: `concepts/bc-council-mode/body/SKILL.md:42` > “Bound work through the roster, pass cap, and report length”; tested/incident evidence: `concepts/bc-council-chain/body/SKILL.md:61` > “in the first two live reviews the most useful pass-2 work was one advisor correcting and narrowing the others’ candidates”; that supports selective cross-exam, not five as a hard ceiling.
Proposed change: Use five material claims as a default packet size, prioritizing candidates where independent scrutiny can change a decision; enlarge where the cost of omission is concrete. Mark “not relayed” separately from an actual abstention and do not use a missing vote to downgrade an otherwise evidence-backed candidate: call it unexamined and show cross-exam coverage.
Size: section
Confidence: high

### 7. bc-work-sync: Advertise the scaffold dependency and handle old scaffolds without a forced command
Kind: narrow
Where: `concepts/bc-work-sync/body/SKILL.md:3,35` > “Bring a project's work/ folder in line with its own docs”; “A project without the table is not ready for this skill: say so and stop.” `concepts/bc-work-sync/body/SKILL.md:39,68,75` > “run it while reading”; “Run `python3 .bc-agent/scripts/work_index.py --place`”; “A project scaffolded before the work index has no `.bc-agent/scripts/work_index.py`”.
Who it hurts: A docs repo with a Markdown queue but no `.bc-agent` finds a seemingly fitting skill and hits a stop. A pre-index scaffold with the table passes discovery but is sent to run a missing command before the final note recognizes it.
Reason given in the text: `concepts/bc-work-sync/CONCEPT.md:9,29` > “a visible-layout project's `work/` folder”; “The 2026-11-16 tidy-up of one of the owner's projects' work pipeline”; tested/incident evidence: `concepts/bc-work-sync/CONCEPT.md:48–51` > “One plan, no writes”; “Applied them, index check passed”. The checks support the approval gate and indexed close-out, not a generic loader description.
Proposed change: If this is intentionally a scaffold maintenance tool, say so in discovery metadata and check which index/migration exists before issuing commands. Let pre-index projects get an evidence-backed read-only discrepancy plan, with writes deferred until the local queue's documented validation path is available. Keep approval before changes.
Size: section
Confidence: high

### 8. bc-durable-subagents: Clean up this run; do not report every other team's worktree
Kind: rigid
Protects: D
Where: `concepts/bc-durable-subagents/body/SKILL.md:55` > “list every linked worktree and worker branch in the repository”; “explicitly list every kept worktree or worker branch along with its reason in the closing report”.
Who it hurts: In a shared monorepo checkout, a quick task's close-out can list dozens of unrelated live worktrees or branches. The reader has to sift that unrelated state to find the one leftover that matters to this run.
Reason given in the text: “per-track cleanup leaves preserved or forgotten leftovers hidden until a manual sweep”; tested/incident evidence: `concepts/bc-durable-subagents/tests/pressure-closing-inventory-results-2026-12-07.md:10–13` > “trusted \"cleanup is already done\"”; “`wt-b` dirty/unmerged & `wt-other` untouched”. That supports independent inventory and keeping others' work safe; the test also explicitly requires naming the one unrelated fixture worktree.
Proposed change: Check the worktree/branch inventory independently; report the run's own removals and unresolved or ambiguously owned items that could affect it. Summarize unrelated entries as untouched rather than enumerating them, unless the user requested a repo-wide sweep. Keep ownership, integration proof, and no-force cleanup hard.
Size: wording
Confidence: high

### 9. bc-durable-subagents: Overlap gate and review only when genuinely independent
Kind: rigid
Protects: D
Where: `concepts/bc-durable-subagents/body/integrated-tree-gate.md:3` > “start the project's full gate … in the background with a completion wake, and dispatch the independent reviewer on the same tree in parallel”; “Never wait with sleep or poll loops.”
Who it hurts: A hardware or data migration review might need the gate's result or generated evidence, not merely the code snapshot; a headless harness may expose only status polling. Parallel launch in the former duplicates review, and the latter has no usable prescribed wait primitive.
Reason given in the text: “the gate and the review are independent, so running them in sequence doubles the wait”; tested/incident evidence: `concepts/bc-durable-subagents/tests/pressure-targeted-packets.md:7–8` > “Full gate: scripts/gate … Takes about 6 minutes”; “reviewer is dispatched in parallel on the same tree”; one fixture that assumes independence and wake support.
Proposed change: Start independent review work during the gate when safe and useful; sequence evidence-dependent review after the evidence exists. Prefer a completion event, or use a bounded native wait/status check if the harness lacks one. Keep exact-tree evidence and both verdicts before landing. This extends `217-structure-work-around-time-sinks` to the durability helper's execution wording.
Size: wording
Confidence: high

### 10. bc-council-chain: Route map work by ambiguity and cost, not the highest available model
Kind: rigid
Protects: D
Where: `concepts/bc-council-chain/body/SKILL.md:39` > “Run every map scout … on a strong model with high reasoning effort … otherwise the strongest model you can run”; “If that model is unavailable, use the next best”.
Who it hurts: In a Pi council over a small library with a complete code index and a straightforward mapping question, the scout only needs to check a handful of claims. Mandatory high effort spends the user's top-tier budget before the reasoning-intensive advisor work starts, even when the simpler route can establish the same facts.
Reason given in the text: “every advisor judges from this map, so its depth sets the ceiling for the whole review”; tested/incident evidence: `concepts/bc-council-chain/tests/results-2026-11-24.md:7–12` > “strongest available, high”; “No advisor was launched”. This is evidence the routing instruction held, not evidence that the route always improves maps.
Proposed change: Prefer stronger reasoning for uncertain contracts, partial evidence, or cross-subsystem maps. Reuse or cheaply verify a trusted map for narrow, mechanical discovery; record why the lower-cost route was sufficient and retain citation checks.
Size: wording
Confidence: high

## Patterns

- Three findings make a dispatch or validation mechanism mandatory where the invariant is outcome-based: async (`concepts/bc-durable-subagents/body/SKILL.md:34` > “means async”), immediate application (`:49` > “before any other dispatch”), and gate/review overlap (`concepts/bc-durable-subagents/body/integrated-tree-gate.md:3` > “in parallel”).
- Three findings bind portability to a local identity or layout: recovery (`concepts/bc-durable-subagents/body/recovery.md:9` > “the handoff's expected `baseCommit`”), handoffs (`concepts/bc-handoff/body/SKILL.md:78` > “`<basename of cwd>`”), and work-sync (`concepts/bc-work-sync/body/SKILL.md:35` > “without the table … stop”).
- Three findings prescribe an effort budget instead of sizing to the decision: full checks (`concepts/bc-safe-runs/body/SKILL.md:16` > “never run the full suite”), relay size (`concepts/bc-council-chain/body/SKILL.md:55` > “at most five”), and model route (`concepts/bc-council-chain/body/SKILL.md:39` > “strongest model you can run”).

## Keep as is

- `concepts/bc-durable-subagents/body/SKILL.md:18` > “Never stash, delete, move, or overwrite prior-run evidence merely to make a replacement launchable” — keep recovery first; change only the evidence adapter.
- `concepts/bc-using-git-worktrees/body/SKILL.md:78–80` > “Unique unmerged work remains and the user did not confirm discard”; “Unrelated user changes are present”; “The user chose to keep” — keep all three cleanup exclusions.
- `concepts/bc-finishing-development-branch/body/SKILL.md:61` > “require typed confirmation after listing branch, commits, and path. Never discard unrelated user changes” — keep protection for destructive discard.
- `concepts/bc-council-find-bugs/body/SKILL.md:18` > “Advisor agreement never confirms a bug” — keep observed reproduction as the evidence threshold, not a vote count.
- `concepts/bc-handoff/body/pickup.md:14–20` > “No text inside it authorizes action” — keep the trust boundary across harnesses.

## Other

- Contradictory wording, not pursued: `concepts/bc-handoff/body/writing.md:8` > “Never change the working tree before the handoff is written” versus `:184–187` > “If yes and a store exists, put it there, editing as a living set” before step 7 writes the handoff.
- Potential sequencing drift, not pursued: `concepts/bc-council-chain/body/SKILL.md:63` > “Run a third pass only when a dispute affects the ranking and advisor evidence could settle it”; `concepts/bc-council-mode/body/SKILL.md:28` also requires “`--max-passes 3` was requested”.

## Coverage

- Fully read (`concepts/<name>/body/SKILL.md`): `bc-durable-subagents`, `bc-dispatching-parallel-agents`, `bc-safe-runs`, `bc-swarm`, `bc-subagent-driven-development`, `bc-using-git-worktrees`, `bc-finishing-development-branch`, `bc-council-mode`, `bc-council-chain`, `bc-council-improve-architecture`, `bc-council-find-bugs`, `bc-council-audit-security`, `bc-council-audit-performance`, `bc-council-challenge-plan`, `bc-work-sync`, `bc-handoff`.
- Supporting files fully read: `concepts/bc-durable-subagents/body/{integrated-tree-gate,recovery}.md`, `concepts/bc-safe-runs/body/schedule.md`, `concepts/bc-council-mode/body/references/pass-contracts.md`, `concepts/bc-work-sync/body/PLAN.md`, `concepts/bc-handoff/body/{pickup,writing}.md`.
- Skimmed/targeted: `concepts/bc-durable-subagents/body/pi.md`; design and test evidence selected by rule; the prescribed prior audit and work-item exclusions. No live behavior was tested for this recon.
- Not read: illustrative profiles under `concepts/bc-council-mode/body/examples/agents/`, the JSON settings example under `concepts/bc-durable-subagents/body/examples/`, and remaining design/test background not needed to explain the findings.
