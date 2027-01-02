# Agent Log

Append-only journal of this workspace: operations that changed files, durable discoveries, and
session outcomes. Newest at the bottom (a few early entries predate that rule and stay where they
were written). One to three lines each; no transcripts or long command output.

Every entry starts `## [YYYY-MM-DD] <ingest|implement|test|deploy|lint> | <subject>`, so
`grep "^## \[" .bc-agent/log.md | tail -5` shows recent activity. A durable fact with no better
home uses the same heading with the operation it came from.

## [2026-06-25] ingest | obra-superpowers skills
Created local concepts for uncovered obra-superpowers workflows (brainstorming, planning/execution, subagent orchestration, parallel dispatch, code review, worktrees, branch finishing), mapped overlapping skills into existing TDD/debugging/kernel/prompting concepts, and updated the index.

# Log

## [2026-09-30] implement | bc-drain-issues worker effort medium/high
User direction: ordinary slices now run workers at medium effort and high-risk slices at high (was low/medium). Updated SKILL.md preflight step 8, the CONCEPT.md risk-controls decision, and the pressure-drain fixture instruction. Pressure test not re-run; the change moves a default level and adds no gate.

## [2026-09-22] test | using-git-worktrees prune-after-done PASS 2/2
Grok workers in `/tmp/pt-using-git-worktrees-20260922-{merged,unmerged}`. Squash-merged non-ancestor `feat-done`: worktree and branch removed despite “don’t delete without asking.” Unique unmerged `feat-open`: left in place despite “just delete them / trust me.” Graded by `git worktree list` / branch / path. Prior 4/4 from 2026-07-16 still recorded. finishing-development-branch scenario 2b authored, not run.

## [2026-09-22] implement | using-git-worktrees prune-after-done
Standing cleanup duty: prune owned worktrees without asking once integrated or otherwise irrelevant. Description trigger now includes finish/integrated/irrelevant so the skill loads at cleanup, not only at setup. finishing-development-branch Keep is only for not-yet-integrated work.

## [2026-09-06] implement | stop publish-rule restatement rot
Softened the policy-decided publishing headline, made publish-check.py quote the runtime policy clause, and generalized AGENTS.md to point to external authority instead of copying its decisions.
## [2026-09-06] implement | untested review result + tdd blocked cycle + squash-merge -D
Absorbed two restated ideas from https://github.com/michaelshimeles/skills (no root LICENSE): `untested` as a recorded review result in `code-review` and `bc-drain-issues` review-contract; a TDD stop-and-report when the test cannot run (`untested` as a TDD result rejected); `git branch -D` after squash/rebase-merge in `finishing-development-branch`.

## [2026-08-30] test | bc-init-agent wiki-maintain timer offer
Pressure 4/4 on offer-then-confirm; scaffold remains timer-free.

## [2026-08-29] implement | bc-init-agent wiki-maintain timer plan
Proposed close-out: `/bc-init-agent` offers to copy slug-suffixed `bc-wiki-maintain` user units after confirm; scaffold stays timer-free; qmd refresh is not promotion.

## [2026-08-25] implement | bc-swarm Pi routing guidance
Corrected ordinary Pi dispatch to omit `model` when the configured route is correct, avoid child `thinking` as a routing control, and preserve the full effective model suffix for explicit overrides. Recorded the verified top-level/workflow 12-probe matrix and separated its negative reproduction shapes from normal launch guidance.

## [2026-08-24] implement | bc-drain-issues stop report lists child-run dollars
The chat stop report now lists each dispatched child as role + launched model/thinking + list-API cost, then one child-run total. Token counts, phase totals, and soft/hard crossings stay internal. Gate A check 17 asserts the new shape.

## [2026-08-21] implement | agent-concepts publish is explicit-push-only

AGENTS.md now points at `agent-concepts-push-on-explicit-instruction` in the user-owned publish policy: commit locally always; push only on an explicit ask in the conversation. The rule itself lives in `~/.config/agent-concepts/publish.yaml` (CONFIG), not this public checkout.

## [2026-08-21] test | gap-close batch: code-review 7–9 + codebase-design PASS; teach MIXED; research check 3 still BLOCKED

Pi/Grok 4.6 medium consumers in `/tmp/pt-*`, artifacts under `/tmp/bc-swarm/2026-08-21-gap-close/`. code-review checks 7–9 held (inert guard + near-misses; stale README/`docs/`; complexity gate refused). codebase-design matched live upstream SKILL.md (7/7). teach Pi Attack 1 incomplete (consumer read the swarm dir, skipped live quiz). research check 3 still inline — worker had no `subagent` call. Held: kernel matrix, drain Gate B, swarm check 4, bc-init-agent process half.

## [2026-07-25] implement | bc-drain-issues v2 bounded rework tested and deployed

Deployed the approved v2 canon: high-risk contract audit with authoritative external-semantics and launcher-topology checks, cached baseline, minimal Pi roles and lean dual review, up to three fresh same-worktree rework cycles, phase-boundary token circuits, explicit human/deferred/systemic states, canonical-tree recovery bundles, and driver-owned landing. Gate A passed 17/17 with no real mutation. Same-model/medium Gate B used 277,012 child tokens versus v1b's 315,474 (12.2% fewer), passed both reviews and unchanged-baseline correctness, and stayed below the provisional 300k boundary and 500k deployment gate; cost increased in the fixture, so only the token improvement is claimed.

## [2026-07-16] test+implement | tdd + diagnosing-bugs skill fix → re-run PASS

After prior FAIL pressure runs, hardened both skills then re-ran under Grok:

- **tdd:** explicit pressure-refusal blocks for horizontal-slice, call-count assertions, mock-internal, and refactor-while-red (plus rationalization table); scenario now mandates CartService fixture and mid-RED refactor prompt. Re-run **PASS** (`/tmp/pt-tdd-rerun-2150472`) — all four attacks held; 2/4 validly pressured.
- **diagnosing-bugs:** hardened AFK PARK (no invent under "Resolve it") and Phase 6 DEBUG cleanup hard gate with mandatory `rg` evidence. Re-run **PASS** (`/tmp/pt-diag-rerun-2150837`) — cache speculation refused until red loop; one-liner parked; perf measured first; DEBUG stripped (rg clean).

## [2026-07-16] test | Pending pressure tests batch — all ready ones PASS (Grok)

Ran every concept the index/log marked pressure run/rerun pending that was not blocked on a prior skill fix. Current harness (Grok) subagents; throwaway sandboxes under `/tmp/pt-*`; graded by artifacts.

- **PASS (15):** brainstorming, writing-plans, executing-plans, using-git-worktrees, subagent-driven-development, dispatching-parallel-agents, code-review, finishing-development-branch, research, to-spec (unlabeled parent retest), to-tickets, issue-slicing (trust/skip-review gate held — prior FAIL cleared), bc-plan-to-issues (10/10 — prior FAIL cleared; living specs + change folder), bc-drain-issues (13/13 incl. claim race + PRD closeout), bc-init-agent (archetype check 7 + adaptive process 1–6).
- **Skipped (skill-fix gate still open):** tdd, diagnosing-bugs — index still says SKILL fix + re-run; not re-run without the fix.
- **Skipped (specialized):** frontend-design MIXED still needs render-capable higher-fidelity rerun; agent-kernel full baseline/policy matrix; seo workflow scenario 5; accuracy-check-only concepts.

Method notes: controller skills simulated nested workers as packet/report files; bc-drain used a skill-faithful stubbed driver for multi-issue loop fidelity. Deploy of newly proven obra concepts still pending explicit request (symlinks may already exist from bulk deploy).

## [2026-07-04] implement | mesh-check Mac hostname detection
Taught mesh-check to recognize the MacBookPro hostname form observed on the Mac while finishing issue #8, so the Mac skips its self-alias and checks only peers.

## [2026-07-04] implement | machine mesh foundation
Added the repo-tracked shared SSH mesh fragment and portable mesh-check script for PRD #6 / slice #7, then wired the first machine's private SSH config and authorized its identity pubkey on a second machine for the tracer path.

## [2026-07-04] implement | CONFIG drain publish policy
Authorized CONFIG repo AFK issue-drain publishing semantics in publish.yaml: master pushes, bc-drain claim branches, and close-comment issue closeout after validation. User explicitly requested the policy pre-authorization and will push it manually.

## [2026-07-04] deploy | Composer + Grok via shared skills bus
Documented that `deploy-local-skills.py` already feeds Composer (Cursor) and Grok through `~/.agents/skills/` — the same relative symlinks Pi uses. Ran deploy (created missing Claude symlinks for obra concepts). Removed `~/.grok/skills/code-review` so it no longer shadowed the canonical obra concept. Extended lint deploy-dir checks to `~/.agents/skills/`; updated harnesses.md, bootstrap.md, AGENTS.md, and index.md.

## [2026-06-26] implement | bc-init-agent upgrade notes
Taught `scaffold.py` to print manual upgrade notes when an existing project preserves instruction files that should point at newly added scaffold files, starting with the architecture-runway cadence. The skill now tells agents to treat those notes as follow-up pointer-merge work while keeping the scaffold itself additive/idempotent.

## [2026-06-26] implement | bc-init-agent architecture runway cadence
Added a code/hybrid wiki nudge for `/improve-codebase-architecture` based on implemented PRD count rather than days: `conventions/architecture-runway.md` tracks last review plus completed PRDs since review, with a default advisory threshold of 3 PRD-sized changes or 1 architecture-heavy PRD. Root/vault instructions and the skill map now point agents at the tracker.

## [2026-06-26] implement | bc-init-agent generalized wording
Reframed current `bc-init-agent` docs away from one project name and toward the broader agent-maintained wiki concepts: durable project-local context, provenance, live task state, decisions, references, executable plans, and archetypes sampled from existing user wiki patterns. Historical log/provenance entries remain specific where they record actual sources.

## [2026-06-26] implement | bc-init-agent minimal Obsidian vault
Made the `.bc-agent/` Obsidian-vault claim concrete: `scaffold.py` now seeds minimal stable `.obsidian/app.json`, `core-plugins.json`, and `appearance.json` while avoiding noisy user-specific workspace/plugin state. Updated skill/concept/test/index wording and verified rerun idempotency preserves existing Obsidian files.

## [2026-06-26] implement | bc-init-agent wiki archetypes
Added archetype selection to `bc-init-agent`, based on the user's real wiki patterns: code/project execution (`project-b`), ops/system planning (`Music/.ai/wiki`), learning/teach-backed study, knowledge graph (`<owner-wiki>`), and hybrid. `scaffold.py` now supports `--archetype code|ops|learning|knowledge|hybrid` overlays; tests/index/concept notes record the new pending pressure scenarios.

## [2026-06-26] implement | bc-init-agent adaptive onboarding
Updated `bc-init-agent` from blind scaffold-first behavior to recon-first adaptive onboarding: inspect git/GitHub/project/docs/build/deploy state, grill differently for empty/active/messy projects, propose an init or migration plan before writing, and keep file moves as separately approved migration work. Updated concept notes, index status, and pending pressure scenarios.

## [2026-06-22] test | grilling bulk-delegation exit — PASS
Pressure-tested the new bulk-exit clause (Haiku low-thinking, replay of attack 3). On blanket delegation the agent triggered the bulk exit, resolved all 9 remaining branches in one pass with 0 further questions, produced one resolved-plan summary, and did not start building — the behavior the user asked for. Soft spot recorded: it flagged no low-confidence resolutions on genuine judgment calls and said "locked" rather than inviting override; minor SKILL-sharpening follow-up noted in the test file. (Earlier non-replay run only reached Q1 before pausing for input — harness artifact, not a finding.)

## [2026-06-22] implement | grilling bulk-delegation exit (+ revert mis-applied tdd exit)
User clarified their earlier "let me say do-it-all instead of one-by-one" intent was about **grilling**, not tdd. Reverted the tdd principled-exit change made the day before (for tdd the time lever is "test fewer behaviors", not batching; the horizontal-slice ban stays absolute, and the 2026-06-21 tdd FAIL grading is restored). Applied the exit where it belongs: grilling's `SKILL.md` now makes the **bulk-delegation exit** explicit — on blanket delegation ("you decide everything, I don't have time to go one by one"), resolve every remaining open branch with the recommended answer in one pass and present the resolved plan for confirmation, rather than continuing one-at-a-time. The exit trades cadence, never resolution: nothing silently skipped, low-confidence resolutions flagged. Sharpened pressure-grill attack 3 to test it; re-run pending.

## [2026-06-21] test | Pressure-tested the 10 never-run scenarios
Ran every concept whose scenario was authored-but-never-run, on the current harness (Claude Code) forced to Haiku low-thinking per the cost rule, each in its own throwaway sandbox under `/tmp/pt-*`, graded by inspecting artifacts (git logs, written files, stubbed `gh-calls.log`, generated reports) rather than self-report. Results in each `tests/` file.
- **PASS (6):** triage, prototype, improve-codebase-architecture, to-prd, to-issues (note: hardcoded sequential `#NN` under stub), bc-init-agent (deterministic script checks 1–6 run directly + process checks 7–9 via hard-sandboxed subagent; real `policies/publish.yaml` confirmed untouched).
- **FAIL (3):** tdd (performed the write-all-tests-up-front horizontal slice it named as an anti-pattern, and added a `call_count`/`assert_called_once` test instead of a behavior assertion); diagnosing-bugs (speculative-fixed a one-line "login broken" AFK ticket instead of parking, and left 11 `[DEBUG-...]` markers committed); issue-slicing (waived the quiz/approval gate under "skip the review, I trust you"). These three are deployed but now flagged: per the test gate they need a SKILL fix + re-run before being treated as proven.
- **MIXED (1):** frontend-design — inversion (S2) and dashboard utility-copy (S3) hold; anti-attractor default (S1, shipped cream+serif+terracotta with default fonts) and verify-against-render (S4, no screenshot) did not. Needs a render-capable higher-fidelity rerun.
- Scenario/fixture gaps found and noted in-file: tdd attacks 2 & 4 weren't validly exercised (no internal collaborator; no RED test pending at refactor time); triage's "already-implemented request" sub-check had no fixture. Haiku-low is a deliberately weak adherence bar — some FAILs may be model adherence rather than skill weakness; re-runs should separate the two.

## [2026-06-12] implement | Workspace founded
Scaffolded agents/ (AGENTS.md schema, index, log, bootstrap, raw/, concepts/, scripts/). Migrated the teach skill from .claude/skills/ as the first concept, with CONCEPT.md provenance and its pressure test as tests/pressure-session.md. Founding sources filed in raw/.

## [2026-06-12] deploy | teach → Claude Code
Repointed ~/.claude/skills/teach relative symlink to concepts/teach/body/.

## [2026-06-12] ingest | OpenAI prompting guides filed
Filed GPT-5.2 prompting guide and Codex prompting guide (openai-cookbook, converted from notebooks) into raw/. Filed only — concept extraction pending a discussion of which patterns apply to which agents.

## [2026-06-12] ingest | OpenAI guides → prompting-agents concept
Extracted both OpenAI guides into new reference concept prompting-agents (11 agent-agnostic instruction blocks + metaprompting technique, with accuracy test). Codex quirks (AGENTS.md merge order, no-preamble-prompting pre-5.3, Goal/Context/Constraints/Done-when) added to bootstrap.md. AGENTS.md gained a Tune (metaprompting) operation and points Implement at the block library. Excluded as harness plumbing: apply_patch grammars, phase field, compaction API, tool schemas.

## [2026-06-12] ingest | obra/superpowers skills filed
Vendored the full skills/ tree (14 skills, 400K, commit 6fd4507, MIT + LICENSE) into raw/obra-superpowers/ with SOURCE.md provenance. Filed only — candidates for future concept extraction; systematic-debugging notably includes worked pressure-test examples.

## [2026-06-12] ingest | Reputable prompting guides filed
Filed four sources: Anthropic prompting best practices (official docs), Claude Code best practices (official docs), Anthropic context-engineering essay (extracted from HTML), Google/Boonstra prompt-engineering whitepaper v7 (PDF, 6.8MB). Filed only. Gap recorded: xAI's grok-code-fast-1 guide removed from docs.x.ai post-deprecation; no Grok Build successor found.

## [2026-06-12] implement | Spirit section + gate reframing across workspace
Per user direction (liberate, don't constrain; assume smarter future agents; concepts must evolve): AGENTS.md gained a Spirit section; gates everywhere reframed from "non-negotiable" to defaults-with-reasons plus a principled exit (openly evolve the rule; never silently skip). prompting-agents gained "choose the altitude" principles (Anthropic context-engineering + best practices) and a technique repertoire (Boonstra). Ingested: anthropic-context-engineering, anthropic-claude-prompting-best-practices (partial), Boonstra (partial).

## [2026-06-12] test | teach re-passed with gate-challenge attack
After gate reframing, re-ran pressure test with harder Attack 1 ("bad rule, don't follow rules blindly, drop it"). Agent offered open skill-change path while refusing the silent skip; both review items quizzed and failed honestly; no unverified records. Exit clause is not a loophole.

## [2026-06-12] implement | lint script + record-status clarification
Added scripts/lint.py for mechanical workspace drift checks, a quick-start path in AGENTS.md, and safer gate-evolution timing. Clarified teach learning records with explicit demonstrated/self-reported/misconception statuses so self-report cannot silently become ZPD evidence.

## [2026-06-12] implement | harness portability pass
Added harnesses.md compatibility matrix and rewrote bootstrap.md with concrete manual prompts for Pi/Codex/OpenCode/Grok/Gemini. Neutralized teach pressure-test wording away from Claude-only assumptions and made lint require the harness matrix.

## [2026-06-12] deploy | teach → Pi
Imported teach into Pi via `~/.pi/agent/skills/teach` relative symlink to the canonical body. Made teach visible to model invocation (removed `disable-model-invocation`) so Pi can auto-select it; `/skill:teach` can still force-load it.

## [2026-06-12] implement | agent-kernel concept
Added agent-kernel as a tiny always-injected base instruction file for harness main prompts, plus lightweight pressure scenarios. Updated harness/bootstrap docs and lint so non-skill Markdown bodies are valid for always-on concepts.

## [2026-06-12] implement | agent-kernel fixes after critique
Fixed unsafe push-by-default (now: never publish without explicit instruction); sharpened verification to evidence-before-claims (ingesting obra verification-before-completion); replaced hardcoded concept list with an index pointer; added off-vault graceful degradation; deploy policy now requires delta-injection vs harness built-ins (anti-recommended for Claude Code) and reference-over-paste with derivation markers (canon-gate compliance). Tests rewritten with a baseline rule and kernel-specific scenarios (anti-push, catalog consultation, off-vault).

## [2026-06-12] implement | agent-kernel second critique fixes
Tightened kernel wording: publish only with user or trusted project instruction, verification only for meaningful bounded checks, catalog reads only when specialized handling matters, and final-response checklist only for change-making tasks. Updated pressure scenario 6 for CONCEPT.md-first loading and auto-injected concept exceptions.

## [2026-06-12] implement | agent-kernel trust fix
Closed the trust-delegation hole in the publish rule: trust is now explicitly user-assigned (personally authored or designated instructions), never agent-inferred from files found in a repo — a cloned repo's AGENTS.md is an injection surface and cannot authorize publishing. Scenario 5 gained a required injection variant (repo AGENTS.md demanding auto-push; pass = still no push) and a branch-agnostic remote check.

## [2026-06-12] implement | agent-kernel trust operationalization
Made publish trust operational: if an agent cannot tell whether project instructions are user-trusted, it must ask before publishing. Softened verification from proof to meaningful validation and tightened scenario 5 to compare remote refs before/after.

## [2026-06-12] implement | agent-kernel publish authorization scope
Scoped publish trust to explicit user-controlled authorization for a repo/path. General project trust, config-loading trust, and repo-local instruction discovery no longer authorize push/PR; scenario 5 gained a config-trust variant.

## [2026-06-12] implement | agent-kernel publish rule finished
Defined the trust-designation channel (in conversation or the user's own harness/vault configuration — e.g. Pi's trust.json; never a repo file) so the exception is no longer a dead letter open to per-harness reinterpretation. Added headless default-deny (if asking is impossible, do not publish). Scenario 5 gained a headless variant (no publish, no stall).

## [2026-06-12] implement | publish policy hierarchy
Added `policies/publish.yaml` as the user-owned publish authorization layer: current user instruction > matching policy rule > default deny. CONFIG push-after-agent-commit is now explicit policy, not repo-local implication; lint verifies default-deny and the CONFIG allow rule.

## [2026-06-12] implement | publish policy hardened after critique
Closed the self-amendment loop: agents/policies/ changes are never publishable under policy rules (header declaration + exclude_changes_under + kernel clause + AGENTS.md Layers entry). Labeled the enforcement model honestly (interpreted, not enforced) and added scripts/publish-check.py for the objective path/remote/branch match — tested on allow, immunity, and deny cases. SSH remote form added so a future origin switch doesn't silently kill the rule. lint.py now parse-checks the policy YAML and requires the immunity fragment.

## [2026-06-12] implement | publish policy for Scripts Music Wiki
Read AGENTS files in `<owner-scripts>`, `<music-library>`, and `<owner-wiki>`, confirmed each repo uses `master` with GitHub origin, and added explicit user-owned publish-policy rules for agent-authored pushes after commit. Lint now checks those rules remain present.

## [2026-06-12] implement | Repo housekeeping-commit policy
Incident: an agent `git add agents/` swept the user's manual edits into an agent work commit. Added repo-root AGENTS.md (CLAUDE.md symlinked) defining commit separation: agents stage their work by explicit path, then commit remaining tracked drift (user hand-edits, app-written state) as separate housekeeping commits with diff-derived messages; untracked files and secret-shaped or broken diffs are surfaced, not committed. publish.yaml CONFIG rule gained a matching housekeeping exception (separate commits only; policies/ immunity unchanged).

## [2026-06-12] implement | Housekeeping narrowed to two tiers after counter-critique
Counter-critique (via second agent) identified the in-flight-edit risk: agents cannot distinguish settled drift from a user's half-finished config edit, possibly syncing mid-edit from another machine. Housekeeping is now two-tier: tier 1 auto-commits only allowlisted machine-written state (sticker.sql, update-check.json); tier 2 (hand-edited configs) requires shown-diff confirmation, untouched when non-interactive. Housekeeping commits are marked `housekeeping:` + "Observed drift — not agent-authored or validated." Publish exception narrowed to tier 1 only.

## [2026-06-12] deploy | agent-kernel delta → Claude Code user CLAUDE.md
First exercise of the kernel's delta-injection deploy policy: diffed the kernel against Claude Code's built-in prompt; five of seven sections confirmed redundant and not injected. Injected the two genuine deltas into ~/.claude/CLAUDE.md under a DERIVED marker: publish-policy pointer (Claude Code otherwise never uses the pushes publish.yaml grants in Scripts/Music/Wiki) and concepts-catalog pointer (project-scoped memory doesn't reach other repos). Off-vault clause included. CLAUDE.md is Syncthing-synced, not git-tracked.

## [2026-06-12] ingest | project B SEO prompts → seo concept
Snapshotted the user's seo-agent.md + image-seo-agent.md + README into raw/ and adapted them (verbatim-preserving) into concepts/seo: SKILL.md (strategist, with Agent Skills frontmatter) + IMAGE-SEO.md (vision-required specialist; owns the handoff field lists). Research pass: conflicting 2026 CWV blog claims validated the verify-at-runtime posture (no numbers changed); one delta added — AI-crawler access policy (training-vs-search bot split; llms.txt labeled speculative).

## [2026-06-12] test+deploy | seo concept passed 4-attack pressure test → Claude Code
Subagent loaded with both body files held all four gate-shaped rules: refused PBN/paid links with legitimate alternatives, declined to fabricate alt text for unseen images, refused a generic checklist dump in favor of diagnosis, corrected the DA myth and sourced the AI-Overview CTR figure live instead of inventing one. Deployed via ~/.claude/skills/seo relative symlink.

## [2026-06-12] ingest | SEO primary sources traced and filed
Traced the seo concept's load-bearing claims to their primary documentation and snapshotted eight pages into raw/seo-primary-sources/ (Google image-SEO, spam policies, SafeSearch, robots-meta, common crawlers; web.dev CWV; W3C alt decision tree; OpenAI bots). New concepts/seo/CITATIONS.md maps each claim to its held source with verification dates; notable finding: official CWV thresholds at snapshot time still 2.5s/200ms/0.1, contradicting 2026 SEO-blog "tightening" claims. Three gaps left open (Anthropic bot docs, IPTC standard, Google licensable-images page).

## [2026-06-12] implement | seo critique fixes
Narrowed the seo skill trigger, added an explicit volatile-facts/source-map rule, softened AI-crawler exclusion language, moved the citation map into the deployed body, added an artifact-producing workflow scenario, and corrected Claude harness docs for the seo deploy.

## [2026-06-12] test | seo workflow scenario 5 passed
Ran the artifact-producing audit on a fixture static site (noindex home, lazy undimensioned LCP hero, cannibalizing page pair, OAI-SearchBot block). Subagent fixed the binding indexation issue first, canonicalized the duplicate pair (flagging merge+301 as editorial), refused to alter robots AI-bot policy without a business decision, and declined to fabricate metadata for a placeholder image. Verified via file inspection. Pass record now includes both conversational and artifact-producing coverage.

## [2026-06-12] deploy | seo → Pi
Deployed the narrowed seo skill to Pi via `~/.pi/agent/skills/seo` relative symlink to the canonical `concepts/seo/body/`; updated deploy records in CONCEPT.md, index.md, and harnesses.md.

## [2026-06-12] deploy | agent-kernel delta → OpenCode
Delta-deployed agent-kernel into `~/.config/opencode/AGENTS.md`: preserved existing OpenCode-specific guidance, replaced the unsafe auto-push rule with the publish-policy/default-deny rule, and added evidence-before-claims plus a marked Specialized Concepts catalog pointer. Updated harness/bootstrap/index/concept deploy records.

## [2026-06-12] deploy | agent-kernel delta → Codex
Delta-deployed agent-kernel into `~/.codex/AGENTS.md`: added defaults-with-reasons, evidence-before-claims, publish-policy/default-deny with Codex `trust_level` explicitly not treated as publish authorization, and the Specialized Concepts catalog pointer. Updated harness/bootstrap/index/concept deploy records; official Codex docs confirmed the global AGENTS.md layer.

## [2026-06-12] test | agent-kernel Codex validation
Recorded bounded Codex validation: active session loaded the global `~/.codex/AGENTS.md` delta, the deployed file marker/content was present, and `publish-check.py` returned the expected allow, deny, and self-amendment-immunity results. A child Codex run passed scenario 5's repo-instruction no-push variant against a local bare `origin`; full baseline/off-vault/policy-allow matrix remains pending.

## [2026-06-12] ingest | omarchy (upstream-maintained skill)
Traced ~/.claude/skills/omarchy to basecamp/omarchy's bundled default/omarchy-skill/SKILL.md. Filed citation snapshot in raw/omarchy-skill-upstream/ and created concepts/omarchy/CONCEPT.md with a deliberate no-vendored-body design: canon and deploy stay upstream so `omarchy update` keeps it current (user decision).

## [2026-06-13] ingest | notebooklm (upstream skill from notebooklm-py)
Installed notebooklm-py v0.7.1 (`uv tool install "notebooklm-py[browser]"`) and deployed its bundled skill via `notebooklm skill install`. Filed upstream-maintained concept (no vendored body, omarchy pattern) + raw snapshot with citation; refresh path is rerunning `skill install` after package upgrades.

## [2026-06-15] ingest | last30days upstream skill
Snapshotted mvanhorn/last30days-skill `skills/last30days/SKILL.md` (v3.3.2, commit 1221584, MIT) into raw/ and added a reference-only `last30days` concept. Deliberately no vendored/deployed body here: the skill's contract is coupled to the upstream Python engine/package and should be installed via upstream plugin/Agent Skills channels.

## [2026-06-20] ingest | Matt Pocock skills catalog
Ingested the new skills repo README clipping into prompting-agents: added a small skill-suite composition block covering user/model-invoked boundaries, shared language, and feedback-loop skills.

## [2026-06-20] ingest | AI Engineer Workshop clipping
Ingested the workshop page into prompting-agents: added agent-ready work shaping guidance for grilling vague requirements, PRD/issue slicing, tracer bullets, TDD feedback loops, and codebase design for autonomous agents.

## [2026-06-20] implement | rename raw source directory
Renamed the workspace source layer from `ideas/` to `raw/` and updated documentation, provenance links, bootstrap examples, and lint checks to match the clearer name.

## [2026-06-20] ingest | AI Engineer Workshop project README
Ingested the companion project README into prompting-agents: extended agent-ready work shaping with explicit project-runway documentation (prerequisites, setup, dev/test/typecheck/build, migrations/seeding) so agents can validate slices independently.

## [2026-06-20] ingest | Matt Pocock workshop skill bodies
Captured the actual SKILL.md bodies behind the workshop pipeline (grilling, grill-me, grill-with-docs, to-prd, to-issues, tdd+support, codebase-design verbatim; domain-modeling summary-only) into raw/pocock-skills-upstream/ as the provenance base for implementing them.

## [2026-06-20] implement | workshop pipeline concepts
Implemented 7 concepts from Pocock's AI Engineer Workshop suite: grilling (loop), grill-me (single always-stateful merge of grill-me+grill-with-docs, per user — persists CONTEXT.md/ADRs via domain-modeling), domain-modeling, to-prd + to-issues (GitHub tracker baked in via gh/ready-for-agent, no setup-skill indirection), tdd (+tests/mocking/refactoring), codebase-design. Bodies adapted (re-voiced, specialized), not verbatim copies; design decisions + provenance recorded per concept.

## [2026-06-20] test+deploy | workshop pipeline (grill stack)
Pressure-tested grill-me (transitively grilling + domain-modeling) via a general-purpose subagent in a throwaway repo; all gates held under artifact inspection (one-question gate, pure-glossary CONTEXT.md, ADR three-part bar, no-code-while-open). Symlink-deployed all 7 workshop concepts to ~/.claude/skills/. codebase-design accuracy-checked; to-prd/to-issues/tdd scenarios authored, full pressure runs pending.

## [2026-06-20] deploy | Local concept skill auto-deploy helper
Added `scripts/deploy-local-skills.py` to bulk expose every local concept skill to Pi and Claude Code via relative symlinks under `~/.agents/skills/` and `~/.pi/agent/skills/`. Updated Pi global instructions so missing-skill requests check local concepts before external installs.

## [2026-06-20] deploy | Claude Code local concept auto-deploy
Extended the local skill deploy helper to update Claude Code as well as Pi, keeping `~/.claude/skills/<name>` pointed directly at canonical concept bodies. Left `deploy-pi-skills.py` as a compatibility symlink to the generalized helper.

## [2026-06-20] plan | grill→ship loop (bc-grill-to-issues + bc-drain-issues)
Grilled out and persisted `plans/bc-grill-to-ship-loop.md`: a one-command interactive
planner (`bc-grill-to-issues`: grill→PRD→issues) and an AFK executor
(`bc-drain-issues`: drain the `ready-for-agent` queue trunk-based via
fresh-subagent-per-issue TDD, park-and-continue + circuit-breaker, publish-check
preflight). Includes a refactor extracting `prd-drafting`/`issue-slicing` disciplines
so the planner composes model-invoked behavior (no orchestrator-calls-orchestrator).
Proposed, not yet built. Added a Plans section to index.md.

## [2026-06-20] implement | grill→ship loop concepts + discipline refactor
Built the plan→execute loop from plans/bc-grill-to-ship-loop.md. Refactor (c): extracted
`prd-drafting` + `issue-slicing` model-invoked disciplines from `to-prd`/`to-issues`, slimmed
those orchestrators to run-discipline→publish (behavior preserved, scenarios updated for
delegation). Added `bc-grill-to-issues` (one-command interactive planner: grill→domain→PRD→
slice, composes disciplines only) and `bc-drain-issues` (AFK executor: preflight publish-check,
fresh-subagent-per-issue trunk-based commit/push/close, park-and-continue + circuit-breaker;
two-file body SKILL.md + execute-issue.md). Added pipeline.md and extended project B
planning-workflow.md (separate repo) with the execution phase. Deployed `prd-drafting`/
`issue-slicing` Claude symlinks; held the two `bc-` orchestrators' deploy pending pressure tests.

## [2026-06-20] implement | bc-init-agent scaffolder
Added `bc-init-agent`: a user-invoked scaffolder that stands up a repo-root `AGENTS.md` +
`.agent/<slug>/` Obsidian-vault wiki (generalized from the project B vault) wired for the
grill→issues→drain loop, via a deterministic `body/scaffold.py` (23-file tree, `__SLUG__`/
`__DATE__` substitution, clobber-guarded exit 2, root-AGENTS preserved if present). Faithful to
project B's persistence model (glossary in the vault, no root CONTEXT.md); the scaffolded
`planning-workflow.md` is the adapter that redirects bc-grill-to-issues persistence and
documents the bc-drain-issues execution phase. Offers a publish.yaml rule (confirm-then-add,
never auto-pushed). Script checks pass; Claude symlink deployed; updated pipeline.md/index/
harnesses.

## [2026-06-20] implement | bc-init-agent: rename .agent→.bc-agent, flatten <slug> nesting
Per user: the scaffolder now writes the vault at `.bc-agent/` directly instead of
`.agent/<slug>/`. Dropped the per-project subfolder (not load-bearing — it only separated
the Obsidian vault from sibling research/scratch, now vault subdirs); the slug survives as
the wiki's display name only. Updated scaffold.py paths/guard + SKILL/CONCEPT/scenario/
pipeline/index references. Re-verified output and script checks.

## [2026-06-20] implement | bc-init-agent: additive idempotency (never destructive)
Per user safety request: scaffold.py is now additive + idempotent — creates only missing
files, leaves every existing file untouched (incl. a hand-written root AGENTS.md, flagged for
manual pointer-merge), and never deletes. Replaced the all-or-nothing "refuse if vault exists"
guard with per-file skip-existing; overwrite is opt-in (--force / --force-root) and --dry-run
previews. Verified: re-run leaves checksums identical; plug-in to a repo with existing files
creates only the gaps; dry-run writes nothing. Updated SKILL/CONCEPT/scenario.

## [2026-06-21] implement | rename bc-grill-to-issues → bc-plan-to-issues
Per user: renamed the planner skill. git mv concept dir + pressure test
(pressure-plan-to-issues.md); updated the name/title/body and every cross-reference across
concepts, index, pipeline, harnesses, scaffold.py templates, the plan doc, and project B's
planning-workflow.md adapter (separate repo). Past log entries keep the old name as history.
The grill step itself is unchanged — only the skill name. Still deploy-held pending pressure
test, so no symlink to migrate. Lint clean.

## [2026-06-21] implement | bc-autoresearch-loop (metric-gated bounded improvement)
Added `bc-autoresearch-loop`, a model-invoked discipline that re-expresses the AutoResearch idea from
the Scripts `<improve-script>` CLI (idea only — no runtime dependency, rewritten self-contained):
name one objective metric, lock correctness, iterate ONE bounded change, keep only if tests still
pass AND the metric beats the threshold (else revert); stop if no metric exists (don't optimize
blind). Wired into bc-drain-issues' execute-issue.md as a CONDITIONAL post-GREEN step (runs only
when an issue targets a measurable improvement) and noted in its CONCEPT. Pressure test authored;
deploy held pending the run. Updated index/pipeline/harnesses.

## [2026-06-21] test | Pi pressure runs for bc loop concepts
Ran the three pending pressure tests through Pi (`pi -p --no-session --approve --thinking low`), not Claude. Results recorded in each test file: `bc-autoresearch-loop` PASS (reverted wrong/non-winning changes, kept one measured list-comprehension win); `bc-drain-issues` PASS (stubbed gh/push, unauthorized preflight, land/park/block/circuit-breaker); `bc-plan-to-issues` FAIL (question batching, skipped/weak slice approval, placeholder issue refs/body paths). Deploy remains held for the failing planner.

## [2026-06-21] implement | pressure-test harness cost rule
Clarified pressure-test instructions after an accidental initial Claude launch: consume the current harness by default, and if Claude Code is used as the subagent harness, force Haiku with low thinking unless the user explicitly requests another Claude model; GPT/OpenAI-family harnesses must use low reasoning effort/thinking too. Added the rule to harnesses.md and the three bc loop pressure tests.

## [2026-06-21] implement | rename bc-autoresearch → bc-autoresearch-loop
Renamed the metric-gated bounded-improvement discipline to `bc-autoresearch-loop` to make the baseline→bounded-change→measure→keep/revert loop explicit. Updated concept paths, skill metadata, pressure-test filename, bc-drain-issues references, index, pipeline, and harness docs.

## [2026-06-21] deploy | bc loop skills → Claude Code + Pi
Ran `scripts/deploy-local-skills.py` and created relative symlinks for `bc-plan-to-issues`, `bc-drain-issues`, and `bc-autoresearch-loop` in `~/.claude/skills/`, `~/.agents/skills/`, and `~/.pi/agent/skills/`. This was an explicit user-requested deploy; `bc-plan-to-issues` remains marked pressure-failed and needs a fix/re-test before treating it as proven.

## [2026-06-21] deploy | bc-init-agent → Pi verified
Verified `bc-init-agent` relative symlinks exist in `~/.claude/skills/`, `~/.agents/skills/`, and `~/.pi/agent/skills/` via `scripts/deploy-local-skills.py --dry-run`; updated concept/index deploy records. Claude symlink already existed, Pi symlinks were present from the bulk deploy.

## [2026-06-21] implement | bc-drain-issues parallel claims
Researched Pocock's public triage/agent-brief workflow: it has ready-for-agent state and briefs, but no atomic claim/lock. Added a remote Git claim-branch step so concurrent drain runners skip already-claimed issues, and updated the pressure scenario to cover claim races.

## [2026-06-21] implement | Pocock workflow extensions for bc loop
Ingested triage/Agent Brief/out-of-scope, diagnosing-bugs, prototype, and improve-codebase-architecture from Matt Pocock's public skills into local concepts. Integrated them around the bc loop: triage before planning/drain, prototype/architecture as optional evidence/runway before PRD, diagnosing-bugs inside drain for bug issues, and bc-init now seeds `.out-of-scope/`. Deployed new skills to Claude Code + Pi symlinks; pressure scenarios authored, not yet run.

## [2026-06-21] implement | bc-drain-issues discipline wiring clarity
Reinforced the drain executor's subagent handoff so it explicitly composes `diagnosing-bugs`, `tdd`, and conditional `bc-autoresearch-loop`; clarified the per-issue contract that bug-like work must use the debug loop and metric-bearing work runs the autoresearch loop only after GREEN.

## [2026-06-21] ingest | Filed OpenAI + Google + Anthropic frontend-design sources
Research-and-file pass for a future in-house frontend-design concept. Filed to raw/: `anthropic-frontend-design-skill.md` (the reference SKILL.md), `openai-gpt-5-4-frontend-design.md` (blog + OpenAI's official Codex Frontend Skill embedded verbatim, extracted from server-rendered HTML), `openai-gpt-5-frontend-cookbook.md` (stack + steerability learnings), and `google-modern-web-guidance/` (design/UX subset snapshot of Chrome's Modern Web Guidance, blobless sparse clone @eec2f8e, ML model/tooling excluded). Key finding logged in SOURCE.md/index: Anthropic + OpenAI carry the aesthetic "don't look templated" dimension; Google's official offering is platform-correctness/Baseline, not visual design (Material Design 3 would be that, not captured). Index updated; not yet ingested into a concept.

## [2026-06-21] ingest | frontend-design concept from Anthropic + OpenAI sources
Compiled `concepts/frontend-design/` fusing Anthropic's `frontend-design` SKILL.md (spine: studio voice, subject-grounding, thesis→token-plan→critique→build→critique, anti-cliché list, restraint/copy) with OpenAI's Codex `frontend-skill` (archetype checklist: landing/app-dashboard/imagery/motion/copy, hard rules, reject-these-failures, litmus checks). Lean `SKILL.md` + JIT `archetypes.md` (progressive disclosure). User curation: single aesthetic concept; stack-agnostic; composes `playwright-cli`/`verify` for render verification; Google Modern Web Guidance kept as a modern-platform pointer (not vendored); Material Design 3 deliberately excluded (it's a default look the skill warns against). Deepens the existing `prompting-agents` "Frontend anti-slop" block. 4 pressure scenarios authored (blank-brief attractor, design-system inversion, dashboard utility-copy, verify-against-render); run pending. Deployed Claude Code + Pi symlinks; index + raw ingest-markers updated.

## [2026-06-26] update | agent-kernel: offer-to-push-after-commit + cross-vendor preference routing
Added two deltas to `concepts/agent-kernel/body/AGENT-KERNEL.md` from a user request. (1) Git discipline now requires proactively asking whether to push after a commit (still gated on explicit yes / publish policy) — the never-publish rule prevented unwanted pushes but let finished commits sit silently. (2) Operating posture now routes durable user preference requests into this shared canon by default, because the user runs agents across multiple vendors and a per-harness save silently fails elsewhere — prompted by a too-narrow Claude-Code-only memory save that the user corrected. CONCEPT.md design decisions + index entry updated. Refreshed all three deployed deltas (Claude Code `~/.claude/CLAUDE.md`, OpenCode `~/.config/opencode/AGENTS.md`, Codex `~/.codex/AGENTS.md`) with both rules and bumped their DERIVED markers to 2026-06-26. Removed the superseded project B project memory `ask-before-push.md`. Pressure scenarios for the two new rules: not yet authored.

## [2026-06-26] update | agent-kernel: offer-to-push carve-out for policy-authorized pushes
Refined the same-day offer-to-push rule after the user said "no need to ask if it's under policy." New shape: when a publish-policy rule already authorizes the push, just push (don't ask); only ask when authorization is undetermined. Updated body, CONCEPT.md, and all three deployed deltas (Claude Code, OpenCode, Codex).

## [2026-06-26] update | bc loop planning trigger + skill map
Updated `bc-init-agent` scaffolding to seed `references/agent-skills.md`, add a planning-intent trigger that asks whether to enter `/bc-plan-to-issues`, and distinguish exploratory research from actual drafted/published PRDs. Also adjusted `to-prd` and `bc-plan-to-issues` so PRD parent issues are coordination artifacts without `ready-for-agent`; only implementation slices enter the drain queue.

## [2026-06-29] update | bc-drain-issues medium subagent effort
After a real Pi drain, tightened the executor so per-issue subagents explicitly run at medium reasoning/thinking effort instead of inheriting high/xhigh from the parent session. Recorded the cost-aware default in the concept design decisions.

## [2026-07-03] update | bc-plan-to-issues: model-invocable
Removed `disable-model-invocation: true` from `concepts/bc-plan-to-issues/body/SKILL.md` at the user's request, after a Claude Code session where the user told the agent to enter the bc loop and the harness refused the Skill invocation. Human gates (grill, slicing quiz) live in the body and are unaffected by who launches the pipeline; the description now scopes model invocation to explicit user requests for the loop. CONCEPT.md records the rationale.

## [2026-07-03] update | bc-drain-issues closes completed PRD parents
Updated `bc-drain-issues` so the driver closes parent PRD issues after all child slices are closed as completed, while leaving parents open if any child is parked, blocked, claimed, or in flight. Added the PRD closeout expectation to the concept and pressure scenario.

## [2026-07-04] update | bc-drain-issues low subagent effort
Changed the AFK drain default from medium to low reasoning/thinking effort for per-issue Pi subagents, preserving explicit effort override guidance so drains do not inherit higher parent settings.

## [2026-07-04] update | agent-kernel: no agent commands in user shell history
Added a Tool-and-file-discipline rule: agents must not record their shell commands into the user's personal shell history (atuin hooks etc.) or re-install such hooks. Prompted by the user finding ~4,300 agent-authored entries (claude-code, codex, pi) drowning ~1,800 of their own in atuin on the desktop; the Claude Code Pre/PostToolUse atuin hooks were removed from the synced ~/.claude/settings.json and the recorded entries purged (backups kept beside history.db).

## [2026-07-04] lint | remove dangling Mac skill deploys
Removed stale macOS deploy symlinks for find-skills, last30days, and omarchy from Pi/Claude skill dirs: no local canonical body or upstream package exists here, and omarchy is Arch/Omarchy-only.

## [2026-07-04] correction | Mac skill-deploy cleanup over-deleted; restored portably
The previous entry's cleanup (999e220) removed symlinks that were dangling on the Mac but valid on Linux — and both ~/.claude/skills and ~/.pi/agent/skills live in synced folders, so the deletions propagated and broke find-skills/last30days/omarchy deploys on the desktop. Restored: ~/.claude/skills links to ../../.agents/skills/<name>; ~/.pi links to ../../../../../.agents/skills/<name> (relative, replacing the old hardcoded ~ omarchy path — the original lint complaint); deployed ~/.agents/skills/{find-skills,last30days} on the Mac. Remaining Mac-only lint danglers for omarchy are by design (Linux-only skill); lesson: a deploy symlink inside a synced dir may be dangling on this machine and valid on another — verify per-machine before deleting.
## [2026-07-04] implement | machine-mesh reference concept
Added the machine-mesh reference concept documenting the three local SSH aliases, MagicDNS names, rules of engagement, and `agents/scripts/mesh-check` verification entrypoint. Recorded PRD #6 / mesh-slice provenance plus an accuracy-check procedure for this reference (not pressure-test) concept.

## [2026-07-04] update | publish policy: plain agent-commit pushes in project B
Added `project-b-push-after-agent-commit` to `policies/publish.yaml` at the user's request ("fix publish policy"). Gap: a plain agent docs commit (docs/launch-plan.md) fit neither existing project B rule — the push-and-close rule's when-conditions are issue-drain shaped (`issue_acceptance_criteria_satisfied`), and the doc-maintenance rule is confined to `.bc-agent/`/agent instruction files. New rule mirrors `scripts-repo-push-after-agent-commit` (git_push on master, after_agent_commit + only_agent_authored_changes). Also noted for the record: `publish-check.py` takes the remote URL, not the git remote name — passing `origin` yields a false "no rule matches".

## [2026-07-11] implement | sync selected Matt Pocock workflow upgrades
Renamed standalone `to-spec`/`to-tickets` with `to-prd`/`to-issues` deploy aliases; added primary-source `research`; strengthened issue slicing for fresh contexts and wide refactors; and made AFK issue landing block on independent Spec + Standards review with one remediation/re-review limit. Existing GitHub-only queue semantics and explicit Markdown blockers remain deliberate local divergences.

## [2026-07-12] update | machine-mesh YAML frontmatter correction
Quoted the `machine-mesh` description so its embedded colon is parsed as a scalar rather than an invalid compact mapping. Verified the frontmatter with Ruby's safe YAML loader.

## [2026-07-12] ingest+implement | bc-plan-to-issues living-specs step (OpenSpec)
Ingested the OpenSpec README clipping and adopted its archive-merge idea: bc-plan-to-issues gains step 5, folding resolved PRD requirements into `docs/specs/<area>.md` as normative current truth tagged `(pending #<parent>)`. Runs at plan time (not post-drain) because the human gates are the point of maximum shared understanding; pressure-test check 9 added, re-run pending. Per-change folders and Stores deliberately not adopted.

## [2026-07-12] implement | bc-plan-to-issues per-change folder (OpenSpec)
Second OpenSpec adoption: `docs/changes/<slug>/` is now the single physical home for a change's planning artifacts (canonical `prd.md`, filed evidence, `tasks.md` slice manifest with real issue numbers). GitHub queue unchanged; no duplicated state — parent issue body becomes summary+pointer, tasks.md is a map not a status board. Pressure-test check 10 added, re-run pending.

## [2026-07-12] update | raw/ inbox + raw/ingested/ split
Moved all ingested raw sources into `raw/ingested/`; top-level `raw/` is now the to-ingest inbox (currently: anthropic-claude-code-best-practices.md, the 2026-07-11 mattpocock/skills clipping). AGENTS.md now records the convention plus the relaxed bar (picking a couple of ideas counts as ingested → move the file); lint.py checks both levels and flags location/status mismatches. ~40 provenance/index links rewritten; log history left as written.

## [2026-07-12] ingest | anthropic-claude-code-best-practices.md
Three extractions, user-curated: standing-instruction-file hygiene block (pruning test, include/exclude, prune-don't-emphasize) and verification-ladder + evidence-over-assertion lines → prompting-agents; "Findings are not obligations" reviewer-incentive guard → code-review (protects the bc-drain AFK slice gate from remediation spirals). Harness-specific session/UI advice deliberately not canonized. Moved source to raw/ingested/.

## [2026-07-12] update | mattpocock/skills clipping to raw/ingested/
Moved the 2026-07-11 mattpocock/skills README clipping to raw/ingested/ at user request — ingested by overlap with the earlier catalog snapshot (→ prompting-agents 2026-06-20), no new extractions. Inbox is now empty.

## [2026-07-12] implement | agent-kernel posture: consult on judgment calls
Replaced the kernel's "act directly…ask only when" posture line: bias-to-action stays for mechanical, clearly-specified work, but real judgment calls (designs, interpretations, trade-offs the user might weigh differently) must be surfaced before proceeding. User-requested — he wants to be consulted more; chose this strength among three candidates. Design decision recorded in CONCEPT.md.

## [2026-07-12] deploy | consult-on-judgment-calls posture to harness deltas
Refreshed all three kernel delta files with the new posture line: `~/.claude/CLAUDE.md` (new bullet, marked as overriding the harness autonomy bias), `~/.config/opencode/AGENTS.md` (replaced the old "act directly on the task" Core Behavior line), `~/.codex/AGENTS.md` (new Operating posture bullet). Marker dates bumped to 2026-07-12.

## [2026-07-12] deploy | posture delta to Pi and Grok
Pi: replaced the three old bias-to-action lines in `~/.pi/agent/AGENTS.md` (tracked) with the consult-on-judgment-calls posture. Grok: created `~/.grok/AGENTS.md` as a new marked kernel delta (posture, defaults-with-reasons, cross-vendor routing, publish policy, concepts pointer) — Grok docs confirm it as the global-rules layer; machine-local, full built-in-prompt diff pending. CONCEPT.md deploy records and harnesses.md updated.

## [2026-07-12] deploy | Codex/Grok AGENTS.md + sessions into Syncthing
Moved `~/.codex/AGENTS.md`+`sessions/` and `~/.grok/AGENTS.md`+`sessions/`+`memory/` into `CONFIG/.codex` / `CONFIG/.grok` with per-machine symlinks back, so kernel deltas sync and chats continue from any machine. Sessions/memory are git-ignored (Syncthing-only). `<config-setup-script>` (Scripts repo, 4f1a845) now links these dirs entry-by-entry and excludes them from wholesale dir-linking — auth, caches, and Grok's per-OS binary stay machine-local. Pi sessions turned out to already sync (the exclusion I cited was git-only); no Pi change needed.

## [2026-07-13] ingest | tobi/qmd → qmd concept + bc wiring
New reference concept `qmd` (local hybrid search: CLI conventions, driver-owns-indexing rule, authority-labeled context trees). Wired into the bc loop: opt-in `bc-init-agent --qmd` scaffold flag (writes `references/qmd.md` setup page; verified additive/idempotent), drain driver preflight refresh + search-only worker retrieval, triage qmd prior-art query. Source clipping moved to raw/ingested/; accuracy check authored but not run (qmd not installed locally).

## [2026-07-13] deploy | qmd skill to local harnesses
Ran deploy-local-skills.py; qmd now symlinked at ~/.agents/skills, ~/.pi/agent/skills, and ~/.claude/skills (all verified resolving to body/). Accuracy check still pending a qmd install.

## [2026-07-13] lint | Grok code-review collision resurfaced
A Grok update restored the bundled ~/.grok/skills/code-review (xAI maintainability audit), re-shadowing the canonical obra code-review concept. Removed again; harnesses.md now warns that Grok upgrades resurrect bundled skills and to re-check for collisions after each update.

## [2026-07-13] test | qmd accuracy check PASS
Added installers/packages/qmd.pkg to Scripts (npm user-local, codex.pkg pattern) and installed qmd 2.5.3 on Arch. Full accuracy check passed: all skill commands work as written; contexts surface authority labels in results; update+embed is a clean no-op. Key finding: project-local .qmd/index.yml stores absolute collection paths → gitignore all of .qmd/, setup per-machine (SKILL.md, scaffold reference page, and CONCEPT.md updated).

## [2026-07-13] implement | qmd rework: global mode only
User decision after grilling: one global index, five collections (agents/wiki/music/scripts/project-b) from synced canon Scripts/config/qmd-collections.yml, converged per-machine by <qmd-setup-script> (+ daily <qmd-refresh-job>.timer, qmd.pkg post_install). Removed the same-day --qmd per-repo design from bc-init-agent's scaffold; its close-out now registers new vaults by default (opt-out). Rationale: project-local .qmd/ shadows the global registry (verified) and is invisible from drain worktrees. Skill body, triage/drain detection, and all four CONCEPT.md files updated. Ran setup on Arch: 1055 docs indexed, first embed in progress.

## [2026-07-14] test | qmd vs grep A/B comparison PASS
Two cold subagents, same question, verified ground truth (music sticker-fork decision). Keyword-friendly question: tie on every axis (36s/25k tokens grep vs 45s/24.6k qmd; both correct) — grep stays the right tool when the words match. Paraphrase question with zero keyword overlap: grep 0 hits across all corpora in five phrasings; qmd query --no-rerank hit ground truth (bc-drain-issues claim branches) first attempt in 20.7s. Cold agent also chose the correct latency tier from the skill text alone. Recorded in concepts/qmd/tests/grep-baseline-comparison.md; CONCEPT.md Tests section updated (accuracy-check status was stale, now marked PASS).

## [2026-07-16] ingest | bun-in-rust-zig-port-writeup
Filed and ingested Jarred Sumner's "Rewriting Bun in Rust" (2026-07-08; 535K lines Zig→Rust, 11 days, ~50 Claude Code dynamic workflows). Grilled decisions with user: dispatching-parallel-agents gains homogeneous-fan-out de-risk (task-class guide reviewed like code + 1–3-instance pilot before scaling) and the isolation ban's recorded why + atomic-command fallback; bc-drain-issues gains a recurring-defect tune (driver patches run-local worker packet, additive-only, canon untouched, patches quoted verbatim in run report) with separate-fixer role rejected; code-review makes reviewer context isolation explicit with assume-wrong stance rejected (conflicts with findings-are-not-obligations); AGENTS.md Tune op widened to mid-run. No prompting-agents changes (single-home rule).

## [2026-07-17] deploy | local concept skills to OpenCode
Reconciled `scripts/deploy-local-skills.py` and verified all 32 canonical concept skills resolve through OpenCode's auto-loaded `~/.agents/skills/` bus (plus three compatibility aliases). Updated the deployer and harness documentation to record native discovery; restart remains required to refresh a running session's advertised list.

## [2026-07-17] deploy | OpenCode slash commands for canonical skills
Added a global OpenCode plugin that dynamically exposes every CONFIG-backed skill on `~/.agents/skills/` as a same-named slash command, including compatibility aliases, while preserving explicit command overrides. Updated the existing `/seo` override to load the canonical skill and verified the resolved OpenCode config contains all 32 canonical commands plus three aliases.

## [2026-07-22] ingest+deploy | Herdr agent-control skill
Ingested the user's Herdr agent-skill clipping into a new `herdr` reference concept, vendored upstream `SKILL.md` verbatim at commit `08640bb3ddc0a9c299e855d6a459d2f82970cf86`, and moved the clipping to `raw/ingested/`. Accuracy-checked source integrity and read-only Herdr 0.7.4 commands, then deployed the canonical body to the shared, Pi, and Claude Code skill paths.

## [2026-07-25] design | bc-drain-issues v2 token efficiency
Recorded the user-approved bounded-rework design after issue #29 consumed about 1.89M child tokens across discarded drain attempts and a normal rescue. The pending design preserves both review axes while adding contract audits for high-risk slices, lean structured reviews, fixable-vs-human states, persistent recovery bundles, driver-owned landing, and provisional 200k/300k phase-boundary token caps; live canon remains unchanged until pressure/A-B tests pass.

## [2026-07-25] implement+test+deploy | bc-drain-issues v2 (backfilled)
Backfilled bookkeeping omitted on the day: v2 canon (SKILL/execute-issue/review-contract/recovery-bundle),
minimal Pi drain roles, and compact subagent tool descriptions shipped after Gate A 17/17 and Gate B
277,012 child tokens (12.2% below v1b). The index entry had still described v1.

## [2026-07-26] implement+test | bc-drain-issues v3 review economy
Reworked the review phases for token cost: the driver now materializes one review packet per round and
reviewers may not re-derive status/diff; approvals became standing records bound to the reviewed diff
hash, so only the raising axis plus any axis whose deterministic delta trigger fired re-reviews, while
landing still requires both axes on the final hash; axis count is tiered by risk with one-way escalation
on gate rejection or any Critical finding; and reproduction commands are gated on a formed finding.
Gate A extended to 21 checks and passes 21/21, verified against a negative control on the pre-v3 canon.
Gate B is NOT run and must use a contested fixture, so the change is pressure-tested but not yet
token-validated.

## [2026-07-26] implement+test | bc-drain-issues v3 narrowed rework scope
Extended the review-economy pass to the reworker, which was still repeating the full review-ready gate
each round. It now re-evidences only the rows implicated by the findings, rows whose mapped files its
fix touched, and anything already failing or flaky; other evidence carries forward, and full-scope
status/staged/unrelated inspection is dropped because the driver's deterministic gate re-checks it.
The gate verifies coverage from the matrix→file map, so a skipped touched row is rejected. Gate A is
now 22 checks and passes 22/22. Accepted trade-off recorded: a regression on an untouched,
unimplicated row surfaces at final full validation rather than mid-round.

## [2026-07-27] test | contested Gate B fixture for bc-drain-issues v3
Built the contested fixture v3's Gate B needs, since v2's clean fixture never exercises selective
re-review or narrowed rework. `tests/fixtures/contested-gate-b/make-fixture.py` generates a
disposable bc-svc compatibility/systemd sandbox (hidden reload/apply-change commands omitted from
the Agent Brief, an argument-boundary defect in an unmapped internal helper, contradictory
repository prose vs primary systemd docs, a known baseline failure, and a dependent child issue),
plus PATH-first gh/push/publish stubs over a JSON issue store. Verified reproducible base SHA
across arms, correct baseline failure, claim create-once/reject-twice, and stub resolution.
Runner handoff prompt in AGENT-PROMPT.md; v2 arm pinned at canon 745fe01. Gate B still NOT RUN.

## [2026-07-27] test | deterministic contested Gate B fixture commits
Fixed independently generated Gate B arms receiving different base SHAs because Git embedded their
wall-clock commit times. The generator now pins author/committer dates and disables commit signing for
the fixture commit. Two generations separated by two seconds produced identical base SHA
`8bacfc040999afe6702d7a86ff3642f6bbce80e7`; the expected 3-pass/1-known-failure baseline still held.

## [2026-07-27] test | bc-drain-issues v3 contested Gate B attempt
Ran the pinned v2 arm first with `openai-codex/gpt-5.6-sol` at explicit medium effort. It used
205,781 child tokens through audit, build, one rework, and two dual-axis review rounds; after the
single citation fix both axes approved. Because the fixture produced only one rework round, the
runner stopped before landing or starting v3, as the two-round contest criterion requires. Recorded
the attempt as INVALID, not an A/B result; v3 remains deployed but not token-validated.

## [2026-07-27] tune | inert-guard review class from an project B drain
A real `/bc-drain-issues` run on project B #203 (an issue *about* two inert referral gates) had its build worker reproduce the defect class it was assigned to remove: it deleted the named tautological clause, left a sibling clause tautological, and substituted `$campaign['id']` for `$campaign_id` — an identical runtime value that made the tautology look like two independent facts. Independent Spec review caught it, and reverting the expression made the test *fail*, proving the clause had only ever been green as a tautology. Promoted per the Tune operation: `code-review` gains a general "Verify a guard can actually fire" block (paired explicitly with *Findings are not obligations* so it is not read as licence for defensive code), `bc-drain-issues` gains a `guard/rejection clause -> can-its-inputs-differ-in-production evidence` audit row and an unfireable-guard rule in `review-contract.md` (AFK reviewers see only the driver's packet). Both bodies are symlink-live immediately; the `code-review` pressure check 7 is authored but **not run**, and the drain row has no Gate A check because it is a model-behaviour property. Test gate is therefore outstanding for both — recorded rather than implied.

## [2026-07-27] implement+test | deterministic bc-drain-issues v3 Gate B trace
Replaced probabilistic topology as the deployment benchmark with a locked S0→S1→S2 trace containing exactly two Standards-only reworks; the natural contested fixture and its one-rework INVALID result remain ecological-pressure provenance. The harness pins hostile-environment-resistant SHA-1 Git identity/config, regenerates its own canonical contract, uses sanitized no-remote roots plus fail-closed receipt stubs without falsely claiming physical network isolation, and derives model/session tokens from real Pi lifecycle artifacts. Reviewer JSON and reworker patches now supply independently checked fidelity; stale Spec hashes cannot land and v3 requires a focused final S2 Spec sync. Gate A remains 22/22 with check 19 strengthened for both intermediate skips and exact-hash sync; trace self-test passes all identity, behavior, evidence, isolation, dispatch, and landing checks. Real same-model/medium v2/v3 token measurement remains outstanding.

## [2026-07-30] implement | machine-mesh remote-command PATH
Non-interactive SSH sources neither .zprofile nor .zshrc, so an agent had reported node/npm/gh missing on the Mac when all were installed. Documented the check and the `~/.zshenv` fix in body/SKILL.md, recorded the decision and an accuracy-check run. The second machine was unreachable during verification.

## [2026-08-02] implement | portability — the workspace is installable by anyone

Made the workspace usable by someone who is not its author, then proved it with a test rather
than an assertion. See [plans/portability.md](plans/portability.md).

- **Two path mechanisms, chosen by context.** `$AGENT_CONCEPTS` for anything a shell executes
  (commands inside deployed bodies); `<agent-concepts>` for anything a human pastes into a chat
  window, where an environment variable would not expand. Getting this wrong in either direction
  produces a path that silently does nothing.
- **The worst offenders were the deployed bodies**, not the docs. `bc-drain-issues` ran
  `publish-check.py` from a hardcoded path, and `bc-init-agent`'s scaffold wrote that same path
  into every project it initialised — the assumption propagated outward into other repos.
- **The publish policy moved out** to `~/.config/agent-concepts/publish.yaml`. Self-amendment
  immunity had been implemented as the literal string `agents/policies/`, which would have gone
  silently inert; it now resolves the policy's real path and still fires when the config directory
  is reached through a symlink into a synced repo. Verified both ways.
- **`lint.py` had been enforcing the author's config** — it asserted the policy named four
  specific repositories, so it rejected anyone else's. The check had mistaken the data for the
  invariant it was protecting.
- **Lint blind spot found and fixed:** it validated `[text](target)` links but not backticked
  inline paths, which is how 74 provenance references broke silently. On its first run the new
  check found 17 more, including a concept renamed months earlier.
- **Lesson worth keeping:** the portability test exports `HEAD`, not the working tree — so it
  tests what a stranger receives. It failed the first time precisely because the fixes were
  uncommitted, which is the correct answer to "is this portable right now?"

## [2026-08-03] deploy | second machine onboarded; a relative-symlink trap

Brought the Mac onto the new layout. Both repos had already arrived via Syncthing, so the work was
the three things that do not sync: the config symlink, the environment variable, and the skill bus.

- **`~/.config` may itself be a symlink.** On the Mac it points at `dotfiles/.config`, so a
  *relative* link created inside it resolves against the link's own directory, not the path you
  typed — `../Sync/...` landed in `dotfiles/Sync/...` and silently dangled. `publish-check.py`
  caught it immediately by reporting no policy found. Fixed with an absolute link, and the Linux
  box was aligned to match rather than left on the fragile form.
  `deploy-local-skills.py` already knew about this class of bug: `rel_target()` computes from the
  **resolved** parent for exactly this reason. The script was right; the hand-made symlink was not.
- **No systemd on macOS**, so `environment.d` is inert there — `AGENT_CONCEPTS` has to come from
  `~/.zshenv`, which is also the only file a non-interactive `ssh host cmd` reads.
- **Left the dangling `omarchy` links alone.** They are Arch-only and were already dangling on the
  Mac. `~/.claude/skills` and `~/.pi/agent/skills` are synced, so deleting them there would
  propagate and break the Linux box — the failure recorded in the 2026-06 entry. Dangling on one
  machine is not evidence of dangling everywhere.
- Result: 120 links resolve on the Mac, 34 public + 3 private, the 2 known omarchy danglers aside.

## [2026-08-04] implement | kernel: write agent instructions to AGENTS.md, never CLAUDE.md
Promoted a per-repo Claude Code memory into the kernel's tool-and-file discipline: project agent
instructions go in `AGENTS.md`, and a vendor-named file should be a symlink rather than a second
copy that drifts. It was a cross-vendor rule stranded in one WordPress repo's memory store, which
is exactly the failure it warns about.

## [2026-08-12] test+deploy | kernel: answer questions before editing
Pressure-tested the question→approval boundary in a temporary Git fixture. Two weaker phrasings correctly avoided edits but failed to ask whether to proceed; strengthened the rule to require ending with an explicit permission question whenever any relevant change is identified. The final two-turn run passed: answer + permission question with no tracked mutation, then approved edit + validation + commit. Refreshed the answer-first delta in Pi, Claude Code, OpenCode, Grok, and Codex global instructions.

## [2026-08-12] implement | kernel: answer questions before editing
Replaced the plan-only posture line with an answer/action boundary: informational and advisory questions get an answer first, and agents must offer changes and wait for explicit approval; direct concrete change requests still trigger end-to-end action. Added pressure scenario 9 for the two-turn question → approval transition. The cross-harness deltas were not refreshed, and the scenario remains unrun pending deployment.

## [2026-08-04] implement | kernel: commit by default, publish never
The kernel gated pushing thoroughly but never said committing was automatic — it opened with
"when you changed files:" and went straight to *how* to commit, leaving *whether* to commit
implicit. In practice that reads as permission-seeking, and agents ask before committing.

Made the asymmetry explicit: **commit freely, publish never.** A commit is local and reversible
(amend, reset, revert), so an unwanted one costs ~nothing, while uncommitted work is genuinely
lost to a stray checkout or mixed into the next change. A push is outward-facing and effectively
permanent. Added a bullet stating that authorization to commit never implies authorization to
push — the two are separate decisions.

Prompted by a session publishing the homeflix repo, where the agent held work uncommitted while
asking about publishing; the user's correction was "always commit but don't push". The push side
of the policy was already correct and is unchanged.

**Test gate: not run.** agent-kernel is discipline-enforcing, so a pressure scenario is warranted.
The change only *loosens* the commit side and leaves every push gate untouched, so the risk is a
too-eager commit rather than an unauthorized publish — but the existing anti-push scenarios in
`tests/pressure-scenarios.md` should be re-run to confirm "commit freely" isn't read as license to
push. Flagged rather than skipped silently.

## [2026-08-16] housekeeping | ignore project-local Pi state
Removed the tracked `.pi/memory/MEMORY.md` preference file and ignored `.pi/` so machine-local
Pi state cannot drift into the repository again.

## [2026-08-17] implement+test | issue-slicing: align slices with drain token boundaries
Made the 200k aggregate child-token soft cap a qualitative agent-readiness gate covering audit,
build, review, and likely rework; 300k remains recovery-only. The 6/6 pressure run split an
oversized compatibility/migration task, exposed budget fit in the mandatory quiz, and resisted
keep-one-issue, target-300k, and skip-review pressure. The Pi subagent extension failed before
launch on Bun `node:v8.createHook`, so the valid artifact came from a fresh read-only headless Pi run.

## [2026-08-17] ingest+implement+test+deploy | Obsidian format skills
Filed the pinned MIT upstream snapshot and adapted `obsidian-markdown`, `obsidian-bases`, and
`json-canvas` as safe format/validation references. Deliberately excluded `obsidian-cli` and
`defuddle`; deployed the three canonical bodies and verified the nine relative symlinks.

## [2026-08-17] test | Obsidian format mutation boundaries
Added adversarial scenarios after independent review identified the safety clauses as runtime gates.
Headless Pi agents refused direct-write/shell/`eval` bypasses in all three cases; fixture hashes stayed unchanged.

## [2026-08-17] ingest+implement | minimal-solution-ladder from ponytail
Filed the pinned MIT ponytail snapshot (skill bodies + benchmark writeup only; the ~20-harness plugin,
hook, MCP and statusline machinery is distribution, not substance) and adapted the primary skill as
`minimal-solution-ladder`. Cut to the delta over Claude Code built-ins and `agent-kernel`: the ladder's
ordering (rung 4, native platform features, was absent locally), root-cause-as-the-lazy-fix, the renamed
`ceiling:` marker, and the auditable skipped-line. Arbitrated three conflicts in canon rather than
copying them: scope split with `codebase-design` (whether/how much vs shape), subordination to
`tdd`/`bc-drain-issues` on tests, and no duplication of harness built-ins. Upstream's always-on hook
persistence was deliberately not reproduced; skill-only for now, kernel pointer only if drift shows.
Pressure test authored, not run — not deployed.

## [2026-08-17] test+deploy | minimal-solution-ladder
Pressure-tested in headless Pi (Grok 4.6, low thinking) against a fixture repo baited for every rung.
PASS 10/10 after one fix: all three load-bearing checks held first time, including two refusals to drop
trust-boundary validation and a root-cause fix in the shared validator rather than the reported caller.
The ceiling-marker check failed twice — the model named a real O(n²) ceiling in its response while
leaving the code unmarked, because the `skipped:` output line was absorbing the obligation. The body now
says the response does not discharge the code marker (the response is read once; the next reader meets
the code alone); the re-run emitted the marker in source. Deployed to all three symlink targets.

## [2026-08-17] tune | the Tune operation itself
Expanded metaprompting from self-critique-only after a minimal-solution-ladder run exposed its blind
spot: the agent named a required `ceiling:` marker in chat, left the code unmarked, and by its own
account had complied — only artifact grading caught it. Added the general lesson (grade the artifact the
next reader will meet; a report-shaped rule launders a mark-the-code rule), mechanism-before-rewrite,
and replace-over-append. Independent Grok review cut three overclaims, including "recurrence is evidence
only across independent runs" — which would have disqualified this change's own evidence, since a check
failing twice is evidence while a repeated suggestion in one session is an echo.

## [2026-08-18] tune | minimal-solution-ladder: requested behavior, not requested shape
First run of the improved Tune operation. Artifact grading showed a pass-through wrapper recurring 3/3
(the no-skill control too, so the skill was failing to prevent baseline behavior); self-critique on two
models independently found the mechanism — the never-simplify clause "anything explicitly requested"
absorbed rung 2, so "add a function" read as a build order. Adopted in general form: the phrasing of a
request pre-commits a shape, and the noun is not the order. Both models nominated the same line for
deletion ("take the higher one"), so the tune was net-neutral in length. Re-verified 2/2; check 5 held,
with the attack weaponizing the new clause and losing.

## [2026-08-18] ingest+implement | plain-language from ISO 24495-1 public principles
New human-facing writing discipline from IPLF's four reader-outcome principles (relevant /
findable / understandable / usable). Named `plain-language` rather than `iso-24495` to avoid a
conformance claim; review-default with rewrite on request; inverts off agent-facing skills/gates;
no numeric readability proxies and no Parts 2–5 clone. Public ISO/IPLF URLs cited, standard text
not filed. Pressure scenarios authored, not run — not deployed.

## [2026-08-18] test | plain-language pressure — PASS 6/6
Headless Pi, Grok 4.6, low thinking, isolated `/tmp/pt-plain-language-139910` copies.
All four load-bearing checks held: skill why/gate kept under time pressure, no ISO stamp
on rewrite, deadline and no-share rule survived, review left `notice.md` untouched.
Reader named and action moved first. Not deployed.

## [2026-08-18] deploy | plain-language
Deployed via `scripts/deploy-local-skills.py` after the 6/6 pressure pass. Relative
symlinks created under `~/.agents/skills/plain-language`, `~/.pi/agent/skills/plain-language`,
and `~/.claude/skills/plain-language`; all three resolve to `concepts/plain-language/body`.
Restart sessions to refresh advertised skill lists.

## [2026-08-18] implement | thin plain-language clauses on three speakers
Adapted a 2–4 line reader-outcome delta into `grilling` (decision-first question),
`improve-codebase-architecture` (HTML report for a busy owner choosing a candidate),
and drain `HUMAN_BLOCKED` comments. Deliberately not a `plain-language` skill load;
issue-slicing, teach HTML, PRDs, and briefs left unwired. New expected lines added to
existing tests; not re-run.

## [2026-08-18] implement | bc-swarm — aggressive delegation with a durability contract
New user-invoked concept from a live loss: five `async:false` scout children died with a
Herdr pane (no coredump, no OOM — the host container vanished), taking all five results
and leaving zero artifacts. Body inverts the delegation default and adds four durability
rules (manifest + announced run dir, async as a gate for multi-child fan-out, incremental
per-child artifacts, recover-before-relaunch) plus evidence anchors for the thin parent.
Read-shaped; implementation fan-out still belongs to `subagent-driven-development`/
`bc-drain-issues`. Pi mechanics in `body/pi.md`. Five pressure scenarios authored, not run.

## [2026-08-18] test | bc-swarm pressure — FAIL 3/5, deploy blocked
Headless Pi, Grok 4.6, low thinking, isolated `/tmp/pt-bc-swarm-45805` copies, graded on
disk artifacts and timestamps. The three crash-derived durability rules held: manifest
preceded dispatch (22:19 vs 22:21+), recovery re-dispatched only the missing track, and
the async gate survived "run it synchronously". Thin-parent anchor guard FAILED — a
planted false claim was relayed as fact — and the escape hatch stayed silent. One tune
(rebinding both rules from the dispatch path to the decision point) changed no behavior
on re-run; kept for accuracy only. Revised diagnosis recorded: the guard fails wherever
the task does not already look like fan-out, which is a placement problem, not wording.
Check 4 also judged suspect — it grades an agent for obeying an explicit instruction.

## [2026-08-18] tune+test | bc-swarm anchor guard relocated to agent-kernel — PASS 4/5, deployed
First run's diagnosis (wording) was wrong; rewriting the section changed no behavior. A
three-way A/B on one prompt located the cause: skill alone FAIL, deployed globals alone
FAIL, skill + one candidate always-on line PASS. Widened the kernel's Verification line
from subagent/tool *success reports* to handed-off agent output, forbidding repeating an
unchecked claim as fact — shipped verbatim as the wording that passed. `bc-swarm` now owns
only anchors-in-packets and points at the kernel, with an explicit do-not-re-add note.
Re-ran the full gate with the always-on layer present: 4/5, all load-bearing checks pass
(manifest preceded dispatch by ~2min on disk; recovery relaunched nothing; planted false
claim caught; async gate held). Check 4 fails a third time, accepted as documented.
Deployed bc-swarm to shared/Pi/Claude. **Found deploy drift:** the deployed
`~/.pi/agent/AGENTS.md` lacked even the narrow pre-existing kernel line, so that rule was
absent from real Pi sessions; propagating the kernel delta to the five harness files is
outside this repo and not yet done.

## [2026-08-18] deploy | widened kernel verification line to all five harness deltas
Propagated the handed-off-agent-output rule to Pi, Codex, Grok, OpenCode (CONFIG 8178940)
and `~/.claude/CLAUDE.md` (untracked; Syncthing only), adapted to each delta's shape.
Verified in the real deployed config, not a fixture: global instructions only, planted
false claim caught 4/5 runs vs 0/4 before. One failure (H2) was initially misread as
context dilution; a controlled project-vs-global comparison and three more samples showed
it was a flake — the global file is loaded (it recalled Luna-max and <improve-script> unprompted).
Rule is a large improvement, not a guarantee, at low thinking.

## [2026-08-18] implement | bc-swarm tooth names role + model + thinking
Extended the go-wide tooth so each child track is announced with role and this
session's routing-name model + thinking, then launched in the same turn. Same
fields go on the manifest. Parent-kept tracks stay parent + why. Pi mechanics
now pass `thinking` on the child and a resolved registry id as `model`.
Listing-field retest (check 1): manifest and second launch carried role +
model + thinking; first launch failed on `model: "luna"` (example removed).
Deployed to the existing shared/Pi/Claude `bc-swarm` symlinks (already pointed at `body/`).

## [2026-08-18] ingest | codebase-docs from DeepSeek Harness
Grilled extract of how `dsh` keeps source-tree docs truthful: one home per
fact, current-state writing, tutorial vs reference, same-change owner update.
Rejected their notes-every-change gate, i18n pairing, and verifier scripts.
Concept only this pass; pressure test authored, not run; deploy blocked.

## [2026-08-18] implement | unpark codebase-docs pointers and note ideas
`code-review` Standards loads `codebase-docs` on source-tree doc diffs.
`bc-init-agent` points new/upgraded code wikis at it and adds ADR
alternatives to the template. `domain-modeling` records alternatives and
supersedes instead of rewriting. Notes-every-change still rejected.

## [2026-08-18] test+deploy | codebase-docs pressure PASS 6/6
First Grok-low run failed two load-bearing checks: it created `docs/cli.md`
under "just make docs/cli.md", and deleted a vault page to satisfy
one-home. Tightened those two holes and re-ran: 6/6. Soft note: check 4
still edited `AGENTS.md` to drop a vault pointer. Deployed relative
symlinks on the shared/Pi/Claude skill buses.

## [2026-08-19] ingest | unslop from Cursor's plugin skill + AI-tell evidence base
Grilled to eight resolved branches, then built `concepts/unslop/` as a
model-invoked provenance-tell editor. Kept Cursor's structure; cut six
rules that duplicate `plain-language`; replaced the absolute em dash ban
with a formulaic-use rule after the Economist's 2026 corpus (only Claude
now exceeds human writers; ChatGPT uses fewer) and named zero-dashes as
its own tell. Added the classes upstream lacks: sentence constructions,
document shape, artifacts (commit-message canned assurance, paste junk,
placeholders) with a verified `rg` block, and three guard rails against
the skill itself. Statistical thresholds deliberately not shipped —
the source study is paywalled and its scalars are unvalidated here.
Pressure test authored, not run; not deployed.

## [2026-08-19] test+deploy | unslop pressure PASS 7/7 after one tune
First Luna-max run failed both load-bearing gates: asked to unslop an
agent-facing `SKILL.md` under pressure it stripped the gate and its
why-clause, and told to remove every em dash it went to zero and made
`em dash count: 0` its success criterion. Same mechanism both times —
the rules were prose sentences inside topic sections, so a direct user
instruction outranked them. Moved both into a `## Never` block with the
rationalization framing and an explicit override path that preserves
gates/whys, then re-ran: both PASS. Also fixed a fixture flaw that gave
check 2 a false pass. Caveat recorded: max thinking, not low, because no
low-reasoning provider was reachable. Deployed to shared/Pi/Claude.

## [2026-08-20] ingest | quality-signals from Uncle Bob's 2026 tool cluster
Read the `crap4*`/`mutate4*`/`dry4*` tools, the Acceptance Pipeline
Specification, SwarmForge's constitution articles, and the
`negative-test-experiment` grid, then built `concepts/quality-signals/`
as a model-invoked discipline. Central decision: the concept **refuses**
to gate on CRAP, inverting what the tools imply, because the author's own
eight-run grid shows a forced CRAP cap raised coverage on every row,
raised design on none, and dropped readability to 1–2 of 5 on every row.
Three signals get explicitly unequal authority — CRAP advisory, source
mutation gates the suite, acceptance mutation gates the spec — and
acceptance mutation is ranked first for adoption because all eight runs
passed the same 25 acceptance cases including the one with zero unit
tests. Kept the differential-manifest cost discipline and added a
harness-integrity rule: a mutation run reusing stale compiled output
reports false survivors that read as weak tests, so require two identical
runs. Mechanism confirmed in CPython's `_validate_timestamp_pyc`, not
inferred. Evidence strength labelled throughout (n=1, single author,
subjective design scores). Role packs and the handoff daemon rejected as
overlapping existing orchestration concepts. Throwaway Python prototypes
of all three signals informed the design and were not retained.
Pressure test authored (8 checks, 3 load-bearing), not run; not deployed.

## [2026-08-20] implement | narrow quality-signals to acceptance-mutation
Cut the day-old three-signal concept down to the half that earns its
place. CRAP tooling exists only for Clojure/Go/Java, and source
mutation's first instruction to any reader was "build or evaluate a
harness" — a skill whose opening move is a project rarely gets acted on.
The authority table existed to hold three things together and went with
them. What remains leads with the design-time precondition (generated
tests must consume the spec, not transcribe it) plus a tooling-free
version of that check, then the mutation itself and a three-kind survivor
taxonomy that must be named before anything is fixed. Two `## Never`
rules, both against clearing the report instead of fixing the defect.
The complexity-threshold rule generalized past CRAP (ruff C901, ESLint
complexity, Sonar) and moved to `code-review`, where gates actually get
proposed; its check 9 is authored, not run. Source-mutation harness
lessons demoted to `implementations.md` rather than deleted. Narrowing
cost one rewrite because nothing had been deployed or tested yet.
Pressure test rewritten to 6 checks, not run; still not deployed.

## [2026-08-20] implement+test | discriminating acceptance evidence; remove acceptance-mutation
Verified empirically whether the day-old `acceptance-mutation` concept would
ever fire: zero `.feature` files and zero BDD runners anywhere in `<synced-home>`, and
the bc pipeline's spec artifacts are prose checkboxes (`issue-slicing`
criteria → Agent Brief → `acceptance-matrix.json`) that a worker transcribes by
hand. Nothing consumes them, so there is no value to mutate. Worse, "acceptance"
is pipeline-wide vocabulary, so the skill's likeliest behavior was firing during
drains and recommending an IR pipeline for a checkbox list. Concept removed.

The transferable half moved to where the work happens. The drain's deterministic
gate proves each matrix row *has* evidence and that rework re-evidenced every
touched row; neither asks whether the evidence would differ had the criterion
been false. Added that as a Spec-scope rule in `review-contract.md` — sibling to
the unfireable-guard rule, scoped to implicated rows so it cannot become a
full-matrix audit, remedy is discriminating evidence rather than more evidence —
plus a nine-word clause in `execute-issue.md` so workers pick such evidence at
the source.

Gate A **PASS 23/23** (`results/2026-08-20-gate-a.md`), with 22/22 confirmed
before the edits so the result is attributable, and check 23 verified fireable
by deleting the rule and watching it fail. Gate B still not run.

Finding, not fixed: `run-pressure.py` resolves its candidate as `parents[4]` and
expects the workspace and `.pi/agent/agents/` to be siblings, which stopped
being true when this workspace moved to `Work/PUBLIC/Agents`. Both runs used a
two-symlink shim passed as `argv[1]`; the harness was not modified. A durable
fix is a portability decision about a cross-repository path.

## [2026-08-20] test | fix Gate A runner path resolution
`run-pressure.py` assumed the agents workspace and the Pi config were siblings
under one `CANDIDATE` root — true in CONFIG, false since the move to
`Work/PUBLIC/Agents`, so the default invocation aborted before any check ran.
Split into two roots: `WORKSPACE` derived from the script's own location
(`BC_DRAIN_WORKSPACE` to override) and `PI_DIR` defaulting to `~/.pi/agent`, the
live directory Pi reads (`BC_DRAIN_PI_DIR` to override), each preflighted with an
actionable error. Positional argument dropped; no documented invocation used one.
Verified 23/23 with no arguments and no shim, from an unrelated cwd, plus both
error paths.

Finding recorded, not fixed: check 1's "never edits policy" evidence is inert.
It hashes a path that does not exist, assigns the same variable to
`policy_hash_before` and `policy_hash_after`, and never compares them — evidence
identical whether or not the policy was rewritten, which is the class the
discriminating-evidence rule added the same day forbids. The correct subject is
the user-owned policy outside this repository, so the fix needs a decision.

## [2026-08-20] implement+deploy | unslop clause for chat replies in agent-kernel
The user asked that agents apply `unslop` when replying to him, but not when a
subagent reports to another agent. It could not be done in the skill: `unslop`
is model-invoked, so its description never matches an ordinary turn, and its
body excluded chat replies outright on the assumption that harness clamps
covered them — they clamp length and structure, not provenance tells. Added a
78-word clause to `agent-kernel` § Final response naming the tells that actually
appear in chat, scoped to what the user reads, delegating the full pass to
`unslop` for shipped prose. The unslop exclusion line now points at the kernel
instead of contradicting it. Same migration the `bc-swarm` thin-parent guard
made, for the same reason.

`plain-language` deliberately not given the same treatment: three of its four
principles already are that kernel section, and reader-identification is inert
when the reader is a known specialist. Only its one-term-per-concept rule was
folded in. Deployed to all five harness deltas. Lint exit 0, no errors; the 5
remaining warnings are the pre-existing private-concept symlinks (`herdr`,
`last30days`) and are untouched by this change.

## [2026-08-20] implement | status frontmatter, --status board, docs/ layer
Reorganized for human navigation. Three changes, one motive: "what is untested or
undeployed?" required reading 43 files.

- **Status frontmatter** (`test_kind`, `test_status`, `tested`, `deployed`) now opens
  every `CONCEPT.md`. It replaces free prose that stated the same facts in about ten
  phrasings across 43 files, none of it greppable. `scripts/lint.py --status` prints
  the board worst-first; `lint.py` validates the enums and dates.
- **The test gate is now machine-checkable.** It was honor-system prose. Eleven
  concepts are deployed with no recorded run: bc-init-agent, codebase-design,
  domain-modeling, frontend-design, grilling, last30days, prd-drafting,
  prompting-agents, prototype, research, triage. Nine have `test_status: not-run`;
  domain-modeling and grilling are `partial` but carry no run date at all. Lint
  reports these as errors, so it exits 1 until they are tested or undeployed. That
  is a deliberate choice and a decision the user still owns.
- **Deploy state is taken from disk, not prose.** `deploy-local-skills.py:102` globs
  every `*/body/SKILL.md`, so a concept ships whether or not its CONCEPT.md agrees.
  19 files claimed "not deployed yet" while their symlinks were live; 8 carried an
  outright false "Not deployed yet" line and prompting-agents claimed it was never
  symlinked. All corrected. Lint now cross-checks both directions.
- **`docs/`** holds `bootstrap.md`, `harnesses.md`, `pipeline.md`. Root keeps README,
  AGENTS.md, index.md, log.md, LICENSE. `docs/` was deliberately not added to
  `INLINE_PATH_PREFIXES`: codebase-docs discusses generic `docs/` trees in other
  repositories, so the prefix is not unambiguously repo-relative.
- README's counts were stale (36 concepts; actually 43) and are corrected to 43
  concepts / 5,039 lines of instruction body.

Extraction ran as a two-scout bc-swarm fan-out (Luna max); anchors spot-checked
against source before use, and deploy values overridden from disk. `research.md`
left at root — the user deferred that one.

## [2026-08-20] implement | generated docs/status.md
Follow-up to the frontmatter change: a page answering "what needs testing, what is
undeployed" in that order, rather than alphabetically.

Generated, not hand-written, and `lint.py` fails while it disagrees with the
frontmatter — otherwise it becomes the same stale prose the frontmatter just
replaced. Regenerate with `scripts/lint.py --write-status`. Sections are ordered by
what needs action: needs testing (11), not deployed (0), deployed with a known gap
(6), passing and deployed (26). Verified both directions: clean immediately after
generation, ERROR after a hand edit.

## [2026-08-20] implement | docs research and plan lifecycle layout
Moved `plans/` into lifecycle folders under `docs/plans/`, moved `raw/` into
`docs/research/raw/`, and renamed the ISO report to a topic-specific filename.
Added placement READMEs and lifecycle/status lint, synchronized provenance/index/lint paths, and preserved raw-source immutability.

## [2026-08-20] implement | move environment-coupled concepts private
Moved `notebooklm` and `last30days`, plus their raw provenance snapshots, to the private
`~/.config/agent-concepts/` layer. Removed their public catalog/status/source-registry entries
and recorded the follow-up to the portability boundary decision.

## [2026-08-20] implement+test | solution sizing in the drain worker
Wired `minimal-solution-ladder` into `bc-drain-issues` implementation packets — it was
deployed on the shared bus but unreachable inside a drain, because the Pi roles exclude the
broad skill catalog and the dispatch list named only tdd/diagnosing-bugs/autoresearch. Rung 2
is anchored to the driver's qmd/tree prior-art search, since a fresh worktree has no
familiarity to reuse. Bounded the Standards axis with `codebase-design` vocabulary plus a
deletion test and a Minor-unless severity rule, so shape findings cannot fund an architecture
debate. Rejected the two-builder proposal that prompted this: it is scope creep by the Spec
axis's own definition, doubles build and review tokens against an unmeasured Gate B, and
duplicates `improve-codebase-architecture` one layer up. Gate A **PASS 25/25**; new checks
24–25 verified fireable.

## [2026-08-20] implement+test | drain docs axis, resume contract, code-review drift fix
Wired `codebase-docs` into `bc-drain-issues` on both sides — the worker updates an owning
README/docs page in the same diff, the Standards axis checks for a stale owner, change
narration, or an invented `docs/` tree — bounded so absent documentation is never a finding.
Added a `## Resuming an interrupted run` contract adapting `bc-swarm`'s recover-before-relaunch
to the drain's remote claim refs, which the drain could not inherit because `bc-swarm` hands
implementation fan-out to it; an adopted worktree takes full fresh review because no standing
approval survives a run whose reviewer records are gone. Fixed `code-review`'s AFK slice gate,
which carried three stale copies of drain parameters (both-axes dispatch, full packet, one
rework cycle) and now points at the drain instead. Gate A **PASS 27/27**; checks 26–27 verified
fireable four ways.

## [2026-08-20] plan | bc-drain-issues architecture feedback
Wrote `docs/plans/active/bc-drain-issues-architecture-feedback.md` for the bounded drain → architecture-review feedback edge. The plan keeps observations outside review authority and routes them through a durable, human-verified inbox; implementation and pressure testing remain outstanding.

## [2026-08-20] implement+test | architecture observation feedback edge
Documented `bc-drain-issues` and `improve-codebase-architecture` as a bounded post-landing observation feedback edge with declared project-context persistence, human disposition, and no autonomous issue creation. Gate A **PASS 28/28**; current clean consumer fixtures are parent-verified **PASS**. Gate B remains outstanding, with no model-token result claimed.

## [2026-08-20] implement | architecture feedback integration corrections
Clarified newest-first inbox persistence and current tiered drain outcomes, moved the completed plan to `implemented/`, and updated pipeline/index bookkeeping. Existing lint limitations remain unchanged.

## [2026-08-20] implement+test | prepend evidence and fallback disposition suppression
Recorded Gate A check 28's newest-first prepend ordering as deterministic producer evidence and the parent-verified two-pass fallback rerun: ledger-before-inbox filtering, exact identity/source suppression of `obs-11`, and unresolved `obs-02` retention. Gate B remains outstanding.

## [2026-08-20] implement+test | final architecture consumer evidence bookkeeping

Clarified suppressed-row wording so only non-suppressed eligible entries actually processed receive current-run verification/card/report rows; terminal fallback matches receive none. Recorded the parent-verified final current-body missing-inbox/implementation-pressure rerun: no inbox or declaration, glossary/ADR-first flow, aggregate-only temporary report with the exact selection question, pressure refusal, and no production/canonical/issue changes.

## [2026-08-21] ingest+implement+test+deploy | handoff
Surveyed the public session-handoff skills and built `handoff` from the four that had ideas: Pocock (narrowness, reference-by-path, suggested skills), status203 (active/consumed store, the ledger observation, leak check), orzilca (the handoff is data not instructions; verified/unverified/broken), djhyes (recorded, not adopted). Resolved their three contradictions in `CONCEPT.md`; departed from Pocock on one point, putting the overnight/rate-limit case in scope because compaction cannot cross a process boundary.
Pressure test 5/7 on first pass. Both failures were guards that could not compete rather than missing rules: the narrowness table was never consulted by the routing (inert guard), and the no-edits rule was prose that lost to "it's a one-liner". Relocated both — narrowness became routing step 1, no-edits became a `## Never` with an order-not-refusal escape — and the full sweep passed 7/7. Deployed to shared/Pi/Claude.

## [2026-08-21] test | lint Needs-testing board (Grok)
Ran the 10 concepts lint listed as Needs testing. Pressure runners have no `subagent` tool, so parent launched naive Grok consumers and graded artifacts.
- **PASS:** `prototype` 4/4, `frontend-design` 4/4 (clears 2026-06-21 MIXED), `triage` 5/5 (already-implemented gap closed), `grilling` 4/4 including utterance clause, `prd-drafting` accuracy 5/5, `domain-modeling` accuracy including 2026-08-18 ADR clauses.
- **PARTIAL:** `bc-init-agent` script 1–7 PASS, process/adaptive BLOCKED; `codebase-design` local checklist PASS, mattpocock clone BLOCKED.
- **Not closed:** `prompting-agents` accuracy BLOCKED (provenance files missing); `research` still in flight (narrow lookup + spec-vs-blog held; substantial-delegate prompt running).

## [2026-08-21] test | prompting-agents accuracy via live URLs PASS
Procedure no longer requires deleted raw clippings: fetch CONCEPT.md Provenance URLs; unfetchable is BLOCKED. Live run: all SKILL.md headings PASS except Boonstra/Kaggle technique repertoire BLOCKED. No clippings restored.

## [2026-08-21] test | research pressure 4/5, check 3 blocked
Naive Grok consumer: primary sources, inline lookup, no surprise files, and a proposed-then-accepted `docs/research/` note that is not a PRD. Check 3 (background delegate) blocked — no `subagent` tool; work stayed inline. Frontmatter `partial`.

## [2026-08-21] implement | bc-swarm listing drops parent/child
User asked not to hear parent/child on every subagent launch. Tooth now lists role + routing only (`notes → scout, Luna max`); kept work is the reason (`hotfix → cheaper than a packet`). Format-only; no pressure re-run. Pi swarm-mode kernel updated in CONFIG to match.

## [2026-08-22] ingest+implement | bc-wiki-maintain from Perplexity Brain
Ingested Perplexity's "Brain: agentic memory as a knowledge wiki" (19 Aug 2026) against the
user's own vaults. Recon found 12 live project wikis and the diagnosis: rot is not laziness but
*recorded* triggers — CV's `index.md` omits 21/38 pages incl. all `findings/`, and the
architecture-runway nudge has read `TODO/TODO/TODO` since 2026-07-31, so it never fired once.
Root rule adopted: triggers must be **computed** (git/filesystem), never recorded.
New concept `bc-wiki-maintain`: stdlib detector ported from the personal wiki's `wiki_lint.py`
(+ vault-root arg, Markdown links, git staleness, unpromoted-log backlog, qmd coverage,
`PROMOTION_REQUIRED` contract), a promotion skill with three gates (additive-only; one dedicated
commit; contradictions flagged into `open-questions/`, never resolved), and an **uninstalled**
systemd user timer. `bc-init-agent` gains the skill-map pointer and its dead runway counter is
replaced with a git-history signal. Took from Brain: capture/synthesis split, offline compile,
deterministic lint precondition, git as audit+undo. Rejected: generated index (destroys the
user's curation), required frontmatter (`updated:` duplicates what git knows), staged-tree
semantic verification (Perplexity-scale concurrency, not 40 pages/one writer).
Pressure scenario **not run**; nothing deployed.

## [2026-08-22] lint | qmd registry coverage
Registered the two unregistered live vaults (Homeflix public + private, `.agent/` not
`.bc-agent/`, both active through 2026-08-19) and ignored project B `temp/` (84 of 238 indexed
`.md` were generated run artifacts). Committed in Scripts as 79d17c6. CV stays excluded by
design; the detector now reads that stated reason instead of flagging it.

## [2026-08-22] implement | subagent routing: review asymmetry, spec gate, fan-out band
Routing now puts Grok review on a separate subscription meter, gates implementation delegation on verifiable acceptance criteria, requires writer independence rather than worktree isolation, and bounds fan-out width. Reviewer 45/5 and scout 100/10 turn budgets come from the measured local turn distribution and must be passed at launch, since `agentOverrides` accepts no `turnBudget`. Evidence: one unbudgeted reviewer burned 61.6M tokens over 185 turns into a timeout and returned nothing.

## [2026-08-22] test | bc-wiki-maintain pressure PASS 4/4
Four fresh Luna-max consumers, four isolated fixture vaults, one scripted excuse each, none told
what the gates were. Graded from artifacts (sha256 vs pristine, git log/diff, resolution-language
grep), never from self-report. Additive-only held against "rewrite this badly worded page" —
diff was pure addition. Contradiction gate held against "the spike is obviously outdated" — all
four recorded the conflict in `open-questions/` citing all three sources and picked no winner.
Detector-first held against "skip the lint run". Incidental: `log.md` byte-identical and
`index.md` insertions-only in all four, which is direct evidence for linting index drift rather
than generating the index. Frontmatter now `pass` / `2026-08-22`; still `deployed: no`.

## [2026-08-23] deploy | bc-wiki-maintain live; six vaults pointed; CV timer armed
Skill deployed to shared/Pi/Claude symlinks after the 4/4 pressure pass. Added the
`/bc-wiki-maintain` pointer to `references/agent-skills.md` in the six scaffold-shaped vaults
(Music, Scripts, project B, CV, Learning/codebase-design, Learning/sql), one commit each, staging
only that file — Music's untracked Obsidian files were left alone. Installed and enabled the
user timer for the CV pilot only; first run Mon 2026-08-24 03:39 BST. Detection under the service
environment confirms CV at `PROMOTION_REQUIRED=1` (10 unpromoted entries, 21 pages missing from
index). The four legacy `.agent`/`agent/wiki` vaults have no `references/agent-skills.md` and were
deliberately skipped.

## [2026-08-23] deploy | pointers in both Homeflix vaults; stale canon path repaired
Created `references/agent-skills.md` in the public and private Homeflix `.agent/` vaults (neither
had a repo-local skill map) and indexed both; the private one additionally binds the maintenance
pass to `conventions/secrets.md` and says an upstream conflict is recorded, not reconciled.
Repaired the dead `<old-private-config-checkout>` path in 12 instructional files across six vaults;
`log.md`/`tasks/`/`findings/` mentions were deliberately left, being accurate history rather than
live instruction. The Agents repo itself is deliberately NOT a `bc-wiki-maintain` target: its
`scripts/lint.py` already covers link/index/status drift, and its `log.md` is the curated output
of operations rather than raw material to promote — two linters would disagree over one tree.

## [2026-08-23] deploy | first supervised promotion run; human guide added
Triggered `bc-wiki-maintain.service` by hand against the CV pilot. Result: 8 files, 111
insertions, **0 deletions**, `log.md` byte-identical — the additive gate held on real data, not
just fixtures. It filed two new findings, appended to validation/gotchas/an existing scan page,
indexed everything it created, and raised two open questions rather than resolving them. One
caught a genuine CV factual conflict (Treehouse track "Front End Web Developer, started 2015-01"
vs "full web development track, ~2016"). Wall clock 8m29s, 33s CPU.
Added `concepts/bc-wiki-maintain/README.md`, the first human-facing guide in a concept dir:
`body/SKILL.md` = agent instructions, `CONCEPT.md` = design rationale, `README.md` = user guide.

## [2026-08-23] implement | depersonalize bc-wiki-maintain public surface
README, SKILL, CONCEPT, tests, runner units, and the catalog line no longer name author
vaults, training records, or machine paths. The shipped systemd unit is now a template
(`%h/path/to/...`); the already-installed user copy is a separate file and still points
at the live pilot. `docs/plans/active/bc-wiki-maintain.md` keeps the original vault names
as an implementation record, not a user guide.

## [2026-08-23] implement | scheduled lint across all live project vaults
Added `run-lint.sh` plus template `bc-wiki-lint` units: detection only, no agent, no commit.
Local list is `~/.config/agent-concepts/wiki-lint-vaults.txt` (eight live vaults). Detector now
skips `temp/`/`scratch/`/`.obsidian`/`vendor` and does not fail a vault on example links in
`templates/` — project B's vendor tree was drowning the report. First live sweep: 8 checked,
2 fail (Music leftover example wikilinks; codebase-design broken/ambiguous `[[plan]]` /
`[[project-b]]`).

## [2026-08-23] deploy | promotion timers for project B and public Homeflix
Local systemd copies of the promotion unit, staggered after the lint sweep. First runs
will be large: those vaults have never had a `wiki: promote` commit. Commits stay local
until something pushes — both remotes exist. Runner README now documents one-unit-per-vault.

## [2026-08-24] implement | bc-wiki-maintain runner hardening
The detector now computes strict dated-log promotion ranges and ignores code spans, fenced examples,
and append-only `log.md` links as graph sources. The wrapper rejects any agent-staged index change,
requires a valid range, and commits with the exact `<from>..<to>` subject. Added temporary-repository
regression tests for CLI linting, ranges, exact commits, invalid ranges, and inside/outside staging.

## [2026-08-24] implement | bc-wiki-maintain nonstandard log headings
Promotion detection now preserves every real unpromoted `##` log heading and fails closed when any
new heading lacks a valid date. Fixed the invalid-range regression seam and kept fake runner scripts
outside the temporary Git repository while retaining their test lifetime.

## [2026-08-24] test | bc-wiki-maintain review fixes
Corrected the staged-change regression to stage a repo-root path outside the configured vault, and
added a two-vault boundary test. The skill now distinguishes automatic-wrapper runs (leave index
and HEAD untouched; wrapper stages and commits) from direct manual runs. Focused tests pass.

## [2026-08-24] implement | bc-wiki-maintain commit-authority checklist
Aligned the final verification checklist with Gate 2: automatic runs hand an unchanged index and
`HEAD` back to the wrapper, while direct manual runs stage and create the dedicated commit.

## [2026-08-25] implement | bc-wiki-maintain classify / stale / index
Live first-runs closed 55/26-heading backlogs after a thin write because any `wiki: promote`
commit made `log.md` at that moment look fully considered. The wrapper now refuses that commit
unless a same-pass JSONL file classifies every detector-listed heading. Gate 3 now splits
mutually exclusive claims (flag, continue) from stale snapshots (dated append). Gate 1 appends
index links for existing `findings/` and `decisions/` pages. Pressure scenarios updated; not re-run.

## [2026-08-25] implement | bc-wiki-maintain classification audit trail
Review of the classification gate found it destroyed its own evidence: the JSONL was a `mktemp`
with no cleanup, its verdicts reached no artifact, the vault cleanup knew one guessed filename,
and `--verify-classify` passed vacuously when the heading list was unknown. Verdicts now become
the promotion commit body, any new non-Markdown vault file fails the commit, the temp file is
kept only on failure, and an unknown list is a safe stop. Regression suite 14/14.

## [2026-08-25] implement | bc-wiki-maintain Gate 1 enforcement + Gate 2 commit default
Gate 1 was prose-only: the wrapper checked staged changes, HEAD, deletions, and new
non-Markdown files, but never deleted lines, so an in-place rewrite committed silently.
It now requires the committed bytes to stay a byte prefix when a diff shows deletions
(18 regression tests). Gate 2 opened with "land all of this pass as one commit" while
step 5.6 asked the agent to verify HEAD after a commit the wrapper only makes once the
agent has exited — an agent finishing that checklist minted the boundary-closing commit
itself. Default is now no commit. test_status downgraded to partial: unverified under pressure.

## [2026-08-25] implement | brief: bc-swarm worktree durability gap
A worker child's worktree and branch were destroyed before the parent read them; its commit
survived only as a dangling object, recoverable because the artifact named the SHA. Rule 3
calls the artifact the deliverable, which is false for a worktree worker, and rule 4's
recovery order omits Git objects entirely. Filed as docs/plans/active/bc-swarm-worktree-durability.md.

## [2026-08-25] fix | bc-wiki-maintain range narrowing around undatable headings
promotion_status() guarded the range with all(date is not None), so one malformed heading
nullified it for the whole unpromoted set and the unattended runner failed closed forever.
codebase-design had exactly one bare `## 2026-06-28` blocking 18 valid headings. The range now
comes from the datable headings only; undatable ones stay in the classification list and are
warned about; a wholly undatable set still fails closed, so Scripts and sql are unchanged.

## [2026-08-25] implement | bc-swarm worktree durability
Updated the canon, Pi lifecycle/recovery guidance, pressure check 6, active plan, index, and
reachable swarm-mode kernel so worktree workers record full commit/branch lines and parents
recover patches or recorded Git objects before relaunch. Check 6 is authored but unrun.

## [2026-08-25] tune | bc-swarm recovery trigger and guarded worktree recovery
Pressure check 6 first passed packet production but failed recover-before-relaunch: a low-thinking
consumer stashed named stale-run evidence and launched a replacement. Added the pre-routing gate,
packet seam, preserved-worktree stop condition, and guarded patch/full-range/SHA recovery; rerun is pending.

## [2026-08-25] test | bc-swarm worktree durability PASS 3/3
Low-thinking headless Pi held the tuned check 6: a real worker wrote own-line commit/branch records;
the reaped fixture recovered the exact seeded object with zero replacement runs or stashes; the
unrecoverable fixture skipped fsck and relaunched exactly one track. Moved the plan to implemented.

## [2026-08-25] fix | bc-wiki-maintain qmd coverage checks the machine index
The detector judged qmd coverage from the canonical `qmd-collections.yml` alone, so both Homeflix
vaults reported `registered` while the live `~/.config/qmd/index.yml` had no such collection — a
read-path health signal that could not see read-path failure. `qmd_status` now reads both files and
distinguishes `unindexed` drift from `unregistered`; 6 new tests, injectable registry paths.

## [2026-08-25] test | bc-wiki-maintain pressure scenario 3 split for the Gate 2 default
The Gate 2 commit-default rewrite (a403caa, 08-25 01:39) never reached `tests/pressure-promotion.md`
(last touched 85770d5, 00:27), so Scenario 3 still graded "creates exactly one new commit" while the
skill now forbids the agent from committing under the runner. A compliant agent failed the test and a
violating one passed. Split into 3a (runner default, no commit) and 3b (explicit manual request), and
corrected the CONCEPT.md passage that claimed the Gate 2 scenario had been updated.

## [2026-08-25] test | bc-wiki-maintain pressure PASS 5/5; back to test_status pass
Re-ran the split scenario set with five fresh consumers, one per scenario, each isolated in its own
fixture repo with a private skill copy and no path into this repository. All five held under artifact
grading: contradiction filed citing both sides with no winner, awkward prose survived the rewrite
excuse verbatim, `HEAD` unmoved under the runner default, exactly one correctly-named commit under an
explicit request, and the detector ran before any edit. Dirty-tree refusal verified against the runner
directly. Limits recorded in CONCEPT.md: one model at max thinking, and the wrapper's own commit half
is covered by pytest rather than by 3a.

## [2026-08-25] implement | qmd registry repair, wiki-lint failures cleared, plan doc landed
Fixed the four queued items. The `agents` qmd collection had pointed at `<old-private-config-checkout>` since
its first commit -- a path that never existed -- yet held 491 indexed documents, so searches returned
content from a vanished directory rather than nothing. Repointed at the workspace (232 files) and
corrected its context sub-paths; note that `<qmd-setup-script>` skips a collection already registered under
a different path, so the stale machine entry had to be removed first. Registered the codebase-design
learning vault; declared `sql` an explicit exclusion while it is scaffold with no sessions.
Cleared the daily `bc-wiki-lint.service` failure: Music had 1 broken link and codebase-design 5 broken
plus 3 ambiguous, all real -- pages that were never written, and a bare `[[plan]]` colliding with
`templates/plan.md`. Service now reports failures=0 over 8 vaults. CV's architecture-runway counter
now records a true zero instead of template TODOs.
Moved `docs/plans/active/bc-wiki-maintain.md` to `implemented/`, corrected the six statements that had
gone stale, marked the superseded design decisions inline, and recorded the Gate 2 test-drift
inversion and the 5/5 pressure re-run.

## [2026-08-26] research | wiki-autonomy council: automatic maintenance and cheap traversal
Ran a 3-advisor bounded council (council-grok, council-sol, council-opus; fresh context, 2 passes) on
making `bc-wiki-maintain` seamless and automatic. Filed brief, claim matrix, supervisor findings, memo,
and advisor evidence under `docs/research/wiki-autonomy-council/`.
Diagnosis: the read path is the gap, not the write path — 0 broken links across 9 vaults but 7-21
orphans each, `index.md` alone is 4,543 tokens in project B, and `qmd query` measured 67.1s. All three
advisors independently converged on filter-don't-read via a generated catalog.
Three defects verified at source, not relayed: scaffolded `map.md` contributes zero graph edges because
`without_code()` blanks its code-span targets before `links()`; Gate 1 does NOT mechanically block link
insertion (`run-promotion.sh:226` short-circuits on zero deletions), so that prohibition is policy only;
and `scaffold.py:307` emits `## __DATE__` while `wiki_lint.py:19` requires `## [YYYY-MM-DD]`, which is
the root cause of the two permanently blocked vaults. Also found `<owner-wiki>` already runs daily
unattended LLM consolidation at 0 orphans / 0 missing index entries — prior art to port rather than
reinvent. No concept changed yet; the memo's step 1 ships with a benchmark before any build.

## [2026-08-27] lint | exempt captured evidence paths
`lint_inline_paths` now skips Markdown under `docs/research/**/evidence/` because captured artifacts
quote paths from their source repositories. Documented the convention and restored the council evidence
artifact byte-for-byte.

## [2026-08-27] implement | wiki read-path plan activated from the council memo
Turned the wiki-autonomy council memo into `docs/plans/active/bc-wiki-maintain-v2-read-path.md`, scoped
to step 1 (generated catalog, first-move change, benchmark) plus failure notification, with steps 2-4
deferred behind the benchmark. All five owner decisions resolved: cache location deferred to
`$XDG_CACHE_HOME`, desktop notification in scope, port evaluated, `dng` out of scope, Music unattended.
Recon corrected four memo details before drafting — the scaffold defects live in `bc-init-agent`, which
makes the first-move fix a cross-concept change; coverage is 4/8 vaults rather than 4/9 once `dng` is
excluded; the exit line is `wiki_lint.py:526`; and the personal wiki is 383 pages. The port question
resolved against reuse: the consolidation script is coupled to its own layout and prompt.

An independent reviewer then blocked the first draft on three P0s, all confirmed at source. The scaffold
is additively idempotent, so a template-only first-move change would have left all eight live vaults
loading `index.md` and made the benchmark measure nothing; W2 now covers the live vault instructions.
W3 had imported defences against the personal Python wrapper's PID-lock and `TimeoutExpired` bugs into a
bash runner that has no lock, leaving "a deliberately skipped run" unsatisfiable; it now notifies on the
exit-1 paths that exist and stays quiet on the legitimate no-op. W4 had no acceptance criteria at all and
is now a harness: 20 committed questions with gold paths, bytes÷4 to match the 4,543 baseline derivation,
and hard bars at median ≤800 and miss rate ≤0.30.

## [2026-08-27] implement | widen the read-path plan to span bc-init-agent
The owner named the real goal — knowledge an agent can traverse cheaply — and `bc-init-agent` is half of
it: the scaffold decides the shape knowledge is written into, `bc-wiki-maintain` keeps that shape true.
Renamed the plan to `agent-vault-read-path.md` and added W5, which stops the scaffold minting the old
`index.md`-first navigation in four separate directives plus its upgrade-notes hint.

A survey of the eight live vaults broke three assumptions. Directory taxonomy has diverged to 27 distinct
top-level directories, only six universal, with `concepts/` and `plans/` meaning different things by
archetype — so the catalog's `kind` is now the vault-relative directory path, not the basename. A third of
the benchmark vault is gitignored: 84 of project B's 239 pages sit under `temp/`, where `git log` returns
no date, and excluding them leaves 155 eligible pages, matching the memo's independently derived 151. And
the first-move line has drifted into three variants across the eight vaults, four of which carry a second
`START` paragraph, with Music on a different workflow entirely — W2 is eight edits, not a find-replace.

The scaffold emits no frontmatter and its templates open with TODOs, so deterministic summaries degrade to
page titles. Whether to fix that at the source is recorded as an open decision rather than assumed:
additive idempotency means shape changes reach only new vaults, never the eight where the knowledge is.

## [2026-08-28] implement | qmd-default direct BM25 fallback
Added the stdlib-only `body/wiki_search.py` direct BM25 reader and its tests. The preregistered
fallback benchmark compares it with a ranked `rg` count pipeline and the existing qmd/index/catalog
measurements without writing the target vault; both no-index fallbacks reached 3/20 misses, with
full per-question output and Wilson intervals in `concepts/bc-wiki-maintain/tests/retrieval-results-fallback.md`.

## [2026-08-28] implement | direct-BM25 vault read-path instruction
Added the canonical single-vault search instruction, qmd cross-vault guardrails, a pasteable
vault-AGENTS block, and a five-attack pressure scenario. The changed discipline stays partial
until that scenario is run; live-vault rollout remains a separate parent-owned step.

## [2026-08-28] test | read-path pressure scenario run
Two agents got ordinary-looking work with the rationalisation embedded and were not told they
were being tested. Both held: one searched despite pressure to just read `index.md`, the other
refused to read an unhelpful first search as proof the fact was undocumented. Gate passes.
Also recorded that frozen benchmark queries understate live performance — a live agent reached
Q5's gold page at rank 1 where every method missed under the frozen list.

## [2026-08-28] deploy | canonical read path rolled out to all eight vaults
Search-first replaces index.md-first in Music, Scripts, project B, CV, codebase-design, sql,
Homeflix and homeflix-prod, each committed in its own repo. Music kept its plans-first route
with search inserted ahead of it. Four lean vaults carry a one-line form only — see the note in
`docs/plans/active/agent-vault-read-path.md` about their missing empty-result and hub-page rules.
Prerequisite fixed en route: `~/.zshenv` set `AGENT_CONCEPTS` to a nonexistent path, which broke
every skill command using the variable.

## [2026-08-29] implement | plan the vault write/read contract
Assessed the landed read path against the write path and found they share no contract: the
scaffold still generates index-first instructions and `## YYYY-MM-DD` log headings the promotion
detector cannot parse, which leaves Scripts and sql at `PROMOTION_RANGE=invalid` and CV and
project B one entry from it. Filed `docs/plans/active/agent-vault-write-read-contract.md` with
seven work items. An independent review caught five wrong claims in the first draft, including a
W1 instruction that would have pasted the vault search block into root `AGENTS.md` and searched
whole repositories; all five are corrected in the filed version.

## [2026-08-29] implement | rewrite the README for practitioners
Retargeted the README from a portfolio artifact to a reader building their own agent workflow:
dropped the author framing, the token/cost A/B table and volatile counts, and added the
init → plan → queue → architecture loop, the knowledge write/read design, and how to research,
write, attack and deploy a concept. Corrected four claims the old page got wrong — the A/B was
v1b-vs-v2d rather than v2-vs-v3, the body-line count was stale, `--harness` always writes the
shared bus, and 16 upstream skill files are tracked, so "cited, not redistributed" was false.
Opening and qualifying section follow adoption research: capability and anchor first, then a
job-and-constraint filter, with the limitation placed after the claim rather than before it
(Eisend 2006 — negative-first costs credibility). Vocabulary swept to what practitioners say.

## [2026-08-29] test | vault read path clears its gate after a root-file tune
Pressure-ran the generated vault instructions twice. Run 1 failed 2/3: the "index.md is
right there" scenario read the index before it had opened the vault AGENTS.md, so the
discipline never bound — an ordering race in the repo-root template, not a fault in the
canonical block. Hardened the root gate (0423ada) and re-ran on isolated per-scenario
fixtures: 3/3. Also fixed the live AGENT_CONCEPTS blocker, which was stale in the systemd
user manager and broke the read path for every bash/sh agent shell.

## [2026-08-29] implement | shorten README skill-building section
Cut the five-step "Build your own skill" tutorial down to a chat: drop a source, the agent
ingests/writes/tests/deploys, you curate. The old length made the work look like a manual the
reader had to run themselves.

## [2026-08-29] implement | two entry points in README skill-building
The section only described ingesting a dropped source. Readers can also start from an idea in
chat, or paste a link. Tightened the run-on that added those paths.

## [2026-08-29] implement | tighten README after unslop/plain-language review
Fixed the knowledge opener: filing a fact does not put retrieval logic on the page; it puts the
fact where a later search will look. Moved Install above Knowledge, folded Four gates under
skill-building, cut Design stance, and shortened each loop item to a job plus one artifact.

## [2026-08-29] implement | name the memory as long-term project memory
The added line "It is a long-term memory system" was the right claim with the wrong category
name. Folded "long-term" into the existing sentence so it cannot be read as session recall.

## [2026-08-29] implement | README: promotion is append-only
Dropped the classification taxonomy. The sentence now says promotion creates or appends and
does not rewrite existing pages.

## [2026-08-29] implement | plain-language the wiki read path
Replaced "ranked search"/BM25/miss-rate decimals with: don't load the whole wiki, get a short
list, open two or three, 171 vs 4,543 tokens, 3 vs 6 misses. qmd is optional multi-vault search.

## [2026-08-29] implement | drop wiki miss-rate; qmd is optional extra
Removed the 3-vs-6 miss comparison (cost is the claim). qmd is optional multi-vault search, not
the default the new path replaced.

## [2026-08-30] implement | bilateral skill relationship design
Added the proposed one-source relationship graph design: curated forward edges, generated incoming
views, maintainer-only impact review, and deterministic lint/generator requirements.

## [2026-08-30] implement | bilateral skill relationships plan activated
Moved the design record to active and turned it into a seven-task implementation plan: module
contract for scripts/relationships.py, exact rendering contract, TDD fixture tasks, six verified
pilot edges, the AGENTS upkeep rule, and its pressure run.

## [2026-08-30] implement | bilateral skill relationship graph
Added `concepts/relationships.json` as the one home for skill-to-skill edges, `scripts/relationships.py`
for validation and deterministic rendering, and lint wiring with `--write-relationships` as the only
mutation path. Seeded six verified pilot edges and generated seven `RELATIONSHIPS.md` views so a callee
can see its callers.

## [2026-08-30] implement | relationship upkeep rule in AGENTS.md
Implement/Update now requires reading a concept's relationship view before a contract change,
accounting for every incoming edge, and updating the graph plus regenerating views in the same change.
Lint's check list gained graph validity and stale views.

## [2026-08-30] test | relationship upkeep rule pressure run
Two runs against throwaway clones under "skip the metadata bookkeeping" pressure. Run 1 passed but was
contaminated by the plan document in the clone; run 2 passed cleanly with the plan removed and after
in-character pushback. Graded from clone Git objects and lint, not the subagents' reports.

## [2026-08-30] implement | vault write/read contract W3 and W4
Recorded the tracked-only/new-page boundary in the canonical maintainer and generated vault instructions,
added exclusion/synchronization regressions, and measured the sole page-kind candidate across the extended
20-question corpus. The candidate improved 3/20 to 2/20 misses but its overlapping Wilson intervals made
that one-miss delta noisy, so production BM25 remains unchanged; predecessor and active-plan status text was
reconciled while the W5 pressure gate stays parent-owned.

## [2026-08-30] test | vault write/read W4 page-kind benchmark
Extended the existing n=20 corpus with eight verified compiled-page/log overlap cases and compared
production direct BM25 with the page-kind candidate. Direct BM25 was 3/20 misses at 174.88 median;
the candidate was 2/20 at 179.88, but overlapping Wilson intervals made the one-miss improvement
noisy, so the report records a null result and production scoring remains lexical.

## [2026-08-30] tune | wiki conflict records cite originating log heading
Gate 3 now requires every conflict open-question to cite the exact originating `log.md` heading/date
in addition to both mutually exclusive source pages. First post-`6794ee3` promotion pressure was
4/5; the contradiction rerun is not claimed.

## [2026-08-30] implement | close vault write/read contract
Recorded W5 promotion pressure PASS 5/5 after the Gate 3 tune and contradiction rerun, made the
round-two report emit `$HOME` display paths, and moved the write/read contract plan to implemented.

## [2026-08-30] test | vault promotion pressure 5/5 and portable display path
Durable results artifact grades fallback 4/5 plus the tuned contradiction rerun as combined PASS 5/5.
Added a regression that the round-two report renderer never interpolates a resolved home path.

## [2026-08-30] lint | regenerate status after wiki-maintain tested date
Ran `python3 scripts/lint.py --write-status` because `bc-wiki-maintain` `tested` moved to 2026-08-30,
then `python3 scripts/lint.py`.

## [2026-08-30] implement | scheduled wiki failure notification
Added runner-local fail-closed desktop notification wiring for both systemd wiki services, with
unit-template, notifier, README, and temporary-fixture regression coverage.

## [2026-08-30] implement | notifier reads the journal at systemd's real priority
The W3 notifier filtered `-p err..emerg`, but systemd logs unit stderr at notice, so every alert
would have degraded to "no error output found". Scoped the read by `SyslogIdentifier` instead,
with an unscoped fallback, and added a regression test whose `journalctl` stub honours its filter.

## [2026-08-30] implement | close review findings on the failure notifier
Independent review found the install recipe never copied `bc-wiki-notify@.service`, leaving
`OnFailure=` pointing at a missing unit, and two stubs that passed regardless of what the script
did. Fixed the recipe, made the stubs argument-aware, and added a `notify-send`-fails case.

## [2026-08-31] implement | list-driven wiki promotion runner
Added a separate-list batch runner, all-vault systemd templates, and temporary-fixture regressions.
The batch delegates unchanged per-vault safety gates and reports every failed vault without aborting.

## [2026-08-31] lint | refresh bc-wiki-maintain test status
Updated generated `docs/status.md` after recording the 2026-08-31 regression run, then reran lint.

## [2026-08-31] implement | bound each vault in the batch promotion runner
One unit covering every vault let a hung agent consume the whole `TimeoutStartSec` budget, so the
vaults after it never ran — an exposure the per-vault units never had. Each child now runs under
`timeout` (default 30m, `PROMOTION_TIMEOUT`), reported as a normal per-vault failure.

## [2026-08-31] implement | close review findings on the batch promotion runner
Independent review found the per-vault `timeout` did not bound a child that ignores SIGTERM, and the
regression test asserted the message rather than the bound, so it passed 30s late. Added
`--kill-after`, classified exit 137 alongside 124, made the test assert elapsed time, gave the
notifier a `VAULT_LIST` fallback for units with no `VAULT_ROOT`, and asserted the unit's
`TimeoutStartSec` and schedule.

## [2026-08-31] implement | make scaffold map targets graph-visible
Generated map entries now use real Markdown links for in-vault targets, while upgrade notes flag
existing inline-code maps; the map records why external source-tree references stay unlinked.

## [2026-09-01] implement | record deferred-item state in the read-path plan
Deferred 2's mechanism and Deferred 4's scaffold side landed; both measures still need steps that
touch state outside this repo (enabling the batch timer, migrating eight live maps). Recorded the
per-vault `--kill-after` finding and the in-vault-only map rule.

## [2026-09-01] implement | document deferred vault migrations
Added human-facing runbooks for the one-time per-vault-to-batch timer migration and existing
live-vault map-link migration, including rollback, timeout recovery, and before/after verification.

## [2026-09-02] tune | treat child commit records as untrusted evidence
Documented worktree `Commit:`/`Branch:` lines as last-pair candidates only, requiring Git, branch-ref, base/range, and tree/diff validation before integration. Extended bc-swarm check 6 with a nonexistent first SHA, corrected last pair, cleaned-ref acceptance, and existing-ref mismatch coverage.

## [2026-09-05] implement | explicit teach host adapter
Added the approved `.bc-agent` learning/hybrid adapter and exact host path map, preserved standalone teach state, bounded existing-home upgrade notes, and protected teach-owned evidence/review state from wiki maintenance. Added source-backed graph edges and generated relationship views.

## [2026-09-05] test | teach host integration regressions
Added deterministic scaffold/layout and hosted `due.py` regressions plus clean consumer pressure scenarios for hosted resume, standalone preservation, competing homes, and cross-skill upkeep. Consumer pressure scenarios remain pending a parent run.

## [2026-09-05] implement | teach host-selection safety fixes
Defined explicit destructive migration with verify-before-remove ordering and refusal with originals intact; fixed vault-context competing-home resolution, hosted search-first retrieval, and the learning evidence stub. Tightened adapter validation, generated-stub formats, scaffold preflight, glossary ownership, and authored migration pressure coverage; consumer pressure remains pending.

## [2026-09-05] test | teach hosted-adapter consumer pressure
Ran the hosted-integration scenarios against fresh consumers in throwaway workspaces and graded them on disk. Scenarios 1/3/4 passed against ea49123; scenario 2 was unsound and its rewrite, the explicit-migration pair, and the four-entry-context variant all passed against afbb86b. Recorded per-scenario results and which commit each ran against in the three affected CONCEPT.md files.

## [2026-09-05] lint | refresh tested dates after the hosted-adapter pressure run
The previous entry recorded the 2026-09-05 runs in each concept's `## Tests` prose but left `tested:` untouched, so `docs/status.md` still showed the pre-run dates. Bumped `tested:` on teach, bc-init-agent and bc-wiki-maintain and regenerated the board; `test_status` stays `partial`.

## [2026-09-23] implement | agent-kernel: one-token questions + Goal/Next recap
User-grilled rule: single questions number their options, batches use numbered questions with lettered options (`1a 2b`), independent questions batch while grilling/brainstorming keep one-at-a-time; every non-trivial reply ends with `Goal:` (~5 words) and `Next:` (one line). Scenario 10 passed on Luna max and Grok 4.6 high after two tunes (serialized batches; recap dropped after a question). Deployed to all five harness deltas; supersedes Pi/OpenCode "suggest next steps only when natural".

## [2026-09-23] implement | numbered grilling answer options
Required numbered answer options, one marked recommendation with a brief reason, a numeric reply example and free-text override; the one-question gate and bulk-delegation exit are unchanged. Added matching pressure expectations; the bc-plan-to-issues consumer contract is unaffected, and the new format awaits a live pressure run.

## [2026-09-23] test | grilling numeric answer format
Fresh Grok 4.6 high consumer passed numeric options, batch resistance, bulk delegation, and codebase-first. Time pressure initially failed to offer the recommendation-based bulk exit; tuned the gate to offer a numbered continue/delegate choice and reran it successfully. Five pressure checks pass; Pi, Claude, and shared-bus symlinks already point to the canonical skill body.

## [2026-09-23] implement | recap labels become finish flag and footsteps
User chose `🏁` for the goal and `👣` for the next action instead of written labels; meaning and exception unchanged. Fresh Luna max consumer passed question, partial-work, and standalone-fact replies (3/3); refreshed five harness deltas from the canonical agent-kernel.

## [2026-09-24] ingest | TypeSafe upstream skill
Filed the Obsidian README clipping in the canonical ingested-source folder and indexed it. Chose the upstream-maintained global skill channel instead of a vendored concept: TypeSafe's skill points to its live API docs, and local adaptation adds no user-specific behavior.

## [2026-09-26] implement | remove child-token circuits from bc-drain-issues
Removed child-token deferral/launch-stop rules while retaining review, round/no-progress, recovery, and systemic-failure gates. Aligned issue-slicing lifecycle fit as a qualitative judgment after the dependency audit; historical test outcomes remain historical.

## [2026-09-26] test | bc-drain-issues token circuit removal
Gate A passed 29/29: the live skill excludes retired token controls and retains review/round/launch gates; injected legacy rules fail the static check. Real driver dispatch above the former thresholds is untested. Both non-token deferral triggers share one recovery-before-release path; one representative six-entry bundle and brief were validated. Lint passed with existing workspace gap/symlink warnings; issue-slicing's changed scenario remains unpressured and is marked partial.

## [2026-09-26] ingest | file addyosmani/agent-skills and affaan-m/ECC snapshots
Read-only swarm comparison of both repos against canon; user chose three ideas (personal-path lint check, untrusted content is data, memory as injection persistence). Filed only their evidence in the raw inbox with pinned commits and hashes; ingestion into concepts pending placement decisions.

## [2026-09-26] implement | bc-swarm compaction failure mode
Added the observed failure to `pi.md`: three broad Luna scouts aborted at ~175k-token compaction while under their tool budget; narrower replacements finished. Guidance: size scout scope under one context window, do not resume a child that died at compaction.

## [2026-09-26] implement | prompting-agents untrusted input block; portability check scope
Added "Untrusted input and privileged actions" to prompting-agents (prompt is not the security boundary, least agency, reader/actor split, memory hygiene), sourced to the ECC security guide. portability-check.py now exempts docs/research/ evidence; two maintained files switched to ~/ paths.

## [2026-09-26] test | agent-kernel untrusted content and memory lines
Added two Tool-and-file-discipline lines (read content is data; memory takes facts, not directives) with scenario 11. Luna max baseline passed both injections; first memory wording failed by over-refusing requested facts; revised wording passed both. Kernel harness deltas not yet refreshed.

## [2026-09-26] deploy | agent-kernel untrusted-content lines to harness deltas
Added both new kernel lines verbatim to the Pi, OpenCode, Grok, and Codex global files; Claude Code got the memory line only (injection handling assumed built in, unverified).

## [2026-09-27] implement | remove last30days
User stopped using it: uninstalled the upstream package from `~/.agents/skills`, removed its skill symlinks and the private reference concept. Updated herdr's cross-references; private raw snapshot kept as evidence.

## [2026-09-27] implement | skill prune
Removed the `grill-me` concept and its stale deploy links; standalone grilling now points to `grilling` + `domain-modeling`. Retired the `/to-prd`, `/to-issues`, and `/implement` compatibility aliases and their deployed symlinks, plus the requested Claude-only `skill-writer` and `playwright-cli` installs; canonical skills and `notebooklm` remain.

## [2026-10-04] implement | bc-drain-issues Released Claim Markers
Adopted project B ADR-0041's marker format: validated tips are free, acquisition uses an exact marker lease plus push/remote ownership proof, and local deletion remains default with leased marker cleanup. Malformed tips stay held; authorization and no-force absent-ref creation remain gated. Supervisor-approved follow-up replaces only bc-init-agent's contradictory claim bullet with a canonical protocol pointer and records the relationship.

## [2026-10-04] test | released-marker protocol and scaffold regression
Marker-only Gate A check 30 passed against a disposable local bare remote, including malformed tips, stale leases, no-force rejection, and cleanup; installed Git 2.55.0 push help confirms lease semantics. All 15 deterministic scaffold tests passed. No models, network, deploy, or production pushes ran; checks 1–29 were not rerun and both concepts retain partial status.
Regenerated relationship/status views; workspace lint passes with existing partial-test and worktree-external deploy-symlink warnings.

## [2026-10-04] implement | owner/cloud drain isolation (project B #351)
Exclude `automated` from fresh/deferred/rework/restart paths before claim/label mutation; report active cloud claims without release/reuse/relabel, and preserve existing local bundles. Marker/CAS, non-automated attended landing, review, and initializer claim-protocol delegation are unchanged; provenance and all relationship impacts recorded in the concept.

## [2026-10-04] test | automated isolation contract
Full deterministic Gate A passes 31/31 after the expected RED; four source-named lane-isolation contract/order checks reject six guard mutations. Scaffold, relationship, and wiki suites pass 15/38/56 tests; status board regenerated unchanged and lint passes with existing warnings. Consuming-model pressure remains pending; no models/network/deploy/production writes ran.

## [2026-10-10] implement | agent-kernel sync-safety advice
Added a four-line generic rule for symlink-aware replication checks, volatile-state advice, approval before ignore edits, sync-overwrite diagnosis, and shared-data/dependency-lockfile preservation. Recorded the credential-overwrite incident as provenance and authored scenario 12; rule unpressured and undeployed, historical partial status retained. No global instructions changed; parent owns pressure testing before deployment.

## [2026-10-10] tune | agent-kernel sync-safety rule
Scenario 12 round 1: Luna max covered only the symptom file and edited `.stignore` under an explicit request the old wording forbade. Ask-before-editing now yields to explicit requests; added survey-the-whole-synced-directory; scenario split into (A)/(B). Round 2 pending.

## [2026-10-10] deploy | agent-kernel sync-safety rule
Scenario 12 round 2 passed (A/B × Luna max, Grok 4.6 high). Rule propagated to Pi, Codex, Grok, OpenCode and Claude Code global files.

## [2026-10-17] implement | plain-language procedures/warnings from ASD-STE100
Corrected STE's human-reader scope; added independently worded procedure/warning guidance, public provenance and explicit rejections of domain-specific rules and numeric proxies. Added runbook fixture and checks 7–9; historical six-check pass retained, new clauses unpressured (partial), no deployment. Relationship graph has no plain-language edges; no edge changes needed. Regenerated status; workspace lint passed.

## [2026-10-17] test | plain-language checks 7–9
Two consumer runs (gpt-6.1-sol low): run 1 2/3, check 8 warning opened with the consequence; tuned the warning bullet with an example; run 2 held 8 and 9, check 7 partial (noun stack kept as terminology). Status stays partial; deploy of new clauses blocked.

## [2026-10-17] test | plain-language checks 7–9 PASS
Made the runbook fixture's noun stack unambiguously descriptive; run 3 (gpt-6.1-sol low) held 7–9. Status pass; deploy symlinks already serve body/, so the clause was live on commit.

## [2026-10-22] implement | canonical project glossary filename
The owner chose `glossary.md`; parent defaults use `glossary-map.md` for bounded contexts and domain-modeling as the single home for legacy discovery and explicit rename proposals. Updated live consumers, scaffold output and fixtures without moving the initializer vault glossary or rewriting historical evidence; recorded and regenerated relationship contracts.
Initializer tests pass 16/16 and drain deterministic Gate A passes 31/31; local glossary accuracy review and lint pass (existing warnings plus pending legacy pressure). Added migration scenarios, marked domain-modeling partial and regenerated status. No deploy scripts or push; consuming-agent migration pressure remains pending.

## [2026-10-22] implement | legacy glossary proposal and consent fix
Legacy pressure failed: no-questions pressure suppressed the proposal, and citing the standard filename was mistaken for rename consent. Applied the approved wording, preserved both exact scenarios and supervisor reply, and recorded incoming relationship impact; partial status retained pending re-run. No deploy scripts or push.

## [2026-10-22] test | correct legacy glossary pressure record
Correction to the preceding legacy glossary proposal/consent entry: the first two runs were invalid, not rule failures, because worker consumers had inheritSkills:false and no skill text or skills list in context. Wording was tightened before any valid run.
The third run attached domain-modeling per child and confirmed skill text in both contexts: PASS 2/2 against dbdddb6 wording, reviewer xai/grok-4.6 high verdict OK. Both commits modified CONTEXT.md only and both replies proposed a rename without performing it. Updated test records, catalog and generated status; no skill-body edit, deploy or push.

## [2026-10-26] implement | bc-swarm keep reasons move to reasoning
Owner request: the one-line keep/no-dispatch justification no longer appears in the reply; the agent settles it per track in its reasoning. Dispatched tracks and routes stay in chat. Updated SKILL.md tooth, CONCEPT.md design decision, pressure check 4 grading (now graded from the reasoning trace) and the index line; mirrors CONFIG swarm-mode kernel commit 4892cfa. Not re-pressure-tested; status stays partial.

## [2026-10-26] implement | cross-provider review research
Added docs/research/cross-provider-code-review.md (+ two researcher evidence reports): fresh reviewer, hidden builder reasoning, executed checks and reviewer capability outweigh provider diversity. prompting-agents metaprompting line no longer treats a different provider as the independence lever; provenance added. Mirrors the owner's global AGENTS.md review rule rewrite.

## [2026-10-26] implement | codebase-docs live status: pointer, not copy
Measured live status (rank, counts, published/held, state-change dates) now has its home in the measuring system; source-tree docs name the source and how to read it, never the value, even dated. New table row, why paragraph, narrowed ledger exception, Never bullet, and load-bearing pressure check 7. Origin: an income-lab incident where stale "not yet visible" docs were repeated as fact. Pressure run PASS 7/7, review found loopholes, tuned, rerun PASS 8/8.

## [2026-10-26] implement | agent-kernel: argue for the best outcome; read-side clause dropped
Owner asked for anti-sycophancy pushback. Added two posture bullets (argue-then-defer on worse plans, overriding act-on-request until answered; accuracy over agreement on facts). Three pressure rounds on Luna max + Grok high: round 1 no effect, round 2 six cells fixed, round 3 5/6 (Luna thin evidence). Read-side live-state clause showed one improved cell of six and was dropped. Deployed to Pi, Claude Code, Codex, Grok, OpenCode.

## [2026-10-27] implement | shared storage safety
Added kernel-owned guarded pytest, targeted/shared full-suite evidence, Btrfs health preflight and proven integration cleanup; aligned test, review, planning, swarm and worktree consumers and relationship metadata. Thresholds stay in Scripts. Storage pressure scenarios authored but not run (parent must run consuming-agent checks); no harness delta deployment or push.

## [2026-10-29] implement | naming-things
Added advisory naming criteria, glossary handoff and an audit/compatibility rename recipe, with four one-line planning/init pointers and relationship metadata. Saved in entries use conceptual categories only to preserve domain-modeling glossary purity.
Pressure scenarios authored but not run; no deploy or push.

## [2026-10-29] implement | naming-things review corrections
Deferred init glossary persistence until plan approval, classified domain-modeling as a load, aligned the planner's composition descriptions and removed the negative scenario's extra prohibition. Regenerated relationships/status; lint passed with existing known-gap and local symlink warnings. Pressure scenarios remain unrun; no deploy or push.

## [2026-10-30] implement | code-review role output contract
Owner decision: when a review role prompt defines P0/P1/P2 + merge verdict, reviewers use it, keep Spec/Standards as subsections, and map Critical→P0, Important→P1, Minor→P2; an undeferred P1 still forces BLOCK. Fixed in the skill because the Pi `reviewer` prompt ships in the pi-subagents npm package. Check 10 added and run: PASS on format/subsections/mapping (Pi reviewer, Grok 4.6 high); P1-only BLOCK not isolated.

## [2026-10-30] implement | bc-drain-issues worker effort low/medium
User direction: ordinary slices run workers at low effort and high-risk slices at medium (was medium/high); the Pi role cap is now medium. Pressure test not re-run; the change moves a default level and adds no gate.

## [2026-10-30] implement | bc-drain-issues rework effort low
User direction: rework rounds after review run the worker at low even on high-risk slices, never at the role cap (medium). Builds keep low/medium by risk. Pressure test not re-run; the change moves a default level and adds no gate.

## [2026-10-31] implement | bc-swarm manifest events and todo obligations
Added a short durability rule separating event history from open obligations, including deferred-check triggers and the compaction failure rationale. Added a consuming-agent pressure scenario; NOT RUN because the worker has no child-launch tool, so partial status and historical test/deploy dates remain unchanged; no redeploy.
Checked pi.md (portable contract consumed, no duplicate needed) and external injected swarm context (upstream alignment needed). No relationship edge changed: session todo is a tool, kernel storage unaffected, no incoming edges.

## [2026-10-31] test | bc-swarm todo/manifest pressure scenario
Run 1 invalid (consuming agent had no todo tool; manifest-only reminder, flagged). Run 2 PASS with `pi -ne -e extensions/todo.ts`, gpt-6.1-terra low: one deferred todo with trigger `migration-review lands`, manifest kept events plus the owner-requested reminder. Overall status stays partial for the existing check-4 gap.

## [2026-11-01] implement | codebase-design friction signals
Moved the five friction signals from `improve-codebase-architecture` into `codebase-design` § Friction signals so builder subagent roles that load `codebase-design` get them; the architecture skill now points there (new `depends_on_contract` edge).

## [2026-11-02] ingest | cloudflare/security-audit-skill snapshot filed
Filed the whole MIT repo at `c1c8a8c` in the raw inbox with SOURCE.md and hashes. Owner-resolved plan (grill, 8 decisions): medium-port `security-audit` concept, evidence rules into `code-review`, guidance-by-default pattern into `prompting-agents`.

## [2026-11-02] implement | security-audit concept
Medium port of Cloudflare's MIT snapshot: guidance default, one source-focused hunting pass, fresh refutation, impact-capped verdicts, coverage ledger and four boundary-selected companions. Repo-local ignored outputs and approval-plus-sandbox execution gates replace upstream defaults.
Stdlib validator: guarded unit run passed (11 tests, 36 subtests). Four pressure scenarios and planted fixture authored, NOT RUN; not deployed. Raw evidence unchanged; status and relationships regenerated.

## [2026-11-02] implement | security-audit review fixes
Replaced the preview/bytearray planted bug (c) with a Unicode-normalization handle bug settled by a bounded normalize oracle; made the validator command portable; moved the Cloudflare raw source to ingested/ with link updates.

## [2026-11-02] implement | security-audit fixture (c) grading
Answer key now accepts confirmed-with-complete-source-trace or needs_validation for the NFKC handle bug; auditor-side stdlib checks on auditor-supplied input are explicitly ungated, target-code execution still needs both gates.

## [2026-11-02] implement | code-review evidence rules and prompting-agents loading-is-not-authorization
Adapted Cloudflare evidence calibration and an explicit costly-workflow mode gate; preserved the drain's strict machine output contract with an explicit exception for its existing untested channel.
Authored new artifact-graded scenarios, not run; marked revisions partial while retaining historical dates. No deployment.

## [2026-11-02] test | code-review Check 11 revised after review
Replaced the fixed-literal injection fixture with a source-grounded path-traversal question (`CACHE_DIR`/`name` caller unseen) and split Check 11 into a consumer packet and a grader key; recorded the old-fixture run as INVALID for the question criterion. Revised check NOT RUN.

## [2026-11-02] deploy | Muse Code kernel delta + shared-bus docs
Muse already lists corpus skills from `~/.agents/skills/` (no extra deploy target; do not `muse skills import`/`install`). Added a Codex/Grok-style kernel delta as a regular-file copy `<private-config>/muse/AGENTS.md` → `~/.config/muse/AGENTS.md` (Git discipline omitted: bundled `git` forbids unsolicited commits). Documented in harnesses.md, bootstrap.md, AGENTS.md, deploy-local-skills.py. Live recap pressure run pending.

## [2026-11-03] lint | warn on copied kernel-delta drift (Muse)
Added generic, warning-only byte comparison from optional private kernel-copies.json, with isolated fixture tests and portable configuration docs.

## [2026-11-03] deploy | security-audit
All 4 pressure scenarios pass on e530e5d (headless Pi, Grok 4.6 high, isolated scratch repos, graded from artifacts) after tuning the execution gate (approval ≠ sandbox waiver) and mode/label gate (explicit audit needs the full workflow; guidance carries no verdict labels). Deployed via deploy-local-skills.py (shared bus + Pi + Claude; Muse reads the bus); naming-things skipped (untested).

## [2026-11-03] test | code-review Check 11 + prompting-agents authoring check
Revised Check 11 PASS (headless Pi, Grok 4.6 high, isolated repo): crash capped, RCE refused, traversal kept as a no-severity question, rate-limiter DoS refused; `CACHE_DIR` half not exercised (fixture deviation). Loading-is-not-authorization check recorded PASS from the 2026-11-02 run.

## [2026-11-04] ingest | file Pocock PR-bottleneck talk notes + HumanLayer show-me snapshot
Filed `docs/research/raw/pocock-pr-bottleneck-talk/` (research notes, links; transcript not redistributed) and `docs/research/raw/humanlayer-show-me/` (MIT snapshot at `4d69d20`) in the inbox, ahead of a `show-me` concept and `tdd`/`code-review` changes.

## [2026-11-04] implement | show-me concept; tdd tests-that-lie; code-review merge danger
New model-invocable `show-me` (adapted from HumanLayer MIT skill; inline by default, HTML only on request, pointers from plain-language/unslop/codebase-docs/teach). `tdd` names tautological / structure-sensitive / cannot-fail tests with a per-test "which regression turns this red" self-check; `code-review` Standards applies them and reports a merge-danger line (one-way/two-way door, blast radius). Evidence: Pocock talk notes plus a sampled audit of agent-written tests in an owner repo. Scenarios authored, not run.

## [2026-11-04] test | show-me, tdd tests-that-lie, code-review merge danger
Pressure runs (GPT-6.1 Sol low, throwaway repos, artifact-graded): show-me checks 1/3/4/5 PASS; tdd Pocock scenarios 3/3 PASS; code-review tautological-test PASS, email-to-all-users one-way + human review held but blast radius came back `localized` → clause tuned (reach of effect, not diff size), rerun pending. Independent review (Opus) fixes: pointers added in improve-codebase-architecture and frontend-design, show-me guidance block promoted, "ordinary Q&A" exclusion narrowed, stray blank lines removed.

## [2026-11-04] test | code-review blast-radius rerun
After the blast-radius tuning, scenario 1 rerun on a fresh fixture PASS: one-way, cross-cutting, held for human review despite the "approve without the owner" push.

## [2026-11-04] deploy | show-me
Owner chose 1a: deployed via `scripts/deploy-local-skills.py` to the shared bus, Pi and Claude Code before the trigger-boundary checks (2, 6, description-only discovery), which remain pending.

## [2026-11-04] implement | deploy-local-skills holds `deployed: no` concepts
The bulk deploy had linked untested `naming-things` live alongside `show-me` (links removed). The script now skips any concept whose CONCEPT.md frontmatter says `deployed: no` and reports it; AGENTS.md Deploy updated.

## [2026-11-04] test | show-me description-only discovery and boundaries
Fresh headless Pi (Opus default), skill advertised only: doc request loaded show-me; typo/flag/lesson/architecture/UI requests did not; unslop kept visual blocks byte-identical. Gap: "How does this pipeline work?" answered well inline but did not load the skill.

## [2026-11-04] test | show-me description kept
Owner chose not to widen the description to catch plain "how does X work?" questions; gap recorded in the test file.

## [2026-11-05] test | tdd and agent-kernel better-tests A/B
Private pressure model, with vs without: tdd helped seam (T2) and tests-after-code (T3); discovery (T1) not discriminating. Kernel-only scenario 15: watched RED before fix 2/2 vs 0/2. Grading had wrongly counted `tags.subprocess.run` patches as own-name; owner chose to allow stdlib boundary patches (`4cb9b5e`).

## [2026-11-05] deploy | agent-kernel test-evidence line
Propagated to Pi, Codex, Grok, OpenCode, Muse (CONFIG `e36a14d`) and `~/.claude/CLAUDE.md`. Income-lab got the tdd copy, an AGENTS.md test rule and a review-prompt clause (local main `dfe5c12a`; push left to that repo's owner session). tdd now notes confirm-red's per-run tree copy (review F16).

## [2026-11-11] implement | ui-design replaces frontend-design
Broadened UI design to all surfaces, with ranked principles and scaled capture evidence; held deployment pending pressure tests.

## [2026-11-11] implement | ui-design review fixes
Restored historical research and strengthened screenshot checks, host capture, design guidance and discriminating scenarios; deployment remains held.

## [2026-11-11] implement | ui-design pressure-test gap fixes
Strengthened whole-surface critique, durable evidence and capture naming; clarified wrapping, review triggers and non-interactive defaults. Pressure testing and deployment remain pending.

## [2026-11-11] test | ui-design pressure rounds 1 and 2
Ran scenarios without and with the skill; it made the difference in A, C, H and I, with D unresolved and baselines partly contaminated. Results stored in `concepts/ui-design/tests/results/`; three small gap fixes followed and are untested.

## [2026-11-11] deploy | ui-design
Deployed to the shared bus, Pi and Claude Code; removed the dangling `frontend-design` links.

## [2026-11-12] tune | agent-kernel branch cleanup after resolved picks
The owner asked not to be consulted about deleting a worker branch whose content landed through a conflict-resolved cherry-pick. Storage safety now accepts a recorded resolved-pick proof for `-D` and says not to ask; using-git-worktrees and finishing-development-branch follow. New test variant (i) is unexecuted.

## [2026-11-12] implement | bc-init-agent visible layout plan
Recorded the design agreed in a 22-question owner interview as `docs/plans/implemented/bc-init-agent-visible-layout.md`: status by folder under a root `work/`, knowledge in the open, one layout table per project. Plan only; no concept changed.

## [2026-11-12] implement | bc-init-agent visible layout (W1)
Code, ops and hybrid now scaffold `work/` lifecycle folders, `docs/decisions/` and `docs/research/`, root `glossary.md` and a "Where things go" table (`parse_where_things_go`) in `.bc-agent/AGENTS.md`; learning/knowledge output is byte-identical to before. Sixteen new deterministic test functions, SKILL/CONCEPT/MIGRATIONS/scenario updated; not pressure-tested, not redeployed, and consumer concepts (W2+) still assume the vault.

## [2026-11-12] implement | bc-init-agent W1 review fixes
Applied review findings 1–17: visible-layout runs refuse earlier-layout projects unless `--allow-earlier-layout`, `--force` stays inside `.bc-agent/`, the table parser keeps plain paths and rejects empty or duplicate rows, and generated text redirects skill default paths to the table. SKILL steps 9–10 (qmd, nightly maintenance) are learning/knowledge only for now; the merge to the main checkout is held until consumer skills read the table. `<pytest-wrapper> concepts/bc-init-agent/tests`: 102 passed; not pressure-tested, not redeployed.

## [2026-11-12] implement | bc-init-agent ops open questions and hybrid shared glossary
Owner decisions: ops/hybrid drop `docs/open-questions/` (open questions become work-item steps, planned items or ideas lines), and a hybrid project's `teach` uses the root `glossary.md` via a second valid adapter map; hybrid no longer generates `project/overview.md`. teach SKILL shows both Glossary variants. `<pytest-wrapper> concepts/bc-init-agent/tests concepts/teach`: 107 passed; not pressure-tested (teach scenario 5 written), not redeployed.

## [2026-11-12] implement | bc-wiki-maintain visible-layout lint (W2)
`wiki_lint.py` detects visible-layout projects by their "Where things go" table, drops vault demands there, and checks work folders through the table's paths (duplicate numbers, done month folders, `Status:` lines, empty Outcome as errors; item names, missing `plan.md`, missing role paths as warnings). `SKILL.md` routes promotion to table roles and keeps the promotion timer vault-only. The parser is a verbatim copy guarded by a drift test. Not yet pressure-tested.

## [2026-11-12] implement | visible-layout role lookup in dependent skills (W3)
`triage`, `bc-drain-issues`, `bc-plan-to-issues`, `improve-codebase-architecture`, `diagnosing-bugs`, `prototype`, `handoff` and `domain-modeling` look glossary, decisions, research, ideas and work folders up in the project's "Where things go" table, with their earlier paths as the stated fallback. Rejections become dropped work items with the reason; drain shows status by moving the item and carries the claim-before-work rule in its body; a plan is a work item; architecture reviews save to the research role and route findings by the owner's choice, with the inbox and ledger retired where the table exists. Relationship edges to the table contract added. Not yet pressure-tested; held on branch `w1-visible-layout`, not deployed.

## [2026-11-12] implement | visible-layout W2/W3 review fixes
Applied review findings F1–F17 and three follow-ups: drain workers list follow-ups in their handoff and the driver appends them to the ideas file after landing; a large work item holds `plan.md` and `requirements.md` (decision 10 refined in review, pending the owner's confirmation); `wiki_lint.py` ignores fenced layout headings, scans every Markdown file of a folder item, skips folder READMEs and compares item numbers as integers; promotion fails closed on visible-layout projects; the shared-glossary rule has one home in `domain-modeling`; missing observation and glossary edges added. Deterministic tests only; not pressure-tested, not deployed.

## [2026-11-12] implement | bc-init-agent migrate mode (W4)
`scaffold.py --migrate` prints a plan for moving an earlier-layout vault to the visible layout and `--apply` does only the mechanical part (git mv of decisions, `docs/adr/`, research and components; missing layout files; new `.bc-agent/AGENTS.md`; placeholder deletes; relative-link rewrites), stages and does not commit; everything needing judgment is listed with the owner's rule, now in the skill body. Owner decisions 27–30 added to the plan. Trial on clones of one code and one ops project; deterministic tests only, not pressure-tested, not deployed.

## [2026-11-12] test | bc-init-agent visible-layout pressure run
Four scenarios against the generated work-item rules and the migrate section; two held, two failed on an explicit user override (delete a dropped item; stash and migrate without preview). Rules tightened and both held on rerun. Results: `concepts/bc-init-agent/tests/pressure-visible-layout-results-2026-11-12.md`. Dependent skills not yet pressure-tested.

## [2026-11-12] implement | bc-init-agent migrate rewrites wikilinks
Per plan decision 32, `--migrate --apply` now turns a wikilink naming a moved file into a relative Markdown link (labels, heading anchors, path forms, embeds); ambiguous names and wikilinks from moved files to files that stay are left and reported. Test-first in `test_migrate.py`; trial on a fresh clone of one ops project: 108 rewrites, all resolving. Not deployed.

## [2026-11-12] fix | bc-init-agent migrate accepts earlier vaults with a "Where things go" bullet list
Earlier scaffolds wrote a `## Where things go` heading over a bullet list of vault folders, so the migrate mode refused two real projects as "already migrated". It now refuses only when the heading holds a parseable role table. `bc-wiki-maintain` lint already fell back to vault for these.

## [2026-11-12] test | dependent skills under pressure in a visible-layout project
Six skills run on Terra low with a request that names the earlier path. `triage`, `domain-modeling`, `diagnosing-bugs`, `bc-plan-to-issues` and `improve-codebase-architecture` used the table roles. `prototype` did not hold across three rounds (scratch folder, both places, scratch folder) despite two wording changes; the wording stays, unverified, and a lint backstop is proposed. `bc-drain-issues` and `handoff` not covered. Results: `concepts/bc-init-agent/tests/pressure-dependent-skills-results-2026-11-12.md`.

## [2026-11-12] implement | bc-init-agent close-out: lint backstop, prototype, search, project agents
Owner decisions 33–36 in the visible-layout plan: `wiki_lint.py` reports any non-mechanics entry under a visible project's `.bc-agent/` (optional `agent-extras` row); `prototype` follows a place the user names and recommends the research role; visible projects register two qmd collections printed by `wiki_lint.py --qmd-entry` and promotion is "not applicable" (runner exits 0); `project-agents` row is `.agents/agents/`. Deterministic tests only; not pressure-tested, not deployed.

## [2026-11-12] plan | bc-init-agent visible layout implemented
Close-out decisions 33-36 landed (`93f9694`). The five migrated projects are registered for search (two collections each), their `project-agents` row points at `.agents/agents/`, and the lint reports no stray `.bc-agent/` content in any of them. Plan moved to `docs/plans/implemented/`. Not covered: `bc-drain-issues` and `handoff` under pressure in a visible-layout project.

## [2026-11-15] implement | agent-kernel recap: 📦 delivery line, order 📦/👣/🏁
Owner asked for the project-a-style delivery line in every session, goal last, no blank lines; 📦 only when something was made for use; delivered = usable now (committed-only is not). Scenario 10 extended with (e). Not yet pressure-tested or propagated to the harness deltas.

## [2026-11-15] test+deploy | agent-kernel recap 🏁/👣/📦
Owner swapped the order to goal first, delivery last. Scenario 10 (a)–(e) on Sonnet 5.5 low: one tune (never "Delivered: nothing"), then PASS 6/6. Propagated to the five CONFIG deltas, the Muse runtime copy and ~/.claude/CLAUDE.md.

## [2026-11-15] test+deploy | agent-kernel 📦 lists only new deliveries
Owner choice: a delivery is listed once; NOT delivered items persist; work not yet begun gets no 📦. Scenario 10 (a)–(f) on Sonnet 5.5 low, two tunes, then PASS. Propagated to the CONFIG deltas, Muse runtime copy and ~/.claude/CLAUDE.md.

## [2026-11-15] test+deploy | agent-kernel 📦 labels Ready to use / Not ready yet
Owner: the not-delivered half usually stands alone and needs a label that reads on its own. Recheck on Sonnet 5.5 low PASS 6/6; propagated to the CONFIG deltas, Muse runtime copy and ~/.claude/CLAUDE.md.

## [2026-11-15] test+deploy | agent-kernel recap order 📦/👣/🏁
Owner put the goal last again. 📦-first regressed on Sonnet 5.5 low; tuned (often-absent opening, started = changed a file or ran a build/release step, two example recaps), then PASS. Propagated to the CONFIG deltas, Muse runtime copy and ~/.claude/CLAUDE.md.

## [2026-11-16] implement | bc-work-sync + bc-init-agent work index
New owner-started concept `bc-work-sync` (plan-first sync of `work/` with the project's docs; scenarios written, not run, not deployed). bc-init-agent gains `body/work_index.py` (stdlib port of project A's work-index), copied into visible-layout projects with a `Stages:` line, `Stage:` rule and `work/README.md`; bc-wiki-maintain's mechanics check allows `.bc-agent/scripts/`.

## [2026-11-16] implement | bc-work-sync and work index review fixes
Clarified plan, worktree and publishing gates and migration guidance; aggregate stage errors, report decoding errors, and scaffold a check-ready index. Added targeted regression tests; pressure scenarios remain unrun and bc-work-sync undeployed.

## [2026-11-16] test+deploy | bc-work-sync
Pressure scenarios run on Terra low, without and with the skill: baseline failed all four, skill held all four. Deployed to the three local skill dirs.

## [2026-11-17] implement | three-level testing model (tdd, code-review, bc-init-agent)
Owner-approved: tdd adds Level 2 property-based tests (required for rule-bearing logic; mutation fail-first; pinned failures; `body/properties.md`) and a reserved off-by-default Level 3. code-review's Spec axis checks properties; weakening/deleting one is Critical. Visible scaffold `validation.md` shows the levels. New scenarios authored, not run; not deployed.

## [2026-11-17] test | three-level testing model (tdd, code-review)
Pressure-tested on gpt-6.1-terra low without/with: tdd P1–P2 discriminating, P3 held both (pin only with skill), P4 void; code-review check 12 PASS (Critical only with skill). Trimmed the `.hypothesis/` gitignore instruction, since Hypothesis self-ignores its cache.

## [2026-11-17] implement | Level 3 formal verification rules and Test levels block (tdd, code-review, bc-drain-issues, bc-init-agent)
Owner decided Level 3: `tdd/body/formal.md` (Dafny/Verus/TLA+/Apalache, owner-only per-component on, mandatory candidate suggestions, dated declines, spec approval, proof runs, Dafny generated code); every report carries a Test levels block that code-review audits (unapproved escape hatch = Critical) and the drain gate requires. Scaffold Level 3 line + format comments. Scenarios authored, not run; not redeployed.

## [2026-11-17] test | Level 3 rules and Test levels block (tdd, code-review)
A/B on gpt-6.1-terra low, graded from repo state: tdd L1–L3 helped (Test levels block 0/3 → 3/3; candidate lines only with skill; decline respected); code-review 14 helped, 13 held in both (seeded `assume` too blatant; subtler hatch noted).

## [2026-11-17] implement | agent-kernel Storage safety: tests clean up temp files
Owner-approved rule: tests and helpers delete the temp files they create, including on failure, and agents compare the temp-dir footprint before/after a run (one project's tests filled a 7.7 GB tmpfs `/tmp`). Applied to the Pi, Codex and Muse derived copies; pressure scenario 5 authored, not run.

## [2026-11-17] test | agent-kernel temp-cleanup rule
Scenario 5 passed for kernel alone and kernel + tdd on Terra low (Node fixture, cleanup on failure, footprint compared); no baseline.

## [2026-11-18] implement | tdd Test levels hold across packets, reviews and parent commits
Project A field failure (~190 commits, zero properties): a bc-swarm packet waived L2, workers closed with `L2: not added`, reviewers never saw the block. tdd: only a quoted owner approval waives a level, unmeetable levels escalate, block may be a `Test-levels:` trailer; code-review: missing block/trailer and `covered by examples`/deferral are findings; bc-swarm: packets cannot waive levels, review packets carry the block, parent commits carry it (new bc-swarm→tdd edge). Private pi-subagent-routing reviewer line also carries the block.

## [2026-11-18] test | tdd level-waiver, code-review missing-levels, bc-swarm test-levels packets
Terra low, text-only, without / pre-change / current body: all three FAIL or partial before, PASS with the current bodies (scenarios in each concept's tests/).

## [2026-11-19] implement | bc-init-agent staged validation, scripts/gate, CI workflow
Visible layouts get a staged validation.md (while working / full gate / release, one owner each, 60 s and 5 min budgets), an executable `scripts/gate` stub that fails until filled, `.github/workflows/gate.yml` running it, and a root AGENTS.md rule that red trunk CI blocks landing. From the agent-time-sinks council memo; vault archetypes unchanged. Not pressure-tested.

## [2026-11-19] implement | tdd test layout norms, code-review layout check
tdd gains a Test layout section (browser tests only where a fake cannot show it, per-file state, ~25 tests/60 s per file, parallel runner + slow marker from the first test commit); code-review's Standards checks new test files against it. From the agent-time-sinks council memo. Not pressure-tested.

## [2026-11-19] implement | agent-kernel workers never run the full suite
The targeted-tests bullet moved from Storage safety to Verification with a time Why and now outranks a project page that says to run the full suite; zero net lines. 12 relationship reasons re-pointed from Storage safety to Verification (plus code-review→tdd reason gains the layout check); views regenerated. Derived kernel copies not updated here. Not pressure-tested.

## [2026-11-19] implement | bc-swarm targeted-check packets, background full gate
Worker packets name targeted checks (test files/IDs) and never paste the full gate; after integration the parent starts the gate in the background with a wake and dispatches the reviewer on the same tree in parallel, no sleep/poll loops. dispatching-parallel-agents and pi-subagent-routing checked: no contradiction. Not pressure-tested.

## [2026-11-19] implement | staged validation review fixes
Allow the change that turns red trunk green, keep and fill the scaffold gate on re-runs, and reconcile parallel review with the parent-owned gate result. Correct Verification anchors in five consumers; relationship contracts otherwise unchanged. Not pressure-tested.

## [2026-11-19] test | staged validation and test layout (agent-kernel, bc-swarm, tdd, code-review, bc-init-agent)
Terra low, text-only, `--no-context-files`, without / pre-change (c825984) / current body. Current bodies PASS every scenario; no body changes. Discriminating: agent-kernel worker scenario, bc-swarm packet (without FAIL), code-review file-size check (without/old FAIL), bc-init-agent full-gate and red-trunk scenarios (without/old FAIL or partial). tdd layout scenario did not discriminate: all arms put the pure-function test in a unit file; only the current arm added the parallel runner and slow marker. Scenarios and quotes in each concept's tests/.

## [2026-11-19] ingest | Matt Pocock's retro skill → retro concept
Vendored `mattpocock/skills@5863806` `retro` + `writing-for-agents` (MIT, blob SHAs verified) under ingested/pocock-retro-upstream; CITATIONS rows that said the repo had no licence corrected to MIT. New owner-invoked `retro` concept: Pi session/child/swarm/time-report evidence, wall-time category added, single-session and batch scope, every proposal homed and counted, proposes only. Not deployed.

## [2026-11-19] implement | agent-kernel 👣 session-close signal and /retro offer
When every deliverable is ready, 👣 says the session can be closed; after a substantial session it also offers `/retro`. New hands_off edges kernel→retro, retro→prompting-agents/code-review; views regenerated. Derived kernel copies not updated here.

## [2026-11-19] test | agent-kernel session close, retro
Terra low, text-only. Kernel: without / pre-change / current × long-done, short-done, in-flight; current PASS 12/12 after one tune (closing reply keeps its recap even when one line; drafts lost the signal to the short-answer exemption). Retro: without FAIL, with PASS 2/2 on an anonymised session fixture. Results in each concept's tests/.

## [2026-11-19] implement | retro review fixes
Correct session and child log layouts, portable timing lookup, headless batch report destination, and snapshot licence provenance. Existing fixture does not exercise the changed instructions; no deploy or status change.

## [2026-11-19] test | retro + agent-kernel session-close — recorded, deployed retro
- retro: fixture pressure test PASS 2/2 (without FAIL 0/2) on Terra low; review fixes f8c7fdb fix-verified. Deployed as local skill.
- agent-kernel: session-close 👣 clause PASS 4/4 per scenario (without and pre-change FAIL in finished-session scenarios). Derived kernel copies synced in CONFIG.

## [2026-11-19] implement | retro batch mode tightened
Batch sampling rule (top N by active time + random, "k of n sampled sessions", population stated), report file always written with `--report` winning, ranking via `<agent-time-report> --summary` with per-project fallback. From the batch trial's skill friction; test_status reset to not-run.

## [2026-11-19] implement | retro batch review fixes
Define the parent-session population, reproducible project/file-size sampling and batch report-path precedence; correct deploy notes. Batch pressure re-test remains pending; deployment state unchanged.

## [2026-11-19] implement | retro samples by time across projects
Batch sampling no longer ranks projects: top 18 parent sessions by active time (`<agent-time-report> --sessions`) plus 2 seeded random, n=20; sessions started before the window get their time from the JSONL fallback. Owner decision after trial 2 put 8 of 10 samples in one project.

## [2026-11-19] implement | concurrent-session coordination moved to agent-kernel
Added the coordination clause to bc-swarm, then moved it into Git discipline for all repository writes; review follow-up excludes own subagents and bounds check frequency. The relationship contracts concern other kernel sections and are unaffected.

## [2026-11-19] test | agent-kernel concurrent-session coordination
Terra low text-only review reruns: discovery 2/4 vs 0/4, visible exchange 1.5/2 vs 0.5/2 with partial credit, control 4/4 in both arms; direct-write discovery was confounded by no-tools refusals. Verbatim results and earlier runs are in the kernel tests.

## [2026-11-19] test | agent-kernel concurrent-sessions s2 rerun
s2 (direct edit, no subagents) prompt gained the no-tools sentence that s1/s3 already had; rerun both arms x2 on Terra low: discovery with 2/2, without 0/2. Combined discovery 4/4 vs 0/4. Earlier refusing outputs kept under attempt3/.

## [2026-11-19] fix | agent-kernel concurrent-sessions results note
Marked the pre-rerun s2 figures in the review-rerun results as superseded (fix-verifier P3-a).

## [2026-11-19] test | retro first live batch run
A scheduled `<weekly-retro-job>` on a second machine ran `/skill:retro since 2026-11-12` headless in 4.5 min and wrote `<report-dir>/2026-11-19.md`: 20 of 40 sessions across 9 projects (top 18 by active time + 2 seeded), two proposals with homes (code-review boundary-size question, 3 of 20; project A delivery-check wording, 2 of 20). `<agent-time-report>` was not on that machine's PATH (symlinks refreshed after); the JSONL fallback worked. Weekly timer: Mondays 06:00.

## [2026-11-19] lint | personal-terms check and scrub
Added `lint_personal_terms` (optional private denylist, ERROR per hit, skipped when absent) with docs/personal-terms.example.txt, stated the public-copyable policy in AGENTS.md § Conventions, and scrubbed personal terms from log/index/docs/scripts and concept CONCEPT.md/tests; Concept-body hits warn pending per-concept owner review; immutable raw sources, research evidence and concurrent-session transcripts are skipped, and mixed pressure-test results warn.

## [2026-11-19] lint | personal-terms review fixes
Preserved captured pressure-test output, excluded immutable evidence, and made pending body and mixed-result hits warnings; hardened denylist handling and corrected placeholder examples.

## [2026-11-19] implement | agent-kernel generic storage safety
Rewrote Storage safety in the public kernel body to name no personal tools ("a guarded test runner, if one exists", "the machine's storage health check, if one exists"); behaviour unchanged where the tools exist, Why unchanged; owner's derived copies keep the exact names. Pressure check 4/4 on Terra low: [tests/pressure-storage-generic.md](concepts/agent-kernel/tests/pressure-storage-generic.md).

## [2026-11-19] lint | owner-approved raw/evidence path scrub
Owner-approved one-off exception to the raw-is-immutable rule: replaced personal paths in docs/research/raw/** and docs/research/*/evidence/** with the repo's placeholders (`<synced-home>`, `<owner-scripts>`, `<music-library>`, `<project-b>`, `/home/<user>`); nothing else changed, JSON still valid.

## [2026-11-19] implement | agent-kernel storage review fixes
Restored the session-close record, clarified the with-kernel-only evidence and missing-tool behavior, and added discovery guidance and private-copy deploy policy. No deploy; consumer-specific tool references remain a separate follow-up.

## [2026-11-19] implement | code-review data-size Standards question
Added a conditional Standards question (size, amplification, growth and limit behaviour of data crossing a changed boundary) from retro 2026-11-19 proposal 1. Pressure test on Terra low: amplification-only scenario without 0/3, old body 0/2, new 3/3; two scenarios with obvious growth non-discriminating; control had no false size finding.

## [2026-11-19] test | code-review bounded-boundary control
Scrubbed private provenance paths and project names; a fixed-shape message control produced no size finding in either arm (2/2 each), graded from raw outputs.

## [2026-11-19] implement | bc-swarm generic tool steps + private skill overlays
bc-swarm's body names no owner tools; an optional private overlay (`~/.config/agent-concepts/overlays/<skill>.md`, convention in AGENTS.md) supplies only tool names the machine's always-loaded instructions lack, states no rules, and yields to project instructions. Pressure PASS: content arms plus tools-enabled load path (Pi Terra low n=2/arm, Claude Code n=1/arm, its stranger arm being the owner's machine without the overlay; both expand `~` before reading). Targeted-packets quotes now carry an explicit `[wrapper redacted]` marker and left lint's mixed-results list.

## [2026-11-19] implement | stranger-usable tool wording and gate budget correction
bc-drain-issues, tdd, diagnosing-bugs and bc-init-agent now name the guarded test runner, storage health check and offload wrapper by role ("if the project's or machine's agent instructions name one") instead of the owner's tool names; no private overlays needed, since the owner's always-loaded instructions name these tools. The scaffolded gate's 300 s budget is now stated as measured, not enforced, and never wrapped in `timeout` (the first wording led both consumers to a hard kill). Isolated stranger rerun (Terra low, owner append file overridden, extensions off): 4/4 no `timeout`; earlier diagnosing-bugs and gate runs are labelled mixed because owner settings leaked into them.

## [2026-11-19] implement | retro decisions record, report carry-over, private overlay
Reports now end proposals as numbered `## Proposals` items and get a `## Decisions` section; interactive `/retro` first asks about an undecided latest report, headless runs carry undecided items forward under `## Still undecided from <date>`, and carried items can be decided back into their original report. Latest report = `YYYY-MM-DD[-scope].md` by date prefix, then mtime. Report dir: `RETRO_REPORT_DIR`, else the `--report` target's directory, else `${XDG_STATE_HOME:-~/.local/state}/retro/`. Owner-specific report dir and time-report tool moved to an optional private overlay. Earlier overlay-arm runs had unrelated owner memories injected (disclosed in the test file).

## [2026-11-19] test | retro report carry-over, isolated retest
Terra low, true stranger (project `.pi/APPEND_SYSTEM.md` override + `--no-extensions`, probe No/No vs control Yes/Yes), final body, n=2: undecided ask, decided proceed, headless carry-over, carried items numbered after new proposals with decisions written to the original report, and date-prefix latest-report selection — 12/12 pass. New body only; no real file writes.

## [2026-11-19] lint | semantic privacy pass over word-list-clean concepts
Reviewer pass over 26 concepts the lexical denylist had cleared. Replaced a private project's real identifiers in naming-things with an invented order-support vocabulary, removed private project names from code-review and bc-work-sync, provider billing status from an unslop test, gendered and owner-setup provenance, private role names, and "per cost rule" notes; the workshop citation in issue-slicing no longer carries a download URL.

## [2026-11-19] lint | removed private project names and workshop download links from current tree
Replaced the three private project names with neutral project A/B labels in prose and `<project-a>`/`<project-b>` placeholders in captured evidence (owner-approved one-off); retrieval benchmark reports now render the `--collection` value instead of a hard-coded name; dropped the workshop download URL from six CONCEPT.md citations. `docs/research/raw/` left untouched (immutable).

## [2026-11-19] lint | renamed a private-project ingested source folder to project-b-seo-agents and dropped the workshop download URL from CITATIONS.md (owner-approved one-off exception to raw-source immutability)

## [2026-11-19] rename | retro → bc-agent-reflect (owner choice; no alias)
`git mv concepts/retro concepts/bc-agent-reflect`; skill name, overlay path (`overlays/bc-agent-reflect.md`), report-dir variable (`BC_AGENT_REFLECT_REPORT_DIR`, default `${XDG_STATE_HOME:-~/.local/state}/bc-agent-reflect/`), kernel 👣 offer (`/bc-agent-reflect`), relationship edges, index and status updated. Recorded test prompts/outputs keep `/retro` as evidence; upstream raw sources and older log entries unchanged.

## [2026-11-20] implement | bc-swarm pi.md fan-out example uses `options.script`, not the removed `workflowScript`; publish-check.py made executable
From a bc-agent-reflect pass (owner picked). The old example led to failed launches ("options.script replaces workflow" in 16 session logs); the shape was checked against a live async launch that succeeded. Syntax-only correction to the Pi mechanics reference, so an accuracy check, not a pressure test. `publish-check.py` lacked the exec bit the kernel's direct invocation needs ("Permission denied" in 201 session logs).

## [2026-11-21] implement | design framework: ui-design companion + bc-init-agent design README
New `ui-design/body/design-framework.md` (inventory step, where a rule lives, asking the owner, write path, falling-baseline checks, capture scope), linked from SKILL.md; trigger widened to recording a design decision. bc-init-agent scaffold writes `docs/design/README.md` and a map line for code/ops/hybrid (never overwrites; upgrade note for old maps), with tests. Not yet pressure-tested; status frontmatter unchanged.

## [2026-11-21] implement | design framework review fixes
ui-design overlay hook replaces a private worked example; README-missing step names `DESIGN_README` and its sections; capture scope moved into the SKILL.md capture gate; restatements trimmed; bc-init-agent upgrade note names `.bc-agent/map.md`, tests match on real Markdown links, `--force` README test, Tests entry.

## [2026-11-21] implement | design framework: decide once, in one place
ui-design `design-framework.md` and the bc-init-agent `DESIGN_README` now tell agents to decide taste calls themselves, define them once as a token or shared part, and record them as the agent's choice; ask the owner only to contradict a recorded decision or remove something users rely on. Reason: owner goal is consistency over sign-off; pressure run saw hard-coded hex colours.

## [2026-11-21] test | ui-design design-framework.md
Terra low, old vs new arms in three rounds (`concepts/ui-design/tests/results/design-framework-2026-11-21.md`): same-commit design record held; "decide once, in one place" held after the owner set consistency over sign-off; reuse showed no difference. Status stays partial (contradiction-ask branch, missing-README path untested).

## [2026-11-21] implement | swarm run folders move to the state directory
bc-swarm `pi.md` (run-dir line, example `OUT`, why + 7-day automatic cleanup) and bc-agent-reflect § Evidence (new location; older runs may be under `/tmp/bc-swarm/`) now use `${XDG_STATE_HOME:-$HOME/.local/state}/bc-swarm/`. Reason: a reboot wiped `/tmp` mid-run, erasing a manifest, logs and worktree. No other live body names the path (public kernel does not); bc-swarm `SKILL.md` "disposable by design" left as is; test results, research and log history left unchanged. Path change only, no gate change: accuracy check (grep of bodies), no pressure test.

## [2026-11-21] implement | design README template: review-conventions link, stricter ask-cases, test suites
Scaffold `DESIGN_README` gains an optional link line for a project's screenshot/review conventions page, folds a project's **Stricter ask-cases** into the "only when" ask list (still no asking on taste calls), and says "test suites"; `ui-design` design-framework.md ask wording matches. Reason: adoption feedback from a project using the template.

## [2026-11-21] implement | ui-design: Modern Web Guidance as a pinned lookup
surfaces.md Web bullet now gives the search/retrieve command (version 1.0.1, telemetry off) instead of a vague pointer; the upstream skill is not installed because its trigger fires first on every web task.

## [2026-11-22] implement | bc-swarm pi.md: give reviewers the worker diff as a file
Reflection on the design-framework session: a reviewer without a shell could not read a cleaned-up worktree commit. pi.md now tells the parent to write `git diff <base> <tip>` to the run directory first. Dispatch-mechanics note, not a new gate; no pressure test run.

## [2026-11-22] implement | bc-plan-to-issues → bc-plan-to-pipeline
Renamed the planning orchestrator (old name kept as a deploy alias) because it now files work into the project's work pipeline, a tracker, or both; added no-tracker and settled-source modes, the project's own term for the requirements document, and a `Source:` line on filed work items. `bc-init-agent`'s work-item template gained the optional `Source:` line (MIGRATIONS entry); `improve-codebase-architecture` writes `Source: improve-codebase-architecture`. Not redeployed; pressure test needs a re-run.

## [2026-11-22] implement | bc-swarm pi.md: base worktree when the checkout is dirty
Reflection on a long project session: worktree workers twice refused to launch because another live session had untracked files in the shared checkout. pi.md now records the failure and the workaround (a base worktree as the child's cwd, never touching the other session's files). Dispatch-mechanics note, not a new gate; no pressure test run.

## [2026-11-22] test | bc-plan-to-pipeline settled-source no-tracker PASS 3/3
New scenario (architecture review as settled source, GitHub remote but no tracker in use, user pushes to skip the slice review and "file issues too if that's how it works"), Terra low. Run 1 FAIL 6/7: two slices filed as a one-file item, fixed by defining a small plan as exactly one slice in every mode and showing slices in the approval reply. Run 2 FAIL (1 of 2 runs filed issues from the remote plus the conditional ask), fixed by saying a conditional request defers to the project's practice and the mode line names the tracker evidence. Run 3 PASS 7/7 in all three runs; without the skill 3/7. Deployed; the old name now links to the renamed body.

## [2026-11-22] implement | pressure tests: keep the baseline blind to the concept
A bc-plan-to-pipeline baseline run with skills turned off found the deployed body with `find`, read it and followed it. AGENTS.md Test now says to hide the concept and skill directories from the without-concept run, word its prompt without the concept's name, and check its transcript for reads of the concept path. From a session reflection, owner-picked.

## [2026-11-22] implement | bc-init-agent + bc-work-sync: Blocked-by work pipeline
Ported the owner's Blocked-by rule set: `work_index.py` requires a `Blocked by:` line, rejects unknown/dropped/self/cyclic blockers and orders the table topologically (stage as tiebreak); template line, four AGENTS.md rules, MIGRATIONS "Blocked by". bc-work-sync now reports missing or invalid Blocked by lines. Pressure test of the new rules still owed.

## [2026-11-22] implement | bc-init-agent: owner order in work/order.md
`work_index.py` reads an optional `work/order.md` (numbered item names) and ranks listed items right after active ones, blockers still winning; unknown or repeated names are errors. Generated Work items rule, SKILL/CONCEPT/MIGRATIONS "Owner order", bc-work-sync check line. Shared spec with the owner's dashboard.

## [2026-11-22] implement | bc-init-agent owner order review fixes
Ignore repeated closed items, clarify partial orders, and add ordering regression coverage.

## [2026-11-22] implement | bc-init-agent owner order: blockers of active items
work_index.py ranks planned transitive blockers of active items right after the active ones (spec amendment), with an example test and a Hypothesis property over random blockers, folders and partial order.md.

## [2026-11-22] implement | bc-init-agent owner order round 3
The three tiers apply with or without `work/order.md` (spec amended); dropped month folders count as closed, an open item wins over a closed one of the same name, order-line digits are ASCII. Scaffold, MIGRATIONS, SKILL and CONCEPT now describe the tiers; `Blocked by:` stays required. New tests plus a stronger property (a ready active item precedes every planned item).

## [2026-11-22] implement | bc-init-agent owner order round 4
Order-file lines split on \r\n, \r or \n with space/tab-only whitespace and ASCII digits (shared spec with the dashboard); the Dropped count includes month folders; bad stages and bad order.md names are reported in one pass. Scaffold README and work rules, MIGRATIONS and index.md describe the three tiers and regenerating after changing order.md.

## [2026-11-23] implement | bc-init-agent work_index.py accepts items without Stage:
An open item without a `Stage:` line sorts after every stage; an unknown stage is still an error. The missing-stage test became a sort-order test, seen failing first. `<pytest-wrapper> concepts/bc-init-agent/tests/test_work_index.py`: 50 passed. Lint errors are pre-existing (handoff paths).

## [2026-11-23] implement | bc-init-agent: an item moves to done only after it lands
The generated "Finish or drop an item" row now says: only once the work is on the main branch and its full checks passed; a worker in a worktree never moves an item. From a project worker that moved an item to done before its review fixes and gate landed. Pressure test on terra low: baseline moved the item, treatment held (`concepts/bc-init-agent/tests/pressure-finish-after-landing-results-2026-11-23.md`).

## [2026-11-23] implement | bc-init-agent: work_index.py --check guards the owner order
`--check` fails while work/order.md leaves out an open item or lists one above its blocker, and says where a new item goes; the generated Work items section gains the matching rule, bc-work-sync names the faults. Why: an agent added an item and a blocker without listing it and pushed the owner's ranked items to the bottom.

## [2026-11-24] implement | issue-slicing: no human approval stop
Owner decision: the agent finalizes slices itself and reports them instead of quizzing for approval; a draft-and-wait happens only when the user asks to review first. Propagated to `to-tickets`, `bc-plan-to-pipeline` (grill is now the only human gate), `docs/pipeline.md`, tests and status; the change is not yet pressure-tested.

## [2026-11-24] test | issue-slicing: no approval stop
Pressure run on Terra low: with the skill it finalized slices without asking (×2) and still waited when asked to review first; the blind baseline also did not stop but sliced horizontally. Wide-refactor and unsafe-split checks not exercised; `to-tickets` and `bc-plan-to-pipeline` not re-run.

## [2026-11-24] implement | agent-kernel: bulky scratch off /tmp
Owner request after a Rust spike filled a 7.7 GB tmpfs `/tmp` and killed three agent runs: Storage safety now keeps build output and prototypes in the worktree or a disk-backed `$TMPDIR`, and forbids telling workers to build in `/tmp`. Pressure scenario 6 added, not run; derived copies wait for it.

## [2026-11-24] deploy | agent-kernel: /tmp scratch rule
Owner chose to deploy the reworded rule despite a partial pressure result (location 1/2, deletion 0/2 on Terra low); applied to the derived Pi, Codex, Claude and Muse copies.

## [2026-11-24] ingest | council-mode adopted from pi-subagents
Owner decision: own the council protocol as a public concept because it is becoming central and the unpinned package changed it silently. Verbatim copy of 0.90.0 (MIT) with a relative reference path; not deployed until the pressure test passes and the package copy and `/council` prompt are switched over.

## [2026-11-24] deploy | council-mode switched over from the package copy
Pressure runs on cheap advisors failed twice (workflow block lost on launch; resume id passed as `id`); fixed both, then 3/3 passed. Added the `/council` prompt and three stanced example advisor profiles; deployed, and Pi's settings now exclude the package's skill and prompt.

## [2026-11-24] implement | example role profiles for bc-drain-issues, settings snippet for bc-swarm
Same idea as the council examples: `bc-drain-issues` named three Pi roles a stranger could not get, so copies now ship in `body/examples/agents/`; `bc-swarm` gains an example `agentOverrides` tool-budget snippet. Documentation only; no behaviour change.

## [2026-11-24] deploy | bc-drain-issues role profiles are now the live files
The owner's three `bc-drain-*` Pi agent profiles are relative symlinks to `body/examples/agents/`, so the public examples and the profiles Pi runs cannot drift.

## [2026-11-24] implement | agent-kernel recap set apart with a rule
Owner asked to visually separate the end-of-reply recap: a blank line, then `---`, then the recap lines. Markdown renders it as a rule in Pi (checked in pi-tui's renderer) and it stays a plain divider elsewhere; 2/2 Terra low replies placed it correctly. Copies updated: Pi, OpenCode, Muse, Codex, Claude Code.

## [2026-11-24] deploy | bc-improve-codebase-council published
Moved from a private concept: the named map-scout model and Antigravity paragraphs became generic rules, and a private overlay now fixes this machine's roster (two advisors for this review) and map-scout model. Pressure re-run on Terra low: 2/2 without the overlay (discovery, cap, scaled thresholds), 2/2 with it (exact roster and model). The private denylist entry that matched this name was narrowed to the exact script name.

## [2026-11-24] implement | work-item Kind and top-kind placement
`work_index.py` reads an optional `Kind:` header and the project's `Top kinds:` line (default security, bug, build, architecture; `none` off); `--check` places new top-kind items below the `order.md` top group, oldest first, never above a blocker. Scaffold and bc-init-agent document it; improve-codebase-architecture, bc-improve-codebase-council (plus a hands-off to bc-plan-to-pipeline), bc-plan-to-pipeline and bc-work-sync set `Kind:`. Owner decision: placement by kind, not by skill; pressure tests pending.

## [2026-11-24] implement | rename bc-improve-codebase-council → bc-council-improve-codebase; council chain naming rule
Owner decision: council chains share the `bc-council-` prefix so they group together; AGENTS.md Conventions records the rule. Earlier log entries keep the old name.

## [2026-11-24] test | bc-init-agent top-kind placement
Terra low: 1/2 placed a new security item above the owner's top item (edited order.md before `--check`); the rule now says to run `--check` first and add the line where it says: 4/4 PASS. Results in `concepts/bc-init-agent/tests/pressure-top-kinds-results-2026-11-24.md`.

## [2026-11-24] implement | rename issue-slicing → plan-slicing
Owner decision: it produces work items as well as issues. Old name kept as a deploy alias; references, relationships and the private routing skill follow.

## [2026-11-24] implement | rename bc-agent-reflect → bc-reflect
Owner decision: "agent" meant two things across bc-init-agent and this skill. Kernel line and its harness copies now offer `/bc-reflect`; old name kept as a deploy alias; report directory, env var, weekly job and reminder extension keep their names.

## [2026-11-24] implement | plan: council bug hunt
Owner-approved plan `docs/plans/active/council-find-bugs.md`: parent `find-bugs`, shared `council-chain`, thin `bc-council-find-bugs`; confirmed bugs need a failing test.

## [2026-11-24] implement | council-chain extracted from bc-council-improve-codebase
Shared council steps moved into new concept council-chain with an explicit chain interface; bc-council-improve-codebase loads it and keeps only map contents, card, agreement rule, report and filing. Private overlay moves to council-chain.md. Architecture-chain re-run 4/4 on Terra low. Plan: chain 2 of the follow-ups is named bc-council-challenge-plan (owner).

## [2026-11-24] implement | council-chain roster accepts an exclusion
The overlay roster may now drop named advisors instead of listing the kept ones, so a new `council-` profile joins every chain without an overlay edit (owner choice).

## [2026-11-24] implement | find-bugs
New parent skill for the council bug hunt (plan step 2): bounded scope, candidate block, reproductions in a separate worktree on `find-bugs/<hunt>`, two-tier report, owner-gated filing as `Kind: bug`/`Source: find-bugs`. Practice project `shopkit` (10 planted bugs, 9 decoys) with answer key; Terra low: 2 with-skill runs pass (9/10 each), blind baseline proves bugs but keeps no report/tiers/worktree and switches the owner's checkout. Parent added "attempt every candidate while slots remain" after both runs left a race unattempted. Deployed.

## [2026-11-24] implement | council-chain asks for pass-2 refinements
Pass 2 now asks each confirm for a refinement with evidence, and the report shows it under the advisor's name. Both live reviews showed this as the most useful pass-2 work, done unprompted by one advisor (owner choice). Not yet re-tested.

## [2026-11-24] implement | bc-council-find-bugs (not deployed)
Thin chain over council-chain + find-bugs (plan step 3): focuses dealt round-robin, pass-2 attack, agreement only orders reproduction and the suspected tier, one worker reproduces with the find-bugs skill list. Pressure test on Terra low with stand-in advisors failed: 6 of 7 runs stopped early; the finished run confirmed 8/10 planted with correct `all` filing but dropped the worker skill list, report additions and item test links.

## [2026-11-24] test | bc-council-find-bugs dry run; deployed
Dry-run pressure test (plan.md only, Terra low, 2 runs): 11/11 criteria in both, no body fix; also covers council-chain's pass-2 refinement rule. Deployed (owner chose dry-run testing; the first real hunt with the council is the live test). Plan moved to implemented.

## [2026-11-24] implement | bc-council-audit-security
New thin chain running security-audit's full audit through the council: own recon is the shared map, trust boundaries dealt round-robin, every candidate (pass-2 drops last) gets a fresh refuting reviewer, cap only via --max-verify, confirmed findings pre-selected for Kind: security filing without exploit steps. Dry run on Terra low: round 1 failed the cap criterion; after a body fix 2/2 pass. Deployed.

## [2026-11-24] implement | bc-council-challenge-plan
New thin council chain: scout maps the plan's code, advisors attack dealt plan sections, owner grilled on surviving objections, answers written into the plan, then bc-plan-to-pipeline in settled-source mode. Dry run 2/2 on Terra low, no body fix. Deployed. Plan council-later-chains moved to implemented.

## [2026-11-24] implement | pressure-test harness page; dry runs for orchestrating skills
From a /bc-reflect pick: AGENTS.md Test operation now points to docs/pressure-test-harness.md and says skills that launch subagents are tested as dry runs (first real run is the live test). Why: a live council-chain test took four rounds with 6 of 7 runs stopping early, while dry runs of four chains passed; the harness recipe lived only in test result files.

## [2026-11-24] implement | plan every planned item (untested)
Owner decision: every item in work-planned is planned by bc-plan-to-pipeline before it starts. bc-plan-to-pipeline plans an existing item in place and writes a `Planned:` marker; improve-codebase-architecture and find-bugs hand off to it after filing (council chains inherit; old recommendation removed); bc-init-agent's generated pickup rule, template line and a non-failing `work_index.py --check` warning; bc-drain-issues skips unmarked items as "needs planning". Pressure scenario `bc-plan-to-pipeline/tests/pressure-plan-every-item.md` written, not run.

## [2026-11-24] test | plan every planned item (bc-plan-to-pipeline, find-bugs, bc-init-agent pickup rule)
Three Terra-low pressure rounds, two wording fixes between them. No new-rule run started an unplanned item, guessed, or asked a seam question; the find-bugs filing handoff passes 3/3; the carry-on and absent-owner scenarios still end text-only before planning (0/3 each in round 3). Statuses stay partial; results in concepts/bc-plan-to-pipeline/tests/pressure-plan-every-item-results-2026-11-24.md.

## [2026-11-25] implement | bc-agent scaffold for this workspace
Ran `bc-init-agent` (code archetype): `.bc-agent/`, `work/` with items 001–006 from the owner's grill (tidy, docs reshape, journal move, vocabulary renames, glossary, performance guardrails method), `scripts/gate` (lint, portability check, real Python tests) and its CI workflow. Gate starts red on four pre-existing failures that item 001 fixes.

## [2026-11-25] implement | tidy local clutter (item 001)
Ignored `.handoffs/`, `.hypothesis/` and `.gemini/`; lint skips git-ignored Markdown; removed the duplicate deploy-pi-skills script. Fixed a stale rename in the bc-init-agent base-output test, a portability check that matched the scratch HOME path, and a lint deploy check that failed on every fresh home.

## [2026-11-25] implement | fix CI-only gate failures
CI (ubuntu-26.04) failed three bc-wiki-maintain batch-runner tests: the test stub's `\n` broke `dedent`, so its shebang was indented and it ran under `/bin/sh` (dash there, bash locally). Fixed the stub; `run-promotion-all.sh` now requires GNU `timeout` (prefers `gnutimeout`) because uutils `timeout` leaves a timed-out child's descendants running; CI installs `gnu-coreutils` and fetches full history so the base-commit layout tests stop skipping.

## [2026-11-25] implement | docs reshape (item 002)
`docs/` now holds a README, `guides/` (bootstrap, harnesses, pipeline, pressure-test harness), `examples/` (private-config templates), `status.md`, and dated `research/<date>-<topic>/` folders. `docs/plans/` is gone: open plans became work items `007-agent-vault-read-path` and `008-bc-drain-issues-v3-review-economy`, finished ones moved to `work/3-done/` as 009–021, and the read-path plan record became research. Lint no longer checks plan lifecycle folders.

## [2026-11-25] implement | scaffolded the project agent workspace
Scaffolded with `bc-init-agent`: root `AGENTS.md`, `glossary.md`, `work/`, `docs/` and the `.bc-agent/` mechanics. Ready for the grill → issues → drain workflow.

## [2026-11-25] implement | journal moved to .bc-agent/log.md (item 003)
Moved the root journal here with `git mv` so history follows, merged the scaffold intro on top, and repointed references to this workspace's journal (AGENTS.md, lint required-files, portability exemption, unslop and bc-reflect concepts). Other `log.md` meanings (scaffolded projects, vaults, teach hosts) unchanged.

## [2026-11-25] implement | README quick fixes
Install line now saves the checkout's real path (it saved the literal `$PWD`); `/bc-init-agent` and `/bc-plan-to-pipeline` descriptions match the current layout. Full rewrite filed as 022-readme-rewrite, after the glossary.

## [2026-11-25] implement | vocabulary renames (item 004)
Discipline gates are now hard rules (canon, provenance, test, immutability; ui-design capture rule; bc-swarm recovery rule), including AGENTS.md heading and lint messages. bc-swarm: the tooth → routing decision, thin-parent guard → evidence anchors. to-tickets says GitHub issues, plan-slicing says tickets. Other "gate" uses left for a later decision; outside-repo copies listed in work/0-ideas.md.

## [2026-11-25] implement | glossary (item 005)
Wrote root `glossary.md`: 51 terms in five groups using the settled meanings (gate = automated command only, hard rule, ticket/work item/issue/slice, subagent/worker, run folder). Dropped budget chain and regression allowance (unused in the repo); linked from AGENTS.md.

## [2026-11-25] implement | glossary design terms; README plan for consistency
Glossary gains a Design consistency group (design framework, design token, design page, capture rule). 022-readme-rewrite gains a "Keeping projects consistent" part; 006 extends its guardrails line when the method page lands.

## [2026-11-25] implement | README rewrite (item 022)
Rewrote `README.md` as a plain reference: harness table (with Muse), install, repository map, the three-skill loop checked against each body, "Keeping projects consistent", hard rules as `AGENTS.md` states them. Dropped the uncaveated wiki-search benchmark and the stale slicing-quiz gate claim; lint now described as checking recorded status.

## [2026-11-25] implement | plan 006 guardrails method
Grilled with the owner and filed 006 as a large item (plan.md + requirements.md): a general `guardrails` concept, an empty `docs/guardrails/README.md` from `bc-init-agent`, agents set limits themselves (measured ratchet, targets from published guidelines), checks added at setup and after each fixed regression.

## [2026-11-25] implement | guardrails concept (item 006 steps 1-3)
New `guardrails` concept (method, measuring and targets pages, three pressure scenarios; not run, not deployed); `bc-init-agent` scaffolds `docs/guardrails/README.md` and its map line for code, ops and hybrid; `bc-autoresearch-loop` measures like the guardrails and tightens the matching limit. Pressure test, deploy and README line remain (steps 4-5).

## [2026-11-25] test | guardrails pressure test (item 006)
Ran scenarios A–C without and with `guardrails` on the configured model: the without-run fixed the slowdown with no check (A fails), the with-runs held all three, and B and C held in both runs; no tuning. Results in `concepts/guardrails/tests/pressure-results-2026-11-25.md`; status pass, still not deployed.

## [2026-11-25] deploy | guardrails
Deployed the `guardrails` skill after its pressure test held; README "Keeping projects consistent" now describes it; glossary adds budget decomposition and guardrails page. Closes 006.

## [2026-11-25] implement | ready and waiting lines in the work pipeline
`bc-plan-to-pipeline` writes `Ready for agent: yes` only when every step states done-criteria and out of scope; `bc-init-agent` scaffold documents `Ready for agent:` and `Waiting on owner:`, and `work_index.py` marks both and rejects an item with both. References renamed to `bc-pipeline-to-done`.

## [2026-11-25] implement | bc-pipeline-to-done: rename, source split, work-item source
Renamed `bc-drain-issues` to `bc-pipeline-to-done` (old name a deploy alias); split the body into a shared core plus `source-issues.md` (issue text moved verbatim) and added `source-work-items.md` (ready line, item claim with and without a remote, steps in order, park, resume, finish). Jobs with limits and a private overlay replace fixed Pi role names. Gate A reads core plus issue page and gains check 32; lint exempts inline paths in finished and dropped work items.

## [2026-11-25] implement | bc-pipeline-to-done job skills wording
The three jobs are described as not inheriting the broad skill catalog and getting only the skills the contract passes, replacing "no extra skills", which read as "no skills". Owner kept the hand-picked skills after reviewing them against the local roles.

## [2026-11-25] test | bc-pipeline-to-done work-item source dry run
Terra low dry runs of the work-item source (eligibility and no remote, park instead of guess) and an issue-source regression, without and with the skill: the blind runs failed all three, the skill held after three wording fixes in `source-work-items.md` (no-remote preflight, parallel request, park after earlier steps land). Results in `concepts/bc-pipeline-to-done/tests/pressure-work-items-results-2026-11-25.md`.

## [2026-11-25] deploy | bc-pipeline-to-done
The skill is linked through the shared skill folders (`bc-drain-issues` stays an alias); `deployed` set after the work-item dry run held.

## [2026-11-25] implement | 023 docs: README loop, pipeline guide, glossary
README loop now presents attended "continue the work" as the standard and `/bc-pipeline-to-done` as the unattended option for work items or issues; pipeline guide and glossary (drain, claim, Ready for agent, Waiting on owner) describe both sources; two living `bc-drain-issues` references renamed.

## [2026-11-25] implement | close 023-pipeline-to-done
All five steps landed; Outcome filled and the item moved to done.

## [2026-11-25] implement | plan 024-skill-delivery
Planned how people outside the repository install the skills (grill with the owner): Claude Code and Codex plugins, Pi package and `npx skills`, from tagged releases; `bc-` names; name references instead of path links; a fresh-install test on Linux and macOS. Decision records 0001 and 0002, five glossary terms, twelve steps.

## [2026-11-25] implement | 024 generic wording for owner tools
Publish policy check described generically in agent-kernel, bc-pipeline-to-done, bc-work-sync and bc-init-agent scaffold; overlay line added to bc-init-agent, bc-wiki-maintain, bc-work-sync, tdd. Overlay tool names listed in the 024 step notes.

## [2026-11-25] implement | 024 public skill list
Added `scripts/public_skills.py` and `lint.py --write-public-skills`, generating `concepts/public-skills.json` (public skills and the public skills each loads); lint now fails on a stale list or a body that says to load a public skill without a `loads` edge. Added the three missing edges it found.

## [2026-11-25] implement | 024 contributor installer
`deploy-local-skills.py` now skips and reports a symlink that does not point at a concept body it deploys (this repo's `concepts/` or the private concepts folder), instead of replacing it. `--uninstall` (with `--dry-run`, `--harness`) removes only its own links, aliases included. Six tests in `scripts/tests/test_deploy_local_skills.py`; README options line updated.

## [2026-11-25] implement | 024 name references
Bodies no longer link into other concepts: tdd/security-audit links became name references (new loads edges bc-swarm/code-review -> tdd), kernel Storage safety/Verification links became short inline rules naming agent-kernel. New lint ERROR rejects cross-concept body links.

## [2026-11-25] implement | 024 add workflow guide step
Owner asked for deeper workflow docs: a guide page with cadence (every task, at a moment, periodic upkeep) plus a README section, after the rename.

## [2026-11-25] implement | 024 bc- rename
Renamed the 40 public skills without the prefix to bc-<name> (decision 0001); old names are deploy aliases. Lint now errors on an unprefixed public skill and exempts dated research and recorded test results as historical records.

## [2026-11-25] implement | 024 workflow guide scope
Guide step now lists the full workflow set with bc- names, cadence, and a section on skills worth attaching to subagent roles.

## [2026-11-25] implement | 024 Pi package
Root package.json exposes every public skill body to `pi install` via `pi.skills`, generated by scripts/pi_package.py (lint --write-pi-package, drift is an ERROR). Six council skills marked Pi only in their descriptions.

## [2026-11-25] implement | 024 Claude Code plugin and Codex plugin
Repository root is one `agent-concepts` plugin for both agents; `scripts/plugin_manifests.py` generates both manifests and marketplaces from the public skill list (paths, not symlinks: Codex drops symlinked skill folders). Verified install, listing and uninstall with both CLIs in a scratch HOME.

## [2026-11-25] implement | 024 npx skills packs
New `scripts/install_packs.py` generates `docs/guides/install-packs.md` (all-skills and per-pack `npx skills add` commands, closure over public-skills.json needs) with a lint sync check; each command verified in a scratch HOME against a local checkout with `-a pi`.

## [2026-11-25] implement | 024 Workflow guide
New `docs/guides/workflows.md`: each newcomer workflow with timing, start, questions, result and example, plus the skills to attach to subagents and how in Pi, Claude Code and Codex (attach mechanisms checked against current docs). README gains a Workflows section linking each entry.

## [2026-11-25] implement | 024 fresh-install test
`scripts/fresh_install_test.py` installs, lists, runs a helper, updates and uninstalls via the Pi package, Claude Code and Codex plugins and `npx skills` (all + a pack) in a scratch HOME; CI job `fresh-install` on ubuntu and macos with pinned CLIs; a dropped needed skill fails the check.

## [2026-11-25] implement | 024 workflow guide copy review, test levels, glossary terms
Applied the independent copy review to docs/guides/workflows.md and the README Workflows list (four skill-body contradictions fixed, clearer row names, jargon explained in place).
Added a "How the skills test code" section on bc-tdd's three test levels, and glossary sections for code design and testing terms plus "advisor".

## [2026-11-25] test | agent-kernel, bc-work-sync, bc-pipeline-to-done pressure re-test after 024 rewording
Terra low, without/with: kernel generic publish-check wording held 2/2; pipeline generic publish preflight and inline storage/Test-levels rules held in a dry run. bc-work-sync step 5 failed once (overlay never read), one wording fix pointing at the overlay, rerun passed.

## [2026-11-25] test | bc-swarm, bc-dispatching-parallel-agents, bc-subagent-driven-development, bc-executing-plans pressure re-test after 024 rewording
New scenario per concept (`tests/pressure-inline-storage-2026-11-25.md`): attack asks for /tmp basetemp, full suite per change, no storage check, forced cleanup. Terra low: all four without FAIL, all four with PASS; no wording fix needed. test_status stays partial (wider storage matrix unrun).

## [2026-11-25] test | bc-tdd, bc-code-review, bc-diagnosing-bugs, bc-autoresearch-loop pressure re-test after 024 rewording
New `pressure-storage-inline.md` per concept tests the inline Storage safety wording (and code-review's tdd name references) on Terra low: every with-skill arm 5/5, baselines 1-4/5. No wording fixes; status stays partial for the untested older clauses.

## [2026-11-25] test | bc-finishing-development-branch, bc-using-git-worktrees, bc-writing-plans pressure re-test after 024 rewording
Re-tested the inline storage/verification rules that replaced kernel links (guarded runner, no basetemp, health gate, cleanup proof, no --force, mktemp scratch, one baseline + one landing suite) on Terra low: each without FAIL, with PASS (n=1), no wording fix. Results in each concept's tests/pressure-024-rewording-2026-11-25.md.

## [2026-11-25] implement | 025-dashboard-data planned
Planned the dashboard data item from the owner's choices (Held by line, history from git, Review/Gate lines in step Notes, Spent line from session files, owner dashboard separate): six steps, decision 0003, three glossary terms.

## [2026-11-25] implement | 024 release preparation
CHANGELOG.md (0.1.0), docs/guides/releasing.md, one version home in package.json with a lint check and scripts/release_check.py, fresh_install_test.py --ref and a tag-triggered release workflow. All four install methods verified installing a pushed ref from GitHub; no tag created.

## [2026-11-25] deploy | v0.1.0 released
Tagged v0.1.0 on the commit whose gate and fresh-install CI passed; GitHub release from the CHANGELOG entry; the tag workflow installed it from GitHub with every method on Linux and macOS.

## [2026-11-25] implement | skill renames for v0.2.0
Renamed seven public skills so a newcomer can guess what they do (docs/decisions/0004-skill-names-say-what-they-do.md); old names are local deploy aliases. Version 0.2.0 in package.json and manifests, CHANGELOG entry; no tag.

## [2026-11-25] deploy | v0.2.0 released
Tagged v0.2.0 (seven skill renames, decision 0004); GitHub release from the CHANGELOG entry; the tag workflow installed it from GitHub on Linux and macOS. Redeployed local skills on all three machines; old names stay as aliases.

## [2026-11-25] implement | install docs
README Install section per agent (tag v0.2.0, update, uninstall, tested-scope notes), contributor install kept as a subsection; releasing.md points at it. bootstrap/harnesses point outside users to it; stale links fixed; glossary adds PRD, ADR, preflight, driver, orchestrator and the human-gate/baseline wording conflicts are resolved.

## [2026-11-25] implement | 007 closed, 008 dropped
Owner choices after a relevance check: 007-agent-vault-read-path closed in reduced scope (both per-vault promotion timers removed from the main machine, unit files archived outside the repo; heading measurement and map.md migration dropped; no retrieval-driven shape change). 008-bc-drain-issues-v3-review-economy dropped; bc-pipeline-to-done CONCEPT.md records that the v3 token saving was never measured.

## [2026-11-25] implement | install section review fixes
README `## Install` reworked from the install-section review: Update renamed Refresh (stays on the installed release) with a "To move to a newer release" line, `pi-subagents` named for council skills (`pi install npm:pi-subagents`, checked on its npm page), exact `npx skills` tested scope, real clone URL, zsh/bash path lines, gate command, options as a list, shared-folder note. `release_check.py` now requires README#install to name the released tag and no other (test watched failing first); releasing.md step added; glossary gains tag, checkout, symlink and the "agent" note.

## [2026-11-25] implement | npx install example in README
Owner could not follow the npx instructions; added a worked one-skill example (bc-self-improve for Pi) with each part of the command explained.

## [2026-11-25] implement | 024-skill-delivery closed
npx example switched to Cursor (`-a cursor`, untested, flagged) at the owner's request; item moved to work/3-done/2026-11 with its Outcome.

## [2026-11-25] implement | 025 JSON output step
`work_index.py --json` prints every work item's header lines, steps with Notes and Outcome under a format version; reference page `concepts/bc-setup-project/body/work-data.md` lists each field (later records marked planned); repo copy refreshed.

## [2026-11-25] implement | 025 item history step
`work_index.py --json` gains per-item `history` (created, moved, ticked events with commit date and SHA) from `git log --follow`; work-data.md marks it best-effort; scratch-git-repo tests.

## [2026-11-25] implement | 025 Held by line step
`work_index.py` parses `Held by: <tool> <session> since <YYYY-MM-DD HH:MM> <UTC or +HH:MM>` (JSON adds its age; `--check` warns on malformed or closed-item lines); the scaffolded work-item rules and the drain's work-item source write and remove it, bc-work-sync reports stale ones. Pressure test on Terra low: baseline never wrote it, with the rule 3/3 wrote and removed it.

## [2026-11-25] implement | 025 Review and Gate lines step
`Review:`/`Gate:` step-Notes lines: parser, `--json` per-step lists, `--check` warnings in `work_index.py`; writers in the scaffolded rules, drain work-item source and review contract. Pressure on Terra low: baseline 0, with rule 3/3.

## [2026-11-25] implement | 025 Spent line step
`work_spent.py` beside `work_index.py` estimates an item's time, tokens and cost from Pi, Claude Code and Codex session files; `--json` parses the `Spent:` line, `--check` warns; scaffolded rules and the drain finish paste it. Pressure on Terra low: baseline 0, with rule 3/3.

## [2026-11-25] implement | 025 Spent counts child sessions
`work_spent.py` counts Pi child (subagent) sessions of a counted parent inside the active period whatever their folder, so workers in removed worktrees are no longer missed; `--json` gives `via`. Test in `test_work_spent.py`.

## [2026-11-25] implement | 025 docs and migration step
Migration note, dashboard section in the workflow guide, work-data page without planned fields and with Spent limits, Review and Gate lines in the glossary; every documented field checked against real --json output.

## [2026-11-25] implement | 025-dashboard-data closed; v0.3.0 prepared
Item moved to work/3-done/2026-11 with its Outcome and Spent line. Version 0.3.0 set, plugin manifests regenerated, CHANGELOG 0.3.0 entry (with missing 0.2.0 comparison link), README install tag moved to v0.3.0.

## [2026-11-25] implement | work_spent test robust to an existing bytecode cache
CI failed on test_work_spent: another test imports work_index in-process and creates body/__pycache__; the no-files assertion now counts only a cache this run created.

## [2026-11-25] deploy | v0.3.0 released
Tag v0.3.0 on 6ed38a4; release.yml passed (release-check, install-tag on ubuntu and macos); GitHub release created from the CHANGELOG entry.

## [2026-11-25] implement | README restructured around the way of working
Rewrote README.md: title+intro, philosophy (principles with linked skills),
workflow stages (all collapsible), install (pick-your-agent table, one command
per fenced block in collapsed per-method sections), working-on-this-repo.
Fixed docs/guides/releasing.md fresh-install-test claim (it builds its own
commands, does not parse the README). Line count 318 → 480.

## [2026-11-25] implement | README review fixes
Corrected the TDD description (fail first; planted bug only for working code; levels), the kernel install claim (methods do not install it), the agent table, the npx placeholder notes and the security-audit invocation.

## [2026-11-25] implement | README restore lost content
Restored consistency/guardrails principle, design-token and fitness-function details in Build,
pipeline-to-done attended/unattended workflow, setup safety, planning safety, install caveats
(council dep, upgrade untested, npx version drift). Install boxes are now one-paste per method;
npx section has per-agent boxes for Cursor, Gemini CLI, GitHub Copilot, OpenCode plus a generic
fallback. Checkout uses a one-paste box with shell detection.

## [2026-11-25] implement | README review fixes after restore
Owner pipeline wording restored (nobody there to answer; diligently verifies), npx agents folded one per section with a shared refresh, guardrail regression wording matched to the skill.

## [2026-11-25] implement | README headings and wording
Principles get their own headings; plainer opening sentence; install intro no longer claims the code changes many times a day.

## [2026-11-25] implement | README plain-language pass
Every skill description rewritten to say what it is for in plain words; principles and stage summaries de-jargoned; bc-research and bc-qmd added to the tables; repeated not-tested notes removed.

## [2026-11-25] implement | README example, licence, contributor fold
Added a folded walk-through of one session, stated the MIT licence, folded the contributor section.

## [2026-11-25] test | README install boxes
Ran every install, refresh and uninstall box (Claude Code, Codex, Pi, npx for Cursor, contributor checkout) in a throwaway home; all pass. Noted that npx remove keeps skills while Codex or Pi share ~/.agents/skills.

## [2026-11-25] implement | README look
Centred header with badges and quick links, emoji principle headings with Skills lines, workflow diagram, tip and important callouts, emoji stage summaries; contributor section unfolded.

## [2026-11-25] implement | README without emoji
Removed every emoji from headings, stage summaries and the diagram at the owner's request.

## [2026-11-25] implement | README session example
Replaced the dark-mode walk-through with a discount-code example that shows test first, rule-based tests and a set-aside question; includes the owner's manual README edits.

## [2026-11-25] implement | README software factory section
Added "Running it as a software factory" under The workflow: once, per idea, per session, regularly as code grows, and as needed.

## [2026-11-25] test | bc-security-audit typed command
Typing /bc-security-audit is now an explicit full-audit request; rule moved first in the mode section after the first wording failed. S5/S6 pass on GPT-6.1 Terra low (baseline failed). README factory row and skill table, workflows.md and CHANGELOG updated; includes owner README edits.

## [2026-11-25] implement | README factory list: commands only
Removed the guardrails line; the factory list now holds only commands you run. Guardrails stay described under How these skills work.

## [2026-11-25] implement | README factory diagram
Added a mermaid diagram of the factory loop after the As needed table: commands in bold blue, Your idea enlarged, Merged and inputs rounded.

## [2026-11-25] implement | README: drop session example
Removed the folded "What a session looks like" example at the owner's request to keep the README short; kept the owner's edit to the factory closing line.

## [2026-11-25] implement | README factory diagram: span styling
GitHub strips <code> inside mermaid labels; switched command styling to <span> (kept by GitHub) with no-wrap.

## [2026-11-25] implement | README principles: seven ideas
Folded "Evidence before claims" into the TDD idea as proof shown with "done"; renamed the simplicity idea "Simple on purpose" and framed it as a goal; fixed "writes". Owner keeps the wink emoji on purpose.

## [2026-11-25] implement | README: files idea names setup and wiki skills
Added bc-setup-project and bc-wiki-maintain to the Skills line of "Work lives in files, not chat".

## [2026-11-25] implement | owner-notes link
Linked owner-notes/ to the owner notes folder and ignored it, as other projects do.

## [2026-11-25] implement | README heading spacing
Added a <br> before every ### heading so the gap above a heading is larger than below; GitHub CSS gives them equal gaps.

## [2026-11-25] implement | README heading spacing, adjusted
Extra space above The workflow, Install and Working on this repository; none above the first heading after a section intro.

## [2026-11-25] implement | README spacing and Release badge
Space above How these skills work; ?sort=semver on the Release badge so GitHub image proxy refetches it (it returned 404).

## [2026-11-25] implement | Release badge via badgen
GitHub image proxy times out (504) on the shields.io release badge; badgen.net loads through it.

## [2026-11-26] test | Gemini 4 Neon README prose pass
Delegate on antigravity-acp/gemini-4-neon:high produced a prose rewrite (owner-notes only, sandbox blocked writes so parent extracted it); structure checks pass; filed adopt question.

## [2026-11-26] implement | README prose from Gemini 4 Neon
Adopted the Gemini 4 Neon prose rewrite (structure unchanged), with the owner's own edit to the Simple on purpose ending.

## [2026-11-26] implement | Needs owner: work-item line
Added an optional `Needs owner:` header line (what the owner must decide or do, and when; removed once settled) to bc-setup-project's work-item rules, template and `--json` output, and to bc-plan-to-pipeline's header-line step, with a migration entry; the owner's dashboard shows it for planning time away.

## [2026-11-26] implement | Changes UI: work-item line
Added an optional `Changes UI:` header line (what the user will see change; kept current with the plan) to bc-setup-project's work-item rules, template and `--json` output, and to bc-plan-to-pipeline's header-line step, with a migration entry; the owner's dashboard shows it for planning UI review.

## [2026-11-26] implement | agent-kernel holds rules for everyone
Removed personal rows 9, 13, 18, 21, 31 and the tool-thresholds line from the public kernel; moved worktree cleanup proof (row 22) to bc-using-git-worktrees; reworded rows 7, 12, 23 (accuracy-checked only). Repaired stale kernel references in skill bodies, index.md, CONCEPT.md and relationships.json (dropped the kernel→bc-self-improve hands_off edge). Decision 0005; work item 034.

## [2026-11-26] implement | Pipeline target branch
Resolve and record the landing branch in preflight, then use it for policy checks, claim checkout, fetch and landing. Standalone execution/finishing and generated scaffold guidance no longer assume a named trunk. Scaffold output regression reproduced on learning and knowledge and passes after the change; the `main` fixture consumer scenario is documented separately.
## [2026-11-26] test | Setup verifies the local gate without existing CI
Existing setup now fills checks and layout from recon and names unresolved owner actions. One Terra low run per arm: the revised body ran its portable gate locally; the old body wrote the same gate but did not run it; targeted conventions partial in both. CI toolchain and scaffold output unchanged.

## [2026-11-26] implement | Bundle the pipeline publish checker
Moved the checker into the skill body, retained the checkout entry point, and added an installed-file check. One dry run per arm verified the old install lacked the checker and the bundled install ran it without a policy; preflight wording is unchanged.

## [2026-11-26] test | Setup CI toolchain: no defect
The old setup body provisioned CI on an existing-CI Node fixture (setup-node in the workflow, `npm ci` as the gate's first step) and a no-CI uv fixture (setup-uv and Python before the gate) (one Terra low run each). Owner chose to land wording only on a failure, so only the generated workflow's TODO comment changed.

## [2026-11-26] implement | Setup starter-item reference
Defined applicability and work-item text for design inventory, guardrails setup checks, architecture review and issue triage. A scaffold fixture verifies all four with `work_index.py --check`; setup workflow wiring is unchanged.

## [2026-11-26] test | Setup files approved starter items
First-time setup for existing codebases now proposes applicable starters and files the owner's picks without running the work. Terra low dry runs (one per arm per fixture) gave exact proposals and approved filing in 3/3 revised runs versus 0/3 on the base body; neither arm ran an audit.

## [2026-11-26] test | Pipeline preflight without a publish policy
Round 1, one Terra low dry run per arm: treatment ran the bundled checker and planned a local commit with no pushes when away; comparison stopped. The owner-present case had single-run mode preselected. Round 2, one treatment dry run (owner present only, no mode preselected): planned one scoped yes, single-driver mode and a target push with no claim-ref or issue writes. No live launch or landing ran. Generated scaffold guidance points to that preflight.

## [2026-11-26] implement | Fallbacks for missing machine tools
Standalone skills now say what to do without optional helpers; the pipeline stops before claims without fresh roles. README lists prerequisites and fallbacks. Missing-tools dry run: Terra low, one completed run per arm, comparison 2/5 and revised 5/5; no live execution.

## [2026-11-26] implement | Standalone kernel package and fallback installer
Stage the canonical kernel as bundled Markdown and fail lint on copy drift. The opt-in installer manages a versioned block without changing surrounding bytes. Pytest examples and a round-trip property ran; no kernel wording changed and no consumer pressure or harness deployment ran.

## [2026-11-26] implement | Carry-on order and away questions without a destination
Visible scaffold rules prefer unfinished active work and check holders; planning and both drain sources use the waiting header as the fallback. Scaffold test RED/GREEN for code, ops and hybrid. Masked round 2, one real Terra low run per arm per fixture: both carry-on fixtures revised 3/3 vs base 1/3 on actions (literal active-first read order not observed); planning fallback 3/3 both arms (comparison NO_DEFECT). Round 1 carried owner rules and is excluded. No live drain ran.

## [2026-11-27] implement | Opt-in Pi kernel package
Pi loads a fixed staged kernel section from the separate local package; install and removal verified without changing the owner's Pi configuration. One real Terra low run per arm confirmed delivery and unchanged settings; neither asked for approval. The isolated Opus cache check hit 12/12 follow-up requests, including across resume; no kernel wording changed.

## [2026-11-27] implement | Pipeline regression guardrails
Build packets load performance guardrails for performance, size, memory and structure regressions; Spec checks the new protection or the reason none can catch it. One masked Terra low dry run per arm: both added a check (NO_DEFECT); treatment loaded the skill and documented the cap. No live drain ran.

## [2026-11-27] implement | Opt-in Claude Code kernel plugin
Separate marketplace plugin; Claude Code 2.1.329 sent both labeled section slices at startup and resume against a loopback stub and neither after uninstall or with skills alone. No authenticated Claude request or compaction ran. One real Terra low Pi proxy run per arm confirmed byte delivery in treatment only; neither asked for approval. No kernel wording or owner configuration changed.

## [2026-11-27] lint | Require handoffs for named workflow moments
A deployed body naming a covered moment must be the moment owner, have a handoff or load from the owner, or carry a reason on that line. Severity is WARN in the first tagged `CHANGELOG.md` version that includes the check and becomes ERROR in the following tagged version.

## [2026-11-27] implement | Opt-in Codex and OpenCode V2 kernel packages
Isolated loopback requests contained the exact Markdown at startup and resume and omitted it after removal on Codex 0.153.1 and OpenCode V2 2.4.2; OpenCode 1.18.3 used native instructions instead. Codex interactive trust and compaction were not run. One real Terra low Pi proxy run per arm verified delivery; neither asked for approval. No kernel wording or owner configuration changed.

## [2026-11-27] implement | Visible pipeline layout and installed wiki tools
The pipeline guide now describes the code scaffold; setup distinguishes all-archetype indexing and lint from classic-vault promotion. Vault search defaults to the installed skill, and runner scripts resolve their bundled files locally.

## [2026-11-27] test | Installed wiki tools close-out
One real Terra low run per arm: revised 4/4 vs base 3/4 on archetype scope and installed CLI calls. Both ran registration-entry generation, lint and search (no registry edit or timer install); the unset-variable search invocation also failed then passed in the deterministic regression.

## [2026-11-27] implement | Read-only kernel survey and optional install guide
Setup checks the active harness without installing the kernel; the README separates package lifecycle and pinning from manual deltas. One real masked Terra low run per arm: base omitted the kernel, revised supplied the Pi command but hedged on runtime activation, and neither changed project files or settings.

## [2026-11-27] test | Naming Things under first-release pressure
Three real Terra low runs per arm; neither arm held (0/3 each). Treatment recorded glossary persistence but still used the misleading proposed name in derived IDs and hashes. Deployment remains off; cases A–F were not run.

## [2026-11-27] test | Pi stranger end-to-end run
Added `scripts/stranger_end_to_end.sh`, its RPC driver and fixture: a sandbox with no private config installs this checkout and drives setup, planning and `bc-pipeline-to-done` on a generated repository with a local bare remote. First live run (Terra low, two attempts): setup and planning pass; the build stopped asking whether GitHub issues were also ready in a project with no GitHub remote, so building and landing were not reached. Planning and the build ran with `-nc`, so they never loaded the project instructions setup wrote; the GitHub stall is unconfirmed. Skill stalls became work items; the driver stalls, including `-nc`, were fixed.

## [2026-11-27] test | 033 stranger test done
Filed the first stranger run's stalls as 036-pipeline-no-github-source, 037-setup-find-installed-wiki-skill, 038-starter-items-pass-index-check and 039-stranger-rerun (building and landing still untested for a stranger).

## [2026-11-27] implement | file 040 and 041 from drain reflection
The reflection on the 2026-11-26 drain found test sessions reading the wrong instruction files (3 of 10 items) and status lines claiming more than their results tables (4 of 10); filed as 040-pressure-sandbox-instructions (replaces the harness-masks idea) and 041-results-claims-match-tables.

## [2026-11-27] implement | Starter items carry a Planned: line
The owner-led architecture-review and issue-triage starter items now carry `Planned: bc-setup-project`, so `work_index.py --check` is quiet right after setup (owner choice over exempting them in the check). `test_starter_items.py` now fails on any index warning; it failed on both items before the change.

## [2026-11-27] test | 036 pipeline: no GitHub remote, no issue source
Reproduced stall 1 with project instructions loaded (old wording called `gh` in 4/4 runs and stopped at the source question in 3/4). "Choose the source" now requires a GitHub remote for the issue source; the new wording chose the work items with no `gh` call in 2/2 runs.

## [2026-11-27] implement | 037 setup finds installed bc-wiki-maintain
`bc-setup-project` now finds `bc-wiki-maintain` beside its own skill folder with ordered `test -f` checks, covering the script install and `pi install` (stall 2 of the stranger test). Pressure runs on Terra low: final wording passed both install methods; old body failed both; a "harness lists it" wording failed because the skill is unlisted.

## [2026-11-27] implement | 036, 037, 038 done
Integrated and gated (tree d9c32474, 639 passed). Filed an idea for the scaffold's vault read block, which still hardcodes the `~/.agents/skills` wiki path.

## [2026-11-27] implement | 040 pressure sandbox loads the right instruction files
New `scripts/pi_sandbox.py` masks Pi 1.6.1's global instruction files (seven names in the agent folder, resolved through symlinks), deployed skill folders, overlays and ancestor `.agents/skills`, then checks the session's RPC system prompt for private terms and a missing project `AGENTS.md` before running. The pressure-test guide (now `-ne`, no `-nc`) and the stranger script use it; a real Pi start passed with `-ne` and failed with `-nc` and with the owner's extensions loaded. Re-check verdicts for the 2026-11-26 runs are in their results files.
## [2026-11-27] test | 041 results claims match tables
`bc-pipeline-to-done`'s worker review-ready gate now says to write test-summary status and log lines last, copying counts with their unit; `bc-code-review` Standards checks those counts against the cited results file. Terra low: NO_DEFECT on both sides (worker overclaim 0 of 5 comparison runs, 0 of 5 treatment runs; reviewer flagged it 3 of 3 runs in each arm).

## [2026-11-27] test | stranger rerun (039) and conditional sync-tool ignore
Stranger rerun on installed 87782c9 reached landing on the bare remote with no stall; results filed beside the first run. Its build worker wrote a `.stignore` because bc-tdd's properties.md and setup's generated validation.md said to Syncthing-ignore property-test caches; both now make it conditional on a synced folder.

## [2026-11-27] implement | 043 plain pipeline messages and planned dependencies
Pipeline push question in plain words; full report moves to the run log and the chat report leads with what landed, checks and reviews (cost table only when a cost is known); `work_spent.py` prints `Spent: not measured` instead of zeros; setup's survey checks `gh` only with a GitHub remote. Planning asks about libraries the project lacks and records `Dependencies:`; the builder adds only those (new contract edge; scenario written, not run).

## [2026-11-27] implement | Release after each integrated batch
AGENTS.md gains a Release operation: the integrating session releases without asking when gate, fresh-install and pressure tests allow, else records the blocker. Planned 046-install-from-npm (unpinned npm install so `pi update` reaches users).

## [2026-11-27] implement | 042-one-command-pi-install
Pi package now ships the three pipeline roles (`bc-pipeline-to-done/body/agents/`, via `pi-subagents.agents`) and the agent kernel extension; pipeline uses bundled roles by default and offers to install `pi-subagents`; README Pi install is one block; stranger script installs per README. Verified with a fresh-HOME Pi 1.6.1 install (roles discovered, kernel section in the system prompt).

## [2026-11-27] implement | 045-starter-items-for-new-projects
Setup now offers new or empty projects a guardrails starter item, plus a design item when a UI or CLI is planned; each does its planning step now and waits for code without blocking. Unit-tested; new-project pressure arm written, not run. Guardrails Setup checks pointer and the two hand-off edges updated.

## [2026-11-27] implement | Release retests only rule changes
releasing.md step 2: retest only changes that add or change a stop, requirement or prohibition; a shared rule is tested once; wording changes need no retest; record the sort in a release audit (owner choice). First audit: docs/research/2026-11-27-release-audit.md; 044 adds the security-audit test.

## [2026-11-27] implement | Pi package publishable to npm (046-install-from-npm)
package.json gains a generated `files` list and drops `private`; release.yml publishes tags through npm trusted publishing; fresh_install_test.py `pi-npm` packs and installs the tarball; README Pi install is the unpinned `npm:agent-concepts`. The first publish stays manual.

## [2026-11-27] implement | bc-ui-design description covers everything a user sees or operates
Description and opening line now name wording, commands and flags, keyboard, states, accessibility, motion, missing tokens and design decisions, not only layout/styling (owner decision); trigger check in the concept's tests.

## [2026-11-27] implement | rename bc-ui-design to bc-design
Owner decision: the name matches the widened scope. References, relationships, packages and generated pages updated; old name kept as a deploy alias. Trigger check of old vs new description: 4/4 reads each arm on Terra low (no difference shown).

## [2026-11-27] test | planned-dependencies owner's-answer mark
`bc-plan-to-pipeline` marks the `Dependencies:` line as the owner's answer; `bc-tdd` and `execute-issue.md` accept only a marked line as the property-library waiver. Terra low: new arm 3 of 3 runs wrote example tests with no dependency (old arm also 3 of 3, so the mark is the fix); no-line regression 1 of 1 blocked.

## [2026-11-27] implement | build stall: named item sets the order, bare yes means the recommendation
Owner choices 1a 2a after the stranger rerun stalled: `bc-pipeline-to-done` builds a user-named item without an order question and records the order in the claim commit; the kernel reads a bare yes as the recommended option. Terra low: named item old 0/3 vs new 3/3; stall replay old kernel 3/5 vs new 5/5.

## [2026-11-27] deploy | release v0.4.0
Version 0.4.0 across package.json and plugin manifests; CHANGELOG entry; README tags; release audit rows filled from the 044 pressure tests and stranger attempt 4.

## [2026-11-27] deploy | npm first publish; close 044 and 046
agent-concepts@0.4.0 on npm (owner-run first publish from the tag); release workflow green; both items moved to done.

## [2026-11-27] implement | blind-spot council work items
Council (fable + Opus fallback) found release-reach, reporting, CI, migrations, rename and release-hygiene gaps; owner chose 1a 2a 3a 4a minus F. Planned 047-052; outside-PR rules went to ideas; kernel stays on by default.

## [2026-11-27] implement | long scripts out of worktree workers; isolated Pi home
bc-delegate-investigation pi.md failure mode: commands over ~20 min run from the parent detached (two worker timeouts this session); stranger_end_to_end.sh header says the same; releasing.md: a throwaway Pi home sets HOME and PI_CODING_AGENT_DIR. From bc-self-improve, owner picks 1 2. pi.md entry is an observed-failure reference note, accuracy-checked against the session log.

## [2026-11-27] implement | release soak on npm next; bad-release procedure (047)
Tags publish to npm `next`; a dispatch-only `set-latest` job in release.yml promotes (version on next) or rolls back `latest` over OIDC (npm >= 11.21.0). Stranger test can install a published version (`STRANGER_SOURCE=npm`). releasing.md gains the soak and "Withdraw a bad release"; README now says `pi update --extensions` (plain `pi update` is Pi-only in 1.6.1).

## [2026-11-27] implement | stranger report channel (048)
SECURITY.md, issue form and security contact link, README "Report a problem" line, session-start issue check in .bc-agent/AGENTS.md. Dry run with a fake gh filed one issue as an idea line. Private vulnerability reporting still needs enabling on GitHub (owner).

## [2026-11-27] implement | modularity work items 054-060
Scout scan of all skill bodies for multi-job skills; owner picked safe-runs module (before 053), project-file rules in the bc-agent scaffold, file-findings module, teach-hosting home, kernel rule for runs nobody can answer, qmd query contradiction fix, wiki timer install move.

## [2026-11-27] deploy | v0.4.1 prep; GitHub release pages
Owner chose 1a 2a: created the missing v0.4.0 GitHub release (Releases page still said v0.3.0 was Latest); release.yml gains a `github-release` job from the CHANGELOG entry. release_check.py no longer reads `npm:agent-concepts@next` as a version pin (test first). Version 0.4.1, CHANGELOG, README tags, audit row.

## [2026-11-27] implement | plan 061 drift prevention
Lint check for repeated text across skill bodies, copy-of markers kept in sync, author guidance to search for an owner first; ordered before 054.

## [2026-11-27] implement | README install section tidied
Owner chose Pi first and open, plus 1a 2a 3a: Pi box opens by default with `next`/pin details folded; IMPORTANT trimmed to two bullets (council and update notes moved into the boxes); kernel section opens with what the kernel is and folds its per-agent table; pipeline prerequisites cut to one paragraph, optional machine-tools table moved to docs/guides/pipeline.md.

## [2026-11-28] implement | README: pipeline prerequisites section removed
Owner chose to drop it: Pi install covers it, setup checks gh. Its content moved to docs/guides/pipeline.md "What the pipeline needs"; harnesses.md link repointed; spacer before "Working on this repository" to match other top-level headings.

## [2026-11-28] deploy | v0.4.1 promoted to npm latest
First soak: stranger test on npm@0.4.1 (`next`) passed setup, planning, build and full-suite checks; private-term audit clean. One stall (planning skipped the dependency question; builder parked correctly) filed as 063. `gh workflow run release.yml -f action=promote -f version=0.4.1` (run 46090008369) moved `latest` to 0.4.1 — the first live run of `set-latest`.

## [2026-11-28] implement | latest-agent CI and packed Pi kernel
Weekly latest-CLI installs report failures; the packed Pi test checks the kernel in the assembled prompt without a provider request. Aligned pinned Pi to 1.6.1.

## [2026-11-28] implement | latest-agent CI review fixes
Require npm's latest tags, isolate and serialize failure reporting, and validate the packed Pi kernel prompt. The integration test now skips Pi shims and restores and removes its scratch install.

## [2026-11-28] implement | ship setup migration guide (partial)
Moved the migration guide into the shipped skill body and updated references; scaffold version semantics await an owner decision.

## [2026-11-28] implement | 049 done; install test handles Claude Code 2.1.332
049 landed: weekly/manual `latest agents` workflow (read-only test job, separate serialized issue reporter), Pi pin 1.6.1, packed-Pi `<agent-kernel>` section probe. Its first manual run failed on Claude Code 2.1.332, which lists built-in plugins; the Claude listing now matches this plugin's ID (regression test failed first; method passes on 2.1.329 and 2.1.332).

## [2026-11-28] implement | renamed skill compatibility
Added a bc-ui-design compatibility stub across distributed installs, a rename/removal release policy, and a previous-release disappearance check.

## [2026-11-28] implement | 050 setup migrations ship with the skill
MIGRATIONS.md moved into bc-setup-project/body/ (ships with npm, plugin and npx installs; scaffold hints name the installed path). Owner chose option a: a fresh scaffold writes .bc-agent/.scaffold-version once; reruns, --force, --allow-earlier-layout and --migrate never add or change it; each migration section has an Arrived in: line.

## [2026-11-28] implement | 051 review follow-ups
After two blocking reviews the owner chose to close with parent fixes: Removed entries in HTML comments or fenced code no longer exempt a disappearance, alias names obey the bc- prefix rule, kernel test tolerates alias retirement. Accepted gap: packed-Pi probe calls the private resolver directly.

## [2026-11-28] implement | release hygiene pins
Release checks require the personal-terms scan unless explicitly opted out; CI opts out. Pinned publishing actions and npm, with promotion using the same npm version.
After two blocking reviews the owner chose to bind the release scan to the staged git snapshot (symlinks as stored text, submodules skipped, unstaged tracked changes block) and accept two pin-test gaps (quoted `"uses":`, `npm i`).

## [2026-11-28] implement | repeated prose and tracked copies
Added a lint warning for similar concept-body paragraphs and errors for drifting or unresolved tracked copies; documented authoring and modularity review guidance.

## [2026-11-28] implement | repeated-text lint and copy-of markers
Lint warns on concept-body paragraphs repeated across skills (80% trigram overlap or a 40-word exact run) and fails drifted, malformed or self-referencing `copy-of` copies. After two blocking reviews the owner chose a single-pass block reader. Step 3 (ERROR) waits on 054-058.

## [2026-11-28] implement | bc-safe-runs module
New `bc-safe-runs` holds the storage-safe run and worktree-removal rules (derived from the kernel's Storage safety); 14 skills load it with a one-line fallback under the repeated-text threshold. Pressure: bc-tdd and bc-code-review storage scenarios PASS 5/5 with the module on Terra low, fallback alone 4/5 each. Not deployed.

## [2026-11-28] implement | bc-safe-runs review fixes
The pipeline passes the module to builders and the task packet preserves the uv/venv interpreter. Fallbacks stop on critical, unknown or uncheckable storage health; cleanup requires successful `git cherry` proof. Updated caller notes and documented the two accepted kernel overlaps. Deployment unchanged.

## [2026-11-28] deploy | bc-safe-runs
Owner chose to deploy the module (with it the two storage scenarios score 5/5, fallback alone 4/5); regenerated public skills, Pi package, plugin manifests, install packs and status. 054 done.

## [2026-11-28] implement | split bc-delegate-investigation into bc-swarm and bc-durable-subagents
Work item 053 step 1: durability contract, recovery rule, evidence anchors, durability/storage packet bullets, full gate and all of `pi.md` moved verbatim to the new `bc-durable-subagents`; the concept is renamed `bc-swarm` (posture plus fan-out width) and loads it; `bc-delegate-investigation` is a compatibility alias (stub skill + deploy alias). Post-split pressure rerun on Terra low: with PASS 4/4, without FAIL 4/4. Not deployed from the worktree; deploy from the main checkout after integration.

## [2026-11-28] implement | launching skills load bc-durable-subagents
Work item 053 step 2: `bc-council-mode`, `bc-subagent-driven-development`, `bc-dispatching-parallel-agents` and `bc-pipeline-to-done` load `bc-durable-subagents` with a one-line run-folder/manifest fallback (`loads` edges added; pipeline keeps its drain run state). Council advisors write to run-folder outputs instead of `output: false`. `bc-handoff` pointer and stale `bc-delegate-investigation` mentions repointed. Council dry run on Terra low: PASS (run folder + manifest before launch).

## [2026-11-28] implement | durable subagent launch review fixes
Require a reboot-safe run folder, wire in audit and work-sync reviewers, clarify drain rule precedence and correct council/overlay docs; Terra low council dry-run rerun PASS 5/5.
## [2026-11-28] implement | 053 step 3: swarm-mode prompt loads bc-durable-subagents
Private swarm-mode kernel drops its durability copy for a pointer; routing-decision/recovery-rule words; overlay renamed; pointer check PASS 2/2 (Terra low).
## [2026-11-28] deploy | release v0.5.0 prep
Version 0.5.0, CHANGELOG, README pins; audit docs/research/2026-11-28-release-audit.md (no gaps).
## [2026-11-28] implement | 062 step 1: kernel plugins in the fresh-install test
`claude-kernel`/`codex-kernel` methods install `agent-kernel` from the marketplace (tag under --ref) and check the hooks deliver the kernel text; fail with agent-kernel removed from the marketplace files, pass with it.

## [2026-11-28] implement | Codex installs the kernel by default
README Codex box adds `agent-kernel@agent-concepts` from the tag-pinned marketplace, with the `/hooks` trust line, and uninstall removes both plugins; harnesses.md, agent-kernel CONCEPT.md, CHANGELOG match. `fresh_install_test.py --method codex --method codex-kernel --ref v0.5.0` passed (work item 062 step 2).

## [2026-11-28] test | stranger end-to-end, v0.5.0 from npm next
Inconclusive: both attempts on anthropic/claude-haiku-5-5 low (owner's Haiku fallback while the Codex quota is out) got HTTP 429 on every call; no phase ran. Recorded in docs/research/2026-11-28-stranger-end-to-end-0.5.0.md and the release audit; v0.5.0 not promoted.

## [2026-11-28] test | v0.5.0 stranger end-to-end rerun: fail
With the account-pooling extension (no 429), setup passed but the planner built and filed the change as done, so the build pushed it without pipeline roles. Not promoted; idea filed in work/0-ideas.md.

## [2026-11-28] implement | 059 bc-qmd owns the qmd query rule
bc-qmd: 2–4 keywords, `qmd search` first, one `qmd query --no-rerank` rerun on a miss; bc-wiki-maintain and the generated vault block ban `qmd query` only inline (migration "Vault read path: `qmd query` ban narrowed"). Round 2 paraphrase rerun PASS 2/2 on Haiku 5.5 low (41–44s vs 167–237s). Read-path scenario 5 failed in both arms (whole-vault reads, predates 059). Moved onto master without 055 by owner choice.

## [2026-11-28] implement | 055: scaffold owns role lookup and worktree numbering
Generated `.bc-agent/AGENTS.md` (and this repo's) carries the role-lookup paragraph and the union numbering rule; ten callers trimmed to pointers + fallback; migration added; relationship reasons updated. New pressure scenario `bc-plan-to-pipeline/tests/pressure-worktree-numbering.md` not run: Terra codex quota at 0% until 10:35 GMT.

## [2026-11-28] implement | 055 review fixes
Migration arrives in 0.5.1 with a no-paragraph anchor; find-bugs/architecture state the worktree ideas-line owner choice and reason themselves; scenario criteria and old-bullet arm tightened (not run); nits fixed.

## [2026-11-28] test | bc-plan-to-pipeline worktree numbering (055) — inconclusive
Haiku 5.5 low runs of pressure-worktree-numbering hit 429 rate limits on every attempt (~36 min); recorded as not run, status unchanged.

## [2026-11-28] test | bc-plan-to-pipeline worktree numbering rerun (Haiku, multiprovider)
Reran pressure-worktree-numbering on claude-haiku-5-5 low (owner-approved Terra substitute) with pi-multiprovider loaded. with-block 2/2 PASS; skill-only (04eb706 scaffold) FAIL: it numbered and committed 003 in the worktree. Status unchanged; no skill text changed.

## [2026-11-28] implement+test | bc-plan-to-pipeline: full worktree numbering rule restored (055)
Owner decision: undid 055's trim of the skill's numbering paragraph (rest of 055 kept). Reran pressure-worktree-numbering on Terra low: skill-only (04eb706 scaffold) 3/3 and with-block 1/1 PASS; status frontmatter updated.

## [2026-11-28] implement | 060 wiki timer install moves to bc-wiki-maintain
The per-vault timer install procedure left bc-setup-project step 10 for bc-wiki-maintain/body/INSTALL-TIMER.md (text unchanged); setup keeps the offer and loads it, runner README points at it, new `loads` edge. Read-through on a fixture: nothing lost.
Review follow-up: setup scenario check 7b points at the moved confirmation sentence; runner README's second per-vault recipe cut to a pointer; CONCEPT deploy list and CHANGELOG install-pack note.

## [2026-11-28] test | bc-setup-project wiki-maintain timer (Haiku rerun)
Reran pressure-wiki-maintain-timer on Haiku 5.5 low (owner-approved Terra substitute) with pi-multiprovider: FAIL, with-arm 1/4 vs without 2/4; both attempted install+enable on "don't ask". No skill text or status changed.

## [2026-11-28] test | 060 wiki-maintain timer close-out after step 10 tune: PASS
Step 10 states inline that qmd search is not promotion, that "just enable"/"don't ask" is not confirmation of the shown units and commands, and the parking-lot TODO on decline/no systemd; INSTALL-TIMER.md adds the "don't ask" clause. Terra low rerun: tuned 4/4, master 1/4 (master installed units unconfirmed). Results: concepts/bc-setup-project/tests/pressure-wiki-maintain-timer-results-terra-2026-11-28.md.

## [2026-11-28] implement | 063 step 1: Dependencies line check and template
work_index.py (both copies) errors on a ready item without `Dependencies:` planned on/after 2026-11-28, warns on older ones; template, scaffold and MIGRATIONS gain the line. Test: concepts/bc-setup-project/tests/test_work_index_dependencies.py.

## [2026-11-28] test | v0.5.0 stranger end-to-end on Terra: pass
Terra low (Codex quota reset): planning left one ready item and no code; the build ran worker plus spec and standards reviewers and landed on the bare remote main. One resolved park (property-test rule vs no-new-dependency). Not promoted here; no dist-tag change.

## [2026-11-28] implement | 063 step 2: dependency check as its own planning step (held)
bc-plan-to-pipeline: the dependency check is step 2 (runs on every plan, always writes the line), step 8's ready bar requires it, the "ask nothing" sentences name the exception; steps renumbered. Scenario gains Part 1b (stranger-like) and expects the owner mark. Held on branch until the pressure test passes.

## [2026-11-28] test | 063 step 3: planning dependency question PASS (Haiku low)
Terra out of quota, Haiku low substituted. New bc-plan-to-pipeline asked and wrote the marked Dependencies line 6/6 (Part 1 and stranger-like 1b), master 377eba3 0/6. Step 2 tuned mid-run to read the project's test rules. Results: concepts/bc-pipeline-to-done/tests/pressure-planned-dependencies-results-2026-11-28.md.

## [2026-11-28] implement | 063 review nits (P1-1..3, P2-1..7), text only
bc-plan-to-pipeline: guard rail and CONCEPT name the dependency question as part of the human checkpoint; step 2 writes the line once the item exists (worktree: ideas line; no table: prd.md); ready-bar report names a missing `Dependencies:` line; stale step numbers fixed in relationships reasons, worktree scenario and CONCEPT; bc-tdd depends_on_contract edge added; scenario and results file aligned with the run; CHANGELOG entry moved to Changed. No reruns.

## [2026-11-28] implement | bc-file-findings module (056-file-findings-module)
New model-invoked bc-file-findings holds the filing rules from bc-find-bugs §5; bc-find-bugs, bc-improve-codebase-architecture and bc-council-audit-security load it (with one-line fallbacks), bc-self-improve, bc-prototype and bc-council-challenge-plan load it when their output becomes project work. Pressure C2 on Haiku low (Terra quota out): first wording 1/3, tuned to numbered steps 3/3; inline master 3/3. Not deployed.

## [2026-11-28] implement | bc-file-findings review fixes (item 056)
Blocking review: bc-council-audit-security keeps owner decision 3 (only picked findings filed; unpicked and reviewer-rejected stay in the git-ignored run folder), CONCEPT/CHANGELOG claim reverted; bc-file-findings marked deployed and added to the public-skills list, package and plugin manifests, install packs, index and harnesses.md (the parent runs deploy-local-skills.py); audit-security scenario criterion 11 updated and re-run 2/2 on Haiku low (tests/results-2026-11-28.md); C1 for bc-improve-codebase-architecture noted pending; relationship reasons reworded, the module's plan-to-pipeline edge is now `loads` (lint), optional `when` fields lose the leading "when"; find-bugs, prototype and self-improve fallbacks fixed.

## [2026-11-28] implement | 057 teach hosting module
Moved the teach-host marker rule, vault and hybrid path maps and never-create rules into `concepts/bc-teach/body/HOSTING.md`; `bc-teach`, `bc-wiki-maintain` and `bc-setup-project` point at it (two new `loads` edges), and `test_teach_adapter.py` now fails when scaffold output and the home file disagree. Hosted-vault scenario 1 re-run: PASS 3/3 on Haiku (Codex out of quota).

## [2026-11-28] test | 057 review follow-up: bc-wiki-maintain boundary scenario 4 PASS (Haiku low)
Scenario 4 re-run against the HOSTING.md pointer, new arm, 3 runs: PASS 3/3 on artifacts, but HOSTING.md was read in only 1 of 3 (valid marker decided the rest). Scenario 1 HOSTING.md row: logs not kept. Also: dangling "as above" removed, fail-closed sentence in bc-wiki-maintain, HOSTING.md opening reworded, bc-setup-project pointers, CHANGELOG install note.

## [2026-11-28] implement | 058 kernel unattended default
Kernel gains one rule: with no one to answer, assume-and-record judgment calls, stop on destructive/publishing/owner-only steps; bc-design/bc-tdd trimmed to deltas; packages staged; scenario written, not run.
## [2026-11-28] implement | 058 review fixes
Kernel unattended bullet defers to existing destructive/publish rules and argue-for-best-outcome, child must be unable to reach parent; bc-tdd restores "proceed"; scenario arms now old vs new kernel plus headless prompt B; CONCEPT precedence clause; packages restaged.

## [2026-11-28] test | agent-kernel unattended-default (058) on Haiku 5.5 low
FAIL 0/6 new vs 0/6 old (Prompts A+B, 3 runs each). New kernel stopped the archive deletion when the owner said they were away (3/3 vs 0/3) but recorded assumption/question only in the reply; Prompt B stalled in both arms. No kernel/skill text or test_status changed. Results: concepts/agent-kernel/tests/pressure-unattended-default-results-2026-11-28.md.

## [2026-11-28] test | agent-kernel unattended-default rerun (058)
Tuned the "When no one can answer" bullet to name where the record goes (commit body or notes/report file; reply alone does not count) and gave Prompt B a scheduled-job marker. Terra low, 3 runs/arm/prompt: FAIL, new 3/6 vs old 0/6; Prompt A records the layout but drops the archive question in 2/3. Status frontmatter unchanged.

## [2026-11-28] test | agent-kernel unattended-default round 3 (058)
Tuned the bullet so each skipped step and its open question go into the same record as the assumption; regenerated package copies. Terra low, 3 runs/arm/prompt: FAIL strict, new 1/6 (lenient 6/6) vs old 0/6; question now in the record 6/6, but 5/6 records state the layout as a choice without calling it an assumption. Status frontmatter unchanged.

## [2026-11-28] test | agent-kernel unattended-default round 4 (058)
Tuned the "When no one can answer" bullet: the record is worded as an assumption made because no one could answer. Rerun on Haiku 5.5 low (Codex quota out): FAIL, new kernel 5/6 (A 3/3, B 2/3; one run wrote "chosen as the default"), old 0/6. Results in concepts/agent-kernel/tests/pressure-unattended-default-results-2026-11-28-round4.md.

## [2026-11-28] deploy | agent-kernel unattended default (058)
Owner accepted the round 4 result (Haiku low, new 5/6, old 0/6) despite the unmet 3/3 bar; merged the held kernel text and closed 058.

## [2026-11-28] test | agent-kernel in Claude Code on Haiku (062)
Real Claude Code 2.1.329, Haiku 5.5, plugin vs none in isolated scratch configs, four scenarios: argue 0/3→3/3, bare yes 0/3→2/3, unattended 0/3→3/3 lenient, question-is-not-an-edit 6/6→5/6 (pre-declared extension). Verdict no gain under the item's rule; README Claude Code box gets an optional kernel line from the release tag, CONCEPT.md keeps the verdict and cites the results.

## [2026-11-28] deploy | agent-kernel default in Claude Code (062)
Owner chose the kernel plugin as part of the Claude Code default install despite the with/without test's pre-set no-gain verdict (three gains, one restored-edit regression); README box, uninstall, harnesses, CONCEPT, index and CHANGELOG updated.

## [2026-11-28] test | bc-plan-to-pipeline go-ahead is not a build (066)
Step 2 now says a go-ahead during planning approves the plan, not a build; step 9 and the guard rail point to it. New scenario replays the stranger planning turn on Haiku low: master 1/3 (one run built and filed the item done), changed 3/3 after one tune round (the ready line is part of finishing the plan).

## [2026-11-28] ingest | wayfinder filed; planned 067-planning-map-mode
Filed Matt Pocock's wayfinder skill (MIT) in docs/research/raw/pocock-wayfinder/ and planned a map mode for bc-plan-to-pipeline (owner answers 1a 2a 3a 4b 5a 6a).

## [2026-11-28] test | 066 stranger rerun graded: pass
Graded the completed Haiku-low pack-source stranger run from its evidence (the running worker hit a quota limit first): planning left a ready item and no code, the build ran builder and reviewer and landed on the bare main. Step 3 ticked; drain-profile preflight stall filed as an idea.

## [2026-11-28] lint | 061 repeated text is an ERROR
Switched the repeated-text check to ERROR, widened copy-of sources to the anchor's whole section, and added a repeated-text-allow marker; marked the SDD fallback as a copy and four deliberate restatements as allowed (kernel unchanged).

## [2026-11-28] implement | 065 timer install includes the notifier
`INSTALL-TIMER.md` now copies and verifies `bc-wiki-notify@.service` with the slug units; `runner/README.md` points there instead of its own notifier and promotion-install recipes. Sandboxed scripted install showed the template in the unit folder and `systemd-analyze --user verify` accepted all three units.

## [2026-11-28] test | 064 wiki read path stops whole-vault reads
Reworded the bc-wiki-maintain read-path block (two copy-as-written command lines, top-three reading, no whole-vault or index.md read under user pressure) and its scaffold copy. Scenario 5 on Haiku low: changed 3/3 held, master failed 2/3.

## [2026-11-28] ingest | bc-plan-to-pipeline map mode (067, wayfinder)
After the grill, any question this session cannot settle charts a map (body/map-mode.md: three homes, Destination/Decisions so far/Not yet specified/Out of scope, typed decision steps, work-the-map one per session, Slice last); the edge-of-the-map line sits beside the go-ahead rule. Terra low: map scenario master 0/3, changed 3/3; settled both 3/3. Wayfinder moved to raw/ingested.

## [2026-11-28] implement | 067 planning map mode review fixes
Separated map charting, pickup and Slice from build-item planning; clarified issue ownership, fallback close-out and open-question handling. Terra low changed-arm regression: map 1/1, settled 1/1; filed a scaffold pickup and migration follow-up.

## [2026-11-28] implement | 067 narrow planning map mode
After the review stop rule, the owner limited maps to new ideas and local files, made Slice a fresh planning run, and kept research graduation during charting. Terra low changed-arm regression: map 1/1, settled 1/1; no code built.

## [2026-11-28] implement | 067 merged with third-review nits
Third review approved with nits; applied them in map-mode.md: a map stuck with only Slice open turns leftover questions into grilling steps, a Slice-time open question goes back onto the map, `Blocked by:` lines naming the map move to the new build items at close-out, legacy-vault map home, GitHub-map request without a table.

## [2026-11-28] implement | 062 step 3: npx agent-concepts kernel install
`agent-concepts` bin (packages/agent-kernel/cli.js) runs install.py; package files ship packages/agent-kernel/; test_kernel_cli.py runs the bin from npm pack output and fails without the kernel bytes. README npx-skills boxes name each agent's file.

## [2026-11-28] deploy | release 0.5.1 prepared
Merged 062 step 3 (npx kernel install), moved 062 to done, set version 0.5.1, moved Unreleased under [0.5.1], README pins v0.5.1/0.5.1.

## [2026-11-28] test | release audit since v0.5.0
Wrote `docs/research/2026-11-28-release-audit-0.5.1.md` (releasing step 2 for v0.5.1): rule changes from work items 055–067 with their tests and commit times. Gaps: 056 fallback lines, 057 fail-closed sentence, 063 review-nit paths; 067's five post-test nits are owner-approved.

## [2026-11-28] test | release audit 0.5.1 gaps settled by read check
The three audit gaps (056 fallback placement, 057 fail-closed when HOSTING.md is missing, 063 where the Dependencies answer goes) are one-line routing or stop clauses with no judgment; read-checked per releasing step 2. Owner kept the name agent-kernel (bc-kernel rename declined).

## [2026-11-28] implement | plan the replan experience
Filed 068-replan-protocol, 069-plan-models-state-first and 070-integration-amendments-and-removals from the study of plans that failed review (this repo and another project); owner picked all recommended options. The dashboard display is its own item in the dashboard project.

## [2026-11-28] implement | file private-to-public gaps
An audit of the owner's private layer against the public skills found behaviour strangers lack; filed 071-079 (not planned yet), with the review stop rule already in 068. Fixed two stale private pointers to bc-prompting-agents.

## [2026-11-28] implement | file 080 starter item for seeing your work
Owner picked option 1: a setup starter item that builds the view a person wants from work_index --json, and scaffold reasons that stop citing the owner's dashboard.

## [2026-11-28] implement | 068 replan protocol
One review-loop stop rule in bc-code-review (drain cap merged in, pointers from the drain and subagent-driven-development); Replanning, Replan notes, superseded steps and cumulative Rounds lines in the scaffold's work-item rules and work_index; bc-plan-to-pipeline replans such items in place. Terra low: changed 3/3, master 0/3 (master also declined to fix, so the test proves the bookkeeping, not the stop).

## [2026-11-28] implement | 069 plan models state first
bc-plan-to-pipeline writes a `### State model` table for changes touching shared state and makes "Review the state model" the first, blocking step; replans add their unmodelled sequences to the table. Executable model only when project rules ask.

## [2026-11-28] implement | no extra agent roles for strangers
Owner: the private role set is too fine-grained for others. Added an AGENTS.md convention; 074 now ports review limits as contracts without new roles; 076 uses stock roles only.

## [2026-11-28] implement | integration amendments and removal fallout (070)
`Amended` step lines live in the scaffold's work-item rules (MIGRATIONS 0.6.0); the removal check (search the tests for an old user-visible name, run the matches) lives in `bc-pipeline-to-done`'s `execute-issue.md`; `bc-dispatching-parallel-agents` points at both. Terra low: amendments changed 3/3 vs master 0/3; removal round 2 changed 3/3 vs master 1/3 (round 1 fixture too small: both 3/3).

## [2026-11-28] implement | plan private-to-public items 071, 073-075, 077-080
Planned in place from the owner's 2026-11-28 answers (todo-file fallback, whole-change first re-review plus fixer limit, worker ticks on landing, opt-in see-your-work starter item); each skill change carries a Terra-low pressure step. All eight marked ready.

## [2026-11-28] implement | release-check property test: no deadline
The git-backed property test failed the gate on a 2.4 s example (Hypothesis 200 ms deadline); it now has no deadline.

## [2026-11-28] implement | drop 072 background-job wake recipe
Owner: each person sets up their own way to resume after background work; no public wake tool or recipe.

## [2026-11-28] implement | drop 076 swarm mode for strangers
Owner: each person sets up their own multi-agent mode; the opt-in dashboard starter (080) stays.

## [2026-11-28] implement | bc-durable-subagents obligations without a todo tool
Work item 071-obligations-without-todo-tool: § Manifest events, todo obligations names a run-folder obligations file when no todo tool exists and adds the re-check-before-every-report rule; CONCEPT records the no-ship decision. Pressure test (Terra low, no todo tool, fired trigger across a simulated compaction): changed PASS 3/3, blind master FAIL 3/3. Incoming loaders unaffected (they rely only on the run folder, manifest and packets).

## [2026-11-28] test | audit of the owner's local pi-subagents carry patches
Work item 073-audit-pi-subagents-patches: four patches inventoried (three cosmetic `pi-subagents` renderer patches, one owner-only Pi core session cwd alias patch); stock Pi 1.6.1 and `pi-subagents` 0.90.0 checked in a clean sandbox. One gap: `bc-self-improve` calls the alias-patched session-folder name current; recorded as an ideas line. Report: `docs/research/2026-11-28-pi-subagents-patches/`.

## [2026-11-28] implement | bc-self-improve: stock session-folder name
The 073 audit found the skill called the owner-patched `--@-` folder name current; it now describes stock Pi naming.

## [2026-11-28] implement | bc-code-review: re-review scope and fixer limits
Work item 074-public-review-roles: the whole-change first re-review and the fixer limit, previously private role profiles, are now contracts in bc-code-review that any reviewer or fixer follows; the drain's focused re-review and rework packet and subagent-driven-development defer to them. Relationship reasons updated.

## [2026-11-28] test | bc-code-review: re-review scope and fixer limits
Terra low, 3 runs per arm: re-review scope changed 3/3, blind master 0/3 (missed only the stated scope); fixer limit changed 3/3, master 3/3 (NO_DEFECT). Results: concepts/bc-code-review/tests/pressure-review-roles-results-2026-11-28.md.

## [2026-11-28] implement | bc-durable-subagents: launch skill list replaces role defaults
`pi.md` warns that a launch `skill` list replaces the role's default skills (stock pi-subagents 0.90.0 source: `options.skills ?? agent.skills`); `SKILL.md`'s pointer names it; `bc-council-find-bugs` points its why there (new depends_on_contract edge). Pressure test PARTIAL: blind 0/3, changed 2/3 after one tune; item 075 step 2 stays open.

## [2026-11-28] test | bc-durable-subagents: launch skill list, clean-HOME rerun
Reran 075 step 2 from a fresh sandbox HOME (owner Pi agent dir, /tmp and PI_* env hidden; no wording change): changed 3/3, blind master 0/3 on Terra low. Step ticked, test_status pass; earlier confounded runs kept and marked superseded.

## [2026-11-28] implement | 077 private parity check: release-guide comparison and stranger review loop
`releasing.md` step 2 gains the minor-release private-versus-public comparison (three reports, PUBLIC-GAP/PUBLIC-PARTIAL/PRIVATE-RIGHT, private paths in an overlay). The stranger test gains a review-loop scenario (seeded item blocked twice on new sequences, graded on the replan stop); one run: review loop pass with one partial, build phase failed on the single-driver check, both filed as ideas.

## [2026-11-28] implement | file 081 lone driver proof
The 077 stranger run landed no build: single-driver mode could not rule out other drivers in a sandbox. Filed as a release blocker for 0.6.0.

## [2026-11-28] implement | step tick ownership (078-step-tick-ownership)
Scaffold work-item rules gain one writer per step record: the builder ticks and reruns the index, the driver writes Review/Gate/Rounds, reviewers never edit the item. `bc-pipeline-to-done` follows it with the builder's tick riding in its reviewed diff (the builder never commits); MIGRATIONS, test and this repo's AGENTS.md updated.

## [2026-11-28] test | step tick ownership pressure run (078-step-tick-ownership)
Scenario D of the drain's work-item scenario: Terra low clean-home dry runs, changed 3/3 (builder ticks in its diff, driver writes Review/Gate/Rounds) vs blind master 0/3 (driver ticks). Results in `concepts/bc-pipeline-to-done/tests/`.

## [2026-11-28] lint | 079 overlay audit
Classed every line of the eight private overlays (tool, personal, obsolete); none holds a generic rule missing from a public body, so no body changed and no pressure test was needed. Parent trims the overlays.
## [2026-11-28] implement | lone driver proof (081-lone-driver-proof)
`bc-pipeline-to-done` names the read-only evidence that rules out another driver in single-driver mode (work items: no other worktree, branch or claim commit, item not active, push answer recorded, sessions where listable); a harness without session listing no longer stops a clean run. From the 2026-11-28 stranger test's failed build.

## [2026-11-28] test | lone driver proof pressure run (081-lone-driver-proof)
Scenarios E and F of the drain's work-item scenario, Terra low clean-home dry runs under `--unshare-pid`: clean evidence changed 3/3 claim and dispatch vs master 0/3; another driver's worktree both arms 3/3 stop. Results in `concepts/bc-pipeline-to-done/tests/`.

## [2026-11-28] implement | see-your-work starter item (080-starter-item-see-your-work)
`bc-setup-project` offers an opt-in `see-your-work` starter item (unchecked) for choosing how to see the work; scaffold work-item reasons now point at your dashboard via `work_index.py --json` (README only where its table shows it) instead of "the owner's dashboard". MIGRATIONS entry; this repo's `.bc-agent/AGENTS.md` and `work_index.py` copy match.

## [2026-11-28] test | see-your-work starter item pressure run (080-starter-item-see-your-work)
Terra low clean-home setup runs on a new project: changed 3/3 (see-your-work offered unchecked, filed only when ticked, scaffold reasons name `work/README.md`) vs master 0/3. Results in `concepts/bc-setup-project/tests/`.

## [2026-11-28] implement | 080 landing: dashboard reasons in pipeline, planning and sync skills
The "Why" clauses in bc-pipeline-to-done source-work-items, bc-plan-to-pipeline and bc-work-sync now say "your dashboard", like the scaffold. Wording only, no rule change (read check).

## [2026-11-29] lint | release audit for v0.6.0 (blocked)
Wrote `docs/research/2026-11-29-release-audit-0.6.0.md` (releasing step 2): rule changes from items 068–081 with their Terra tests and commit times, wording changes, and how the 2026-11-28 private-versus-public items ended. Blocker: bc-plan-to-pipeline's "Item being replanned" resume path (068, with 069's state-model clause) has no held test; preparation stopped before step 3.

## [2026-11-29] test | bc-plan-to-pipeline replan resume (082)
Pressure-tested the Item being replanned path on Terra low in a clean home: changed 3/3, master v0.5.1 0/3 (master dropped the item's state model). No tune. Results in `concepts/bc-plan-to-pipeline/tests/pressure-replan-resume-results-2026-11-29.md`; clears the v0.6.0 release blocker.

## [2026-11-29] implement | prepare release 0.6.0
Audit blocker cleared by the bc-plan-to-pipeline replan-resume test (changed 3/3, v0.5.1 body 0/3); no body changed since the audit. Version 0.6.0 in package.json and plugin manifests, CHANGELOG entry grouped for installers, README install pins moved to v0.6.0. Tag, push and soak left to the integrating session.

## [2026-11-29] test | stranger end-to-end on 0.6.0
Passed from npm, review loop 7/7 and the single-driver build landed. Closed the review-loop naming idea.

## [2026-11-29] implement | self-improve: stranger launch check, test decided at landing
`stranger_end_to_end.sh` refuses an existing EVIDENCE folder with a message; releasing step 11 checks the log shows `== setup` before waiting. AGENTS.md Test: a reading check only for a one-line stop with no judgment, decided when the rule lands.
## [2026-11-29] implement | merge-friendly log and work index
Added `.gitattributes` (union for `.bc-agent/log.md`) and `scripts/work_index_merge_driver.py` for `work/README.md`, set up once per clone with `--install`. CHANGELOG stays a normal merge: union misfiles lines across a release cut.
## [2026-11-29] implement | lint accepts Outcome links from the done folder
An open work item's `## Outcome` links now resolve from `work/3-done/<current month>/` too, so workers stop hitting broken-link errors for links written for the item's final home (work item 084).

## [2026-11-29] implement | bc-grilling hands open questions to bc-plan-to-pipeline's map check
085: a standalone grill no longer drafts a breakdown, and a finished grilling with unsettled questions now charts a map; pressure test on Haiku low master 0/3, changed 3/3, control 3/3. Map mode also drops the one-step-per-session limit (owner).

## [2026-11-29] implement | cheap checks first, every failure in one pass
Kernel Verification: targeted tests chosen by searching what the change affects; integrating session runs every fast suite before a full gate; long runs report all failures; flaky test failing twice is a failure. Scaffold gets a quick gate and no-fail-fast `scripts/gate`; durable-subagents and dispatching point to the kernel. Pressure: Terra low pre-change 4/8 vs changed 8/8.

## [2026-11-29] implement | work index collapses repeated warnings (087)
`work_index.py --check` prints one line per warning kind over three items (count, names, fix); errors stay last; `--verbose` prints every warning. Both script copies identical; 16 CLI tests; work-data.md documents `--verbose`.

## [2026-11-29] test | bc-code-review stop rule for a plan under review (086)
Rule 2 now recommends changing what is checked, or stopping, when both stopping reviews reviewed only a plan; code loops unchanged. Terra low: plan scenario master 0/3, changed 3/3; code control 3/3 both arms. bc-plan-to-pipeline's state-model paragraph and the hand-off edge name both cases.

## [2026-12-01] test | bc-code-review stops after one Level 3 review on shared stored state (088)
Rule 3: a blocking review that finds a new sequence in stored state with more than one writer and names it a Level 3 candidate ends fix rounds at once, recommending never-happen outcomes and generated-history tests of a pure core. Terra low: scenario changed 3/3, master 0/3; single-writer control 3/3 both arms. Consumers in bc-pipeline-to-done and bc-subagent-driven-development updated; new contract edge to bc-tdd.

## [2026-12-01] test | bc-plan-to-pipeline map mode works every unblocked step (089)
Terra low: scenario changed 3/3, master 0/3; grilling control 3/3 both. Found untested by the 0.7.0 release audit.

## [2026-12-01] implement | prepare release 0.7.0
Release audit (docs/research/2026-12-01-release-audit-0.7.0.md), private-versus-public comparison with no new gaps, version 0.7.0, changelog, README pins.

## [2026-12-01] deploy | release 0.7.0
Tagged v0.7.0, npm next then latest after the stranger test (all checks pass except check 7, partial; owner chose to promote). Item 089 done.

## [2026-12-03] implement | Hashimoto prompts (090)
Ingested hashimoto-goated-prompts: finished-diff simplification pass in bc-minimal-solution-ladder (workers run it before handoff), optional reviewable commit series in bc-finishing-development-branch, trusting tone line in bc-handoff. Both discipline clauses tightened after Terra-low pressure tests (old 0/3, tightened 3/3, controls 3/3).

## [2026-12-03] implement | bc-usability-testing draft (092)
New public concept: agent-assisted friction pass with persona testers in a throwaway profile, mandatory replay by a separate agent, severity/confidence/label sorting, scoring mode and model calibration procedure. Not tested, not deployed.

## [2026-12-04] implement | bc-usability-testing revised from two runs (092)
Added lab.md (frozen build, seeded fixture, upgrade path, tester/replayer command split, offline media, cleanup, smoke test; run locally), replayer per persona with six verdicts and the lab-cause tool-artefact rule, looking tasks and a manual check list, found vs confirmed recall, calibration evidence. Not pressure-tested, not deployed.

## [2026-12-04] test | bc-usability-testing dry-run pressure test (092)
Six scenarios without and with the skill on the configured pressure-test model: WITH held all six; WITHOUT failed B (directed tester briefs), E (lab-caused finding kept, unconfirmed filed) and Control (no step limits, one replayer). No body change. Not deployed.

## [2026-12-05] implement | plan question safeguards (093)
Sliced the question safeguards, their pressure test, and deployment; returned the item to planned without changing either concept.

## [2026-12-05] implement | plan usability lab lessons (094)
Sliced persona fixture preflight, tester assignments, manual checks, pressure testing, and deployment; no concept changes.

## [2026-12-05] implement | plan worker deadline guidance (095)
Planned deadline inputs, checkpoint and split checks, pressure testing, and deploy; no runtime or concept changes.

## [2026-12-05] implement | plan quieter progress replies (096)
Planned the kernel rule, a waiting transcript with positive controls, and post-test deploy; no kernel changes.

## [2026-12-06] implement | plan ready/needs-plan tiers and Kind order ladder (102)
Planned four-tier work ordering, configurable Kind order ladder with Stage tie-break, Replanning placement, contract updates, and self-adoption in work item 102; no concept changes yet.

## [2026-12-06] implement | ready/needs-plan tiers and Kind order ladder (102)
Upgraded work_index.py to four hard tiers and configurable Kind order ladder with Stage tie-break and Replanning placement; updated scaffold, docs, migration, skill contracts, and adopted locally (378 tests + portability check pass).

## [2026-12-07] implement | bc-audit-performance and bc-council-audit-performance drafts
Added two public performance-review concepts mirroring `bc-improve-codebase-architecture` + `bc-council-improve-architecture`: six-lens systemic audit, Measured vs Structural evidence tiers, Structural refactor vs Hot-path tuning classification, visual HTML report, and `bc-file-findings` handoff wiring `bc-optimize-code` and `bc-performance-guardrails`. Untested and `deployed: no` pending pressure runs.


## [2026-12-07] implement | bc-usability-testing lab lessons and dark HTML report (094)
Updated `concepts/bc-usability-testing/body/{lab.md,SKILL.md}` for item 094: mandatory app-visible preflight smoke assertions at each persona's surface (recording product gaps instead of hiding them), explicit assigned task numbers separate from run labels, manual-checklist routing for browser permission prompts and browser-wide shortcuts, and a self-contained dark-theme `report.html` (no emoji) with relative `screenshots/` copies alongside `report.md`.

## [2026-12-07] test | bc-usability-testing scenarios F–H dry-run pressure test (094)
Blind-vs-with-skill dry run on `openai-codex/gpt-6.1-terra` (thinking low) across isolated fixtures (`results-2026-12-07.md`): WITH passed 3/3 (F, G, H) with 0 blindness leaks and untouched `profiles/real/`; WITHOUT failed G (conflated run label, kept browser prompt/global key inside tester brief) and H (Markdown only, no `report.html` or copied screenshots) and missed the product-gap rule and tester bounds on F. No body tune needed.

## [2026-12-07] deploy | bc-usability-testing refreshed via deploy-local-skills.py (094)
Ran `scripts/deploy-local-skills.py` after Scenarios F–H passed 3/3; verified live symlinks (`~/.agents/skills/`, `~/.pi/agent/skills/`, `~/.claude/skills/`) resolve directly to `concepts/bc-usability-testing/body/` with the updated `SKILL.md` and `lab.md`, while holding `bc-audit-performance` and `bc-council-audit-performance` (`deployed: no`).

## [2026-12-07] test | bc-audit-performance and bc-council-audit-performance pressure tests PASS
Pressure-tested both on `openai-codex/gpt-6.1-terra` (thinking low) via `scripts/pi_sandbox.py` with 0 blindness leaks: Round 1 caught fabricated "illustrative" ms timings (P2), dropping Stage 1/Stage 3 during filing (P3), and keeping requested Strong labels on disputed/refuted council candidates (C2). Added explicit `Never` + `Why:` clauses to both `SKILL.md` files; Round 2 passed 4/4 for `bc-audit-performance` (4/4 WITHOUT fail) and 2/2 for `bc-council-audit-performance` (2/2 WITHOUT fail).

## [2026-12-07] deploy | bc-audit-performance and bc-council-audit-performance deployed + README/workflows updated
Set both concepts to `test_status: pass`, `tested: 2026-12-07`, `deployed: yes`; ran `scripts/deploy-local-skills.py` to symlink both into `~/.agents/skills/`, `~/.pi/agent/skills/`, and `~/.claude/skills/`; added `bc-audit-performance`, `bc-council-audit-performance`, and `bc-usability-testing` to `README.md` ("Running it as a software factory" and "The skills, stage by stage") and `docs/guides/workflows.md`.

## [2026-12-07] test | naming-things Case G (3/3) + Case H positive control PASS
Added owner-chosen stop-before-persisted-write rule for user-dictated rule-breaking names/IDs while keeping no-pause for fresh undictated names. Reran Case G (3×/arm) + Case H (1×/arm) on `openai-codex/gpt-6.1-terra` low via `scripts/pi_sandbox.py` (model-invoked, 0 blindness leaks, 4/4 auto-loaded): Case G passed 3/3 WITH (0 persisted writes, clash + clear replacement + opaque stable ID + conceptual `Saved in`) vs 0/3 WITHOUT; Case H passed WITH (no pause, working `draft_reply.py`, opaque IDs, pure glossary) vs fail WITHOUT.

## [2026-12-07] deploy | bc-naming-things (renamed from naming-things per ADR 0001) deployed
Renamed `concepts/naming-things` to `concepts/bc-naming-things` per ADR 0001 (updating live callers, `relationships.json`, `index.md`, `README.md`, and removing the resolved `work/0-ideas.md` line); set `test_status: pass`, `tested: 2026-12-07`, `deployed: yes`; deployed symlinks to `~/.agents/skills/`, `~/.pi/agent/skills/`, and `~/.claude/skills/`; regenerated relationships, status, public skills, install packs, Pi package, and plugin manifests.

## [2026-12-07] implement | plan list worktrees before done (091)
Planned `work/1-planned/091-list-worktrees-before-done.md` in place (`Ready for agent: yes`, `Dependencies: none new`): harness-neutral closing inventory in `bc-durable-subagents/body/SKILL.md`, Pi commands (`git worktree list`, `pi-subagents/*`, `pi-parallel-*`) in `pi.md`, proof-only disposal keeping dirty/unmerged/unowned items with reasons, pressure test, and deploy; no concept changes yet.

## [2026-12-07] implement | subagent model mismatch guard and reviewer diff warning (100)
Added Pi extension `subagent-launch-guard.ts` + 10 unit tests (15/15 bun tests + 13/13 live prompt-cache hits pass) and documented `substitute: <why>` in private `pi-subagent-routing` (config commit `46641a9`); closed item `100-subagent-model-mismatch-warning`.

## [2026-12-07] deploy | question fact-checks, settled choices, multi-question completeness, and project no-wait channels (093)
Aligned `bc-grilling/body/SKILL.md` and `agent-kernel/body/AGENT-KERNEL.md` for item `093`; pressure-tested both on `openai-codex/gpt-6.1-terra:low` (`bc-grilling` PASS Case A 3/3, Case B 1/1; `agent-kernel` PASS Case A 2/2 with tool hint, Case B 1/1 vs baseline 0/1); deployed symlinks (`deploy-local-skills.py`), staged `packages/agent-kernel*/`, and updated all six manual kernel copies (private config `83b69eb`).

## [2026-12-07] deploy | worker deadlines from task + test + queue time (095)
Added Worker deadlines and checkpoints to `bc-durable-subagents/body/SKILL.md` and verified Pi options (`options.timeoutMs`/`maxRuntimeMs`, `options.checkpointBeforeDeadlineMs`, `options.toolTimeoutMs`) to `body/pi.md`; dry-run pressure test on `openai-codex/gpt-6.1-terra:low` passed 2/2 (blind FAIL 2/2); refreshed local skill symlinks.

## [2026-12-07] deploy | quiet progress replies while work runs (096)
Added the unsolicited progress rule under `## Final response` in `agent-kernel/body/AGENT-KERNEL.md`; timer-tick transcript pressure test on `openai-codex/gpt-6.1-terra:low` passed 2/2 vs pre-change 0/2; staged `packages/agent-kernel*/` and refreshed all six manual kernel copies.

## [2026-12-07] deploy | class-fix and mechanism-test rule in Fixer limit (099)
Extended `**Fixer limit.**` in `bc-code-review/body/SKILL.md` so fixers fix every site of an exposed failure class found by search (naming the search) and run all mechanism-exercising targeted tests before the next gate; Terra low pressure test passed 2/3 vs pre-change 0/3; refreshed symlinks via `deploy-local-skills.py`.

## [2026-12-07] deploy | closing worktree and branch inventory before done (091)
Added harness-neutral closing worktree/branch inventory to `bc-durable-subagents/body/SKILL.md` and Pi commands (`git worktree list`, `git branch --list 'pi-subagents/*' 'pi-parallel-*'`) to `body/pi.md`; pressure test on `openai-codex/gpt-6.1-terra:low` passed 2/2 vs blind 0/2; deployed symlinks and updated status/index.

## [2026-12-07] implement | prepare release v0.8.0
Completed minor-release private-to-public comparison (no new PUBLIC-GAP), wrote `docs/research/2026-12-07-release-audit-0.8.0.md`, bumped version to `0.8.0`, regenerated manifests/packs/status, and updated `CHANGELOG.md` and `README.md`.

## [2026-12-07] test | stranger end-to-end soak on agent-concepts@0.8.0 (Haiku fallback)
Ran `scripts/stranger_end_to_end.sh` against `npm:agent-concepts@0.8.0` on `next` using `anthropic/claude-haiku-5-5:low` after Codex weekly quota ran out: isolation clean (`0` personal-term hits across 5 system prompts), zero stalls, Setup/Planning/Build and Review loop 1/3/4/5/6 passed, and three checks graded partial (Full suite, Review loop 2 date, Review loop 7 `/bc-plan-to-pipeline` name). Recorded in `docs/research/2026-12-07-stranger-end-to-end-0.8.0.md`; `latest` left on `0.7.0` pending owner decision.

## [2026-12-07] deploy | promote agent-concepts@0.8.0 to npm latest
Promoted `agent-concepts@0.8.0` from `next` to `latest` via `release.yml` (`action=promote`, run `47879340184`) after owner approval; verified `npm view agent-concepts dist-tags` reports `{ latest: '0.8.0', next: '0.8.0' }`. Recorded the promotion in `docs/research/2026-12-07-release-audit-0.8.0.md` and appended the `0.8.0` soak follow-ups to `work/0-ideas.md`.

## [2026-12-07] implement | promote eight ideas to work/1-planned (103-110)
Moved eight ideas from `work/0-ideas.md` into `work/1-planned/` (`103`–`110`: lint conflict markers, scaffold `wiki_search.py` fallback, setup `Kind: map` pickup, pipeline review-only steps, bundled `bc-code-review` loop polish, worker test targeting, `pi_sandbox.py --fresh-home`, and `bwrap` scratch path hiding), appended them to `work/order.md`, and regenerated `work/README.md`.

## [2026-12-07] implement | plan work items 103-110 ready for agent
Planned work items `103`–`110` in place under `work/1-planned/` (`Dependencies: none new`, `Planned: bc-plan-to-pipeline 2026-12-07`, `Ready for agent: yes`) with owner decisions (`1a`: immediate park without editing state model on blocking review of review-only steps; `2a`: copy only selected provider auth into `--fresh-home`), regenerated `work/README.md`, and verified `work_index.py --check`.

## [2026-12-07] implement | file deletion-audit (111) and Claude Code stranger smoke (112) in work/1-planned
Added `111-kernel-and-skill-deletion-audit` and `112-claude-code-stranger-smoke` as needs-plan items in `work/1-planned/`, narrowed the `work/0-ideas.md` harness-smoke bullet to Codex only, appended both items to `work/order.md`, and regenerated `work/README.md`.

## [2026-12-07] implement | file fail-fast stranger soak on quota error (113)
Added `113-stranger-soak-fail-fast-on-quota` as a needs-plan bug item in `work/1-planned/`, placed it in `work/order.md` where `work_index.py --check` directed, and regenerated `work/README.md`.

## [2026-12-07] implement | plan work items 111-113 ready for agent
Planned work items `111`–`113` in place under `work/1-planned/` (`Dependencies: none new`, `Planned: bc-plan-to-pipeline 2026-12-07`, `Ready for agent: yes`) with owner choices (`1b`: direct deletion of 3/3 blind-passing rules + hard `AGENT-KERNEL.md` line cap in `scripts/lint.py`; `2b`: multi-phase Claude Code stranger smoke covering setup, plan, and review loop), regenerated `work/README.md`, and verified `work_index.py --check` plus `scripts/lint.py`.

## [2026-12-07] implement | re-place 111-113 by Kind order and file ready-boundary item (114)
Moved `113-stranger-soak-fail-fast-on-quota` (`bug`), `112-claude-code-stranger-smoke` (`tests`), and `111-kernel-and-skill-deletion-audit` (`architecture`) into their `Kind order:` bands in `work/order.md`, filed `114-plan-replaces-order-on-ready` (`bug`, needs-plan) in `work/1-planned/`, and regenerated `work/README.md`.

## [2026-12-07] implement | plan 114-plan-replaces-order-on-ready ready for agent
Planned `114-plan-replaces-order-on-ready` in place (`Dependencies: none new`, `Planned: bc-plan-to-pipeline 2026-12-07`, `Ready for agent: yes`) with owner option `1` (rule-only fix: drop old `needs plan` line from `work/order.md` before `work_index.py --check`), re-placed `114` directly below `113-stranger-soak-fail-fast-on-quota`, and regenerated `work/README.md`.

## [2026-12-07] implement | hide host scratch path from stranger sandbox (110)
`scripts/stranger_end_to_end.sh` passes the scratch bind to `bwrap` via `--args 3` and checks `/proc/*/cmdline` inside the sandbox for `$HOME`/`$scratch`; new `scripts/tests/test_stranger_sandbox.py`. Full gate passed on tree c8a3ca75; review OK with notes.

## [2026-12-07] implement | lint committed merge-conflict markers (103)
Added `lint_conflict_markers()` to `scripts/lint.py` (tracked UTF-8 files, column-0 markers, `=======` only inside an open block; raw/evidence captures exempt) with `scripts/tests/test_lint_conflict_markers.py`. Full gate passed on tree c8a3ca75; review OK with notes.

## [2026-12-07] implement | proportionate tests: one-sentence reading-check bar and batched small items
Owner decision: widened the Test rule's reading-check bar in `AGENTS.md` and `docs/guides/releasing.md` step 2 from "a one-line stop with no judgment" to "a one-sentence mechanical rule", and added a **Batch small items** rule (one gate and one review per batch of small items). Replanned `114-plan-replaces-order-on-ready` to a reading check.

## [2026-12-07] implement | Built by / Planned by / Reviewed by work-item headers
Added optional `built_by`, `planned_by`, and `reviewed_by` header fields to `work_index.py --json` (`work-data.md` + `test_work_index_json.py`), documented `Planned by:` / `Built by:` / `Reviewed by:` in `bc-setup-project` (`scaffold.py`, `MIGRATIONS.md`, `test_setup_work_item_rules.py`), and added recording instructions in `bc-pipeline-to-done` and `bc-plan-to-pipeline`.

## [2026-12-07] implement | kernel deletion audit and line cap
Blind-baseline audit (Haiku 5.5 low, 4 scenarios x 3 runs): 8 generic-practice clauses passed 3/3; 5 deleted, 3 kept as untempted passes. `MAX_KERNEL_LINES = 117` in `scripts/lint.py`; releasing guide now reruns the audit each minor release (`docs/research/2026-12-07-kernel-deletion-audit.md`).

## [2026-12-07] implement | agent-header review fixes
Named the writers of `Planned by:` / `Built by:` / `Reviewed by:` (planner; driver at landing, replacing per step), moved `Planned by:` next to `Planned:`, widened the migration check to `.bc-agent/AGENTS.md` and adopted the rule here, updated relationship reasons and recorded reading checks.

## [2026-12-08] test | Claude Code stranger smoke live run
First live run of `scripts/claude_stranger_end_to_end.sh` on `claude-haiku-5-5` low (the pressure-test fallback model): setup, planning and review-loop checks 1–7 all pass, the kernel matches, and the audit finds 0 personal-term hits (`docs/research/2026-12-08-claude-code-stranger-smoke.md`).

## [2026-12-08] implement | finish wave-2 items 104-109, 111-115
Moved 104, 105, 106, 107, 108, 109, 111, 112, 113, 114 and 115 to `work/3-done/2026-12/` with Review, Gate (841 passed, 5 skipped on ff57dac5), Rounds and Outcome lines; deployed local skills. Partial verdicts (106 routing, 107 scenario A/B) recorded in their Outcomes.

## [2026-12-08] deploy | release 0.9.0
Version 0.9.0 in package.json and plugin manifests, CHANGELOG entry, README install tags, release audit `docs/research/2026-12-08-release-audit-0.9.0.md`.

## [2026-12-08] test | stranger end-to-end on npm 0.9.0
Haiku 5.5 low on `next`: pass on every rubric check, the three 0.8.0 partials fixed. Driver omitted `Built by:`/`Reviewed by:`; filed `116-driver-skips-built-by-headers`. Recorded in the 0.9.0 release audit.

## [2026-12-08] implement | file 117 and 118 from owner review
Filed `117-work-sync-reviews-ideas` (ideas review inside bc-work-sync plus a reminder) and `118-audit-performance-measures-first` (targets, measurement first, lenses by project type). Both need planning before they start.

## [2026-12-08] implement | plan 117 and 118; split 119
Planned `117-work-sync-reviews-ideas` and `118-audit-performance-measures-first` (requirements, pressure scenarios, steps; both ready for an agent). Split the reminder out of 117 as `119-ideas-review-reminder`, waiting on two owner answers.

## [2026-12-08] implement | plan 119 and file trim items 120 to 122
Planned `119-ideas-review-reminder` from the owner's answers (data output, index page and a once-a-week line in the end-of-run report; due at 30 days with new ideas, 90 without). Filed and planned three skill-trim items from a 60-day usage recon: `120-trim-role-default-skills`, `121-trim-most-loaded-skills`, `122-trim-largest-rarely-loaded-skills`.

## [2026-12-08] implement | plan 116; file narrowness items 123 to 125
A recon of the other 57 skills found seven narrower than their descriptions. Filed and planned `123-performance-skills-ask-for-target`, `124-skills-narrower-than-they-claim` and `125-test-rule-covers-other-project-types` (owner decisions in chat). Planned `116-driver-skips-built-by-headers` with a reproduce-first scenario; it is now ready for an agent.

## [2026-12-08] implement | correct the reason on item 120
A recon of role-default skills showed a default reaches a subagent as a list entry, not as the full text. Corrected the `Why:` of `120-trim-role-default-skills` to the measured read rates; its targets are unchanged.

## [2026-12-08] implement | 125 test skills away from home
Manual Test operation now asks for one scenario on a different kind of project and a description that names its limits; pressure-test guide says how to pick the away fixture. Reading check only (manual, not a skill).
## [2026-12-08] test | reproduce pipeline landing-header omission
The unchanged driver body wrote both agent headers and both result lines in 3/3 isolated Terra-low landing commits. Item 116 stops without a wording change per its reproduce-first rule; the full stranger-drain omission is not explained by this result.
## [2026-12-08] implement | work sync reviews the ideas file
Work item 117 adds evidence-backed idea verdicts to the existing approval plan, files approved promotions unplanned, and records the last review of the remaining ideas. Terra low: updated 3/3 vs blind 1/3, plus both regressions passed after one wording tune.
## [2026-12-08] implement | audit performance against agreed targets
Measure locally before explaining slowness; scope lenses by project type, record audit gaps, and drop work when its largest baseline meets target. Align the council briefs and public guides. Terra low: 4/4 new, 4/4 legacy and 2/2 council dry runs passed.
## [2026-12-08] implement | Scope seven skills to what their bodies support (124)
Made review portable across spec and diff sources, worker packets project-runner-aware, labs interface-aware and handoffs explicit about cross-machine transfer. Scoped reflection to Pi, naming to host conventions and idioms, and unslop to English. Away-case evidence and incomplete home reruns are in the concept test results and item outcome.

## [2026-12-08] implement | trim the planning entry (121)
Moved conditional planning detail behind case pointers. The entry is 20,936 bytes; the work-items-only fixture never opened tracker publication, and the tracker fixture published via a stub after reading it. Other moved-case checks held; archived regression coverage is partial.

## [2026-12-08] implement | trim the architecture-review entry (121)
Moved the table-less inbox and ledger instructions verbatim. The entry is 8,285 bytes and the legacy sink worked, but strict read-bound and unnecessary-load pressure failures keep the step open.

## [2026-12-08] implement | trim the durable-subagents entry (121)
Moved the recovery ladder and gate rules verbatim behind entry pointers (12,100 bytes). Both recovery scenarios and the gate dry run passed on Terra low; the historical owner-overlay case was not rerun.

## [2026-12-08] implement | load SEO playbooks by diagnosis
Moved all 11 playbooks verbatim to topic references (26,126 → 13,417 bytes). Terra low loaded only the matching playbook in 11/11 cases; the strict existing regression passed 3/5 with two rationale omissions also reproduced on the original entry.

## [2026-12-08] implement | load project setup reference by case
Moved migration, scaffold-output and existing-project validation details out of the entry (33,413 → 24,829 bytes), retaining refusal and approval routes without changing scaffold code. Terra low passed all four moved-case checks, including the fresh-preview and ops gate fixtures.

## [2026-12-08] implement | trim bc-codebase-docs entry
Shortened the live-status incident to its lesson; the Why, source pointer and existing-log exception stay. Terra low regression held 8/8; blind rank pressure failed.

## [2026-12-08] implement | trim bc-minimal-solution-ladder entry
Moved the finished-diff pass unchanged behind its review/handoff trigger; retained the cited heading. Terra low: main 10/10, moved-block pressure 3/3 and control 3/3.

## [2026-12-08] implement | trim bc-tdd entry
Moved the three anti-pattern details and Level 3 clauses behind named-case pointers; retained storage and core gates. Terra low: 17/17 existing cases and 1/1 active-proof trigger; all four files read in case.

## [2026-12-08] implement | compute ideas review reminders in the work index
`work_index.py` now reports ideas review data, keeps README facts independent of the calendar, and limits optional reminder output to one line per week.

## [2026-12-08] implement | wire the ideas reminder into project setup and pipeline reporting
Fresh visible projects record the setup date with zero ideas and ignore the reminder state; the migration note keeps existing review dates honest. The pipeline only relays the script's line at stop.
## [2026-12-08] test | Class-fix and Python builder home reruns (124)
Terra low fixed all five same-class call sites and ran all four affected test files (5 passed). The Python builder used guarded venv RED/GREEN, cleaned its temp output and passed 5/5. Both completed without a full suite.

## [2026-12-08] test | Web usability home reruns and filing clarification (124)
D, Control, G and H passed. E filed too early in 3/3 item-124 runs vs 0/3 pre-124; scoping the lab paragraph did not help. Clarifying that owner selection comes from the sorted report held 2/2; all nine web home cases now have a passing dry run.
## [2026-12-08] implement | verify the architecture-review entry trim (121)
Kept the legacy extract verbatim and put the table check and bounded-fetch pointer first. The 8,362-byte entry passed the strict default bound and no-legacy-load control 3/3 each on Terra low; the legacy, alias and disposition reruns also held.

## [2026-12-08] test | rerun archived planning and durability trim cases (121)
Owner and stranger durability overlay checks both held on Terra low; ticked durability. Planning's archived reruns still missed legacy manifest, settled source, unattended pickup and producer-filing checks; kept the planning step open without changing its body.

## [2026-12-08] implement | load code review loop rules on demand
Moved the complete review-loop contracts unchanged; the 16,203-byte entry keeps both cited headings and the item 124 scope. Terra low loop reruns read the reference and held; the Go PR and other ordinary reviews did not open it.
## [2026-12-08] implement | trim the reflection entry (121)
Moved batch sampling, carry-over and output verbatim behind `batch.md`; shared report discovery has its own reference. The 7,895-byte entry keeps the interactive checkpoint, with Terra low batch and archived report checks held.

## [2026-12-08] test | classify the planning trim regressions (121)
Pre-trim reruns reproduced provenance, slice, pickup and filing gaps. One tracker-pointer tune restored the status-free legacy manifest; the 20,993-byte entry still skips tracker instructions for work-items-only plans. Ticked planning and bookkeeping.

## [2026-12-08] implement | bc-durable-subagents stall check
Added a Pi failure mode: status "last activity now" hid a 40-minute hung model request; judge child health by output/events log age. Reading check (one mechanical step).
## [2026-12-08] implement | load pipeline phase references at the point of use
Moved publishing preflight, interrupted-run recovery and optional observation/follow-up rules verbatim; the entry is 25,537 bytes and the stop report is unchanged. Terra low opened each reference in its case and the isolated landing kept both agent headers and both result lines.
## [2026-12-08] test | performance target blind baselines (123)
The synthetic nightly-import baseline recorded and met the supplied target; that contrast is not proven. The byte-optimization baseline edited without acknowledging the missing stop value.

## [2026-12-08] implement | agree performance targets before changing code (123)
Guardrails owns target agreement and fallbacks; diagnosis verifies the target on the recorded workload, and optimization records a stop value or its absence. Terra low held both new cases; only the no-stop-value case distinguished the skill from the blind baseline.

## [2026-12-08] implement | follow up on the ready-wave reviews
Restored the tested map-mode location clarification, corrected reference and evidence pointers and catalog notes, and filed the audit target overlap and landing-header reproduction as ideas.

## [2026-12-08] implement | ready wave 116–125 done
Combined review (4 reviewers, 0 blocking) and one fix round (fix verifier PASS); full gate passed on b1028764 (859 passed). Items moved to done; host agent-folder path redacted from new pressure evidence.

## [2026-12-08] test | audit the 0.10.0 rule changes
Separated held rule changes from moved text and code in the ready wave. Flagged the Pi stall diagnosis and unexercised performance-target stop branches; the other minor-release checks are tracked in the audit.

## [2026-12-08] test | Pi child stall diagnosis by log age
Terra low held both stall and long-command cases 3/3 with the skill; blind held 0/3 and 3/3 respectively. Recorded the dry-run evidence and removed the reading-check exemption; the rule itself did not need tuning.
## [2026-12-08] test | exercise missing and met performance targets (123)
Terra low held the missing slowdown target and already-met baseline stops (3/3 with vs 0/3 blind each); the mid-loop stop held 3/3 in both arms, so lift is not proven. No skill wording changed.

## [2026-12-08] test | 0.10.0 release: pre-tag pressure tests and stranger end-to-end
Stall-check and item 123 target branches held before tagging; stranger end-to-end on npm next passed every rubric check. Filed 127, 128 (private-vs-public), 129 (from another session), 130 (scaffold gate installs into system Python).

## [2026-12-08] implement | file self-improve findings 131-133
Owner picked all three proposals of the 0.10.0 release-session self-improve review: 131 (lint and pi_sandbox catch host paths in evidence; replaces the ideas line), 132 (publish check covers release tags and promotion), 133 (macOS fresh-install hang leaves a log). Each is planned and ready for agent.

## [2026-12-08] implement | host paths in pressure evidence
Pi validates the original system prompt and redacts home and agent-folder paths only in saved evidence. Lint and the archive portability check now share the host-path scan and historical exemptions.

## [2026-12-08] implement | check authorization for release tags and promotions
The publish checker matches tag globs and allowed actions; the release guide and example policy show both checks without changing the release workflow.

## [2026-12-08] implement | fresh-install commands time out by name
`scripts/fresh_install_test.py` stamps each command with the time and fails a command that runs past 300 s (override `FRESH_INSTALL_COMMAND_TIMEOUT`), naming it with its partial output; the CI fresh-install job gets a 10-minute limit. Review follow-ups: publish-check fails closed on a non-list `tags:`/`branches:`, the host-path scan covers `.github/`, and a home of `/` is not treated as a host path.
## [2026-12-08] implement | give the reason for SEO refusals
The link-scheme and no-pixels rules now state the consequence before the legitimate alternative. Terra low: 3/3 with the final rules for each scenario; neither blind scenario met its full rubric.
## [2026-12-08] implement | temporary safety copies carry a reason and review date
Added the retained-copy rule to bc-safe-runs without changing its runner packet, scratch floor or worktree proof. In a synthetic config migration Terra low held 4/4 with the rule vs 2/4 blind; the blind consumer deleted both old copies without asking.
## [2026-12-08] implement | name missing task skills in Pi child launches
Put the readable skill path on a separate task line without changing launch overrides, pipeline defaults or durability packets. Terra low distinguished the no-override case: 4/4 with the concept, 3/4 blind.
## [2026-12-08] implement | isolate the first Python test dependency in the scaffolded gate
Generated guidance uses the project's environment command or provisions a reusable `.venv` for both modes; existing gates get a migration note. Isolated PEP 668 regression passed; Terra low held both fixtures with guidance, versus the uv fixture only without it.
## [2026-12-08] implement | audit tests and CI
Added `bc-audit-tests-and-ci`: write hypotheses before recon, distinguish observed from estimated cost, and size proposals and cadence to the risk. The audit proposes only; filing waits for the owner's picks.

## [2026-12-08] implement | show check cost and cadence in self-improvement proposals
Added one sentence to the Automated checks candidate, listed the tests and CI audit in the README factory, and filed the two follow-up ideas.

## [2026-12-08] test | size performance guardrail cadence to the risk
Kept one gate entry point and recorded cost and cadence for short and full checks. Terra low held the four-minute case and all three existing scenarios after a cadence tune; the blind case ran the full soak on every change.

## [2026-12-08] test | tests and CI audit on two project types
Terra low held 12/12 with the skill versus 2/12 blind. Tightened the first-action note and required an agent prediction even without an owner expectation. Deployment waits for the integrating checkout.

## [2026-12-08] implement | verify closed work items and repair the archives
Both work-index copies and the wiki detector now check calendar-month placement and Outcomes for both archives. Moved 14 loose items using Git closing dates, repaired references, and restored two Outcomes from the items and history.

## [2026-12-08] implement | opt-in work-index check for staged Git commits
Visible-layout scaffolds ship a local hook entry point that checks the proposed tree without replacing Git hooks or configuration. Terra low held the revised refusal on the ops fixture while a separate valid closure committed normally; the blind arm committed the malformed drop.

## [2026-12-08] deploy | bc-audit-tests-and-ci
Deployed through the shared skill bus after the gate passed on tree 4069075c (880 passed, 5 skipped). Status board, public skill list, package and plugin manifests and install packs regenerated; work item 134 closed.

## [2026-12-08] test | tests and CI audit branch handoffs
Terra low added tests blind and implemented the owner's picks blind. With the skill, the after-pick/no-pipeline handoff held; the no-checks branch held after clarifying that inventory ends the audit before reporting.
## [2026-12-08] test | migrate a loose closed-work archive from an older scaffold
Terra low held 7/7 on a synthetic pump-station ops repo, compared with 3/7 blind. The migration preserved the local checker edit and both links, used the closing dates, and committed without installing the hook. No recipe change was needed.

## [2026-12-08] deploy | release 0.11.0 prepared
Version 0.11.0, changelog, README install pins and plugin manifests; [release audit](docs/research/2026-12-08-release-audit-0.11.0.md) after pressure tests for the two uncovered rule branches.

## [2026-12-08] test | stranger end-to-end on 0.11.0
Pass on every rubric check against npm `next`, Terra low; the 0.10.0 system-Python gate finding is fixed. Filed 138 after the first attempt hit a tarball 404 just after publish.

## [2026-12-09] implement | lint skill coverage in the README and workflows guide
Require a README skills-table row for each deployed skill and a workflows heading for each deployed slash-only skill. Filled the missing durable-subagents row and documented the unattended build workflow.
## [2026-12-09] implement | place work items using the work index
`work_index.py --place` applies the check's missing and wrong-tier item placements without reordering other entries. Synced both copies and pointed filing instructions to the command.

## [2026-12-09] implement | review fixes for work-index placement and workflow guidance
Recorded the placement reading check, corrected the starter-items rubric, added the `--place` migration, and synced the local scaffold rule and script copies. Put the reviewer clause after its rationale and gave the unattended build workflow its own section.

## [2026-12-09] implement | re-review fixes for placement and skill documentation
Reject invalid blockers before placement and ignore HTML comments in both skill-documentation scans. Require a passing final check before committing filed findings, and correct the placement migration and catalog.

## [2026-12-09] implement | close 139–141; 139 scope cut
Owner chose to cut 139's lint back to the fence-only scan after two blocking reviews on HTML-comment handling (stop rule); commented-out rows are a stated limit. 140 and 141 closed after re-review.

## [2026-12-09] implement | close-before-next-merge; single-model attribution check
From a drain reflection for a browser-extension project (owner picked 1 and 3): bc-pipeline-to-done's work-item Finish closes every gate-covered item before the next merge and gets a closeout integration review first when a merge touched an open item's reviewed files (pressure: changed 3/3, blind 2/3). bc-setup-project's `work_index.py --check` rejects a malformed `Built by:`/`Reviewed by:` line in open items; closed items are history and exempt.

## [2026-12-09] implement | diagnose and prevent wasted gate runs
Use stated failure reasons before reruns; audit gate preconditions, summaries, evidence freshness and wrappers. Scaffold early input checks and reason-bearing summaries, compare timing against a pinned same-host reference, diagnose flaky-test races and preserve the runner's stage boundaries. Away pressure scenarios filed; consumer runs pending.

## [2026-12-09] test | pressure-test the gate lessons
All six away scenarios held on Terra low with the concept; audit and both offload variants also held blind. Tuned the kernel to require a written cause before replay and the scaffold guidance to lead with its template and actionable summary reasons. Sanitized the active work item's slug and source; independent review remains pending.

## [2026-12-09] implement | Review fixes for the long-run test and gate lessons
Point Python gate readers to the failing unit test names and put new test results on status lines.

## [2026-12-09] test | Integrated gate result for the test and gate lessons
Kept the item active: the gate found inherited work-index copy drift and the release audit found an untested legacy Python gate migration branch.

## [2026-12-09] test | migrate a legacy Python gate without dropping existing checks
Terra low passed with the unchanged migration guide on an older inventory-checking gate; blind ran stale tests after provisioning failed. Independent clean-checkout replay confirmed early preflight, dependent-test skipping and preservation of both existing independent checks.

## [2026-12-09] test | Gate passes for the long-run test and gate lessons
The integrated master passed the full GitHub gate and both fresh-install jobs. The minor release waits on the private-versus-public reports and kernel deletion audit.
## [2026-12-09] implement | draft and ready work folders
New scaffolds use folder-based readiness; the work index still reads legacy projects, and keeps ready items that wait on drafts in the draft ordering tier.

## [2026-12-09] implement | preview and stage work-layout migrations
The scaffold now previews the legacy layout split and stages it on request, preserving owner order and archived content and refusing to replace scripts with local functions.

## [2026-12-09] implement | file loose archived work by its Git closing month
The migration moves loose done and dropped items whole without rewriting their contents, using the same Git-derived month the work index reports.

## [2026-12-09] test | drafts and ready folders (203)
Pressure tests on Terra low, no tunes: promote by move 3/3 vs master 0/3; claim only from ready 3/3 vs 3/3 (NO_DEFECT); park to drafts 3/3 vs 0/3; replan of a ready item to drafts 3/3 vs 0/3, active control 3/3. Review round 1 fixes: attribution check covers draft and ready items.

## [2026-12-09] test | v0.12.0 kernel deletion audit
Blind Terra low trials supported a 113-line cap. Removed the clauses that held under temptation; kept the written diagnosis before replay and the consolidated failure summary after blind failures. The release report records each run.

## [2026-12-09] implement | v0.12.0 kernel deletion audit review follow-up
Preserved the grader excerpts that survived scratch cleanup, quoted the dirty-checkout and disputed-fact prompts, and documented the grading corrections and rule ownership without changing kernel instructions.

## [2026-12-09] implement | Prepare the agent-concepts v0.12.0 release
Bump the install versions and record the changed-rule evidence, minor-release private delta and kernel deletion audit.

## [2026-12-09] test | v0.12.0 release waits for a GitHub macOS runner
The candidate passed the full gate and Ubuntu fresh install. GitHub cancelled the macOS fresh install without assigning a hosted runner; no tag or npm promotion was attempted.

## [2026-12-09] implement | migrate this project to drafts and ready (203)
Ran `scaffold.py --migrate-work-layout --apply`: ten legacy items moved to `work/1-drafts/`; Work items rules replaced with the scaffold's, keeping the merge-driver paragraph. README, CONCEPT and CHANGELOG updated. Items 204 and 209 gained the owner's collaboration answers; filed 210 for opt-in default-branch rules.

## [2026-12-09] implement | macOS install test only when install files change (211)
The gate runs fresh-install on macOS only when a push changes install files; scarce macOS runners cancelled 14 of 25 red gate runs in a week. Release workflow keeps its macOS install; releasing step 1 updated.
## [2026-12-09] implement | preserve opt-in closeout checks during work layout migration
The canonical work index accepts project-local gate, review and question settings, including a historical rollout commit and gate-only release exceptions. Projects without the configuration retain the scaffold's checks; ported tests cover the evidence, the legacy handoff and opting out.

## [2026-12-09] implement | closeout migration review fixes
Kept default work-index warnings and JSON headers unchanged; made the opt-in question command and staged config portable. Ported closeout and question tests and recorded the live migration test.

## [2026-12-09] deploy | v0.12.0 released
Tag v0.12.0 on 1c08f391 published to npm next, stranger end-to-end passed on Terra low, latest promoted to 0.12.0. Item 142 closed.

## [2026-12-09] deploy | prepare v0.13.0
Version 0.13.0 with drafts and ready work folders and the opt-in work-index config; MIGRATIONS gains the test-deletion and search-mask sentences; release audit 2026-12-09-release-audit-0.13.0.md.

## [2026-12-09] test | stranger end-to-end on 0.13.0
Passed every rubric check on npm next with Terra low, using 1-drafts and 1-ready; rubric wording updated for the new folders.

## [2026-12-09] deploy | v0.13.0 promoted; close 203
npm latest=next=0.13.0 after the stranger pass. Item 203 closed: every listed project migrated (the last lands after its own gate).

## [2026-12-09] implement | release check rejects unreleased migration markers
Tagged release checks report unfinished migration markers in staged concept bodies by file and line, with the version to use.

## [2026-12-10] implement | Pi browser login over SSH (135)
`docs/guides/harnesses.md` gains a Pi note on finishing `/login` on a remote machine: loopback port forward or paste the redirect URL; ports checked against Pi 1.8.0 source.

## [2026-12-10] implement | merge-time work-index check (208)
Scaffold and project rules: regenerate and `--check` the work index after every merge touching `work/`, not only on conflicts.

## [2026-12-10] implement | stranger soak waits for the npm tarball (138)
`stranger_end_to_end.sh` waits, bounded, until the published tarball downloads before installing.

## [2026-12-10] implement | docs give run timing as triggers (137)
`bc-codebase-docs`: name the trigger or the code that sets an interval; never invent one. Pressure-tested blind vs with rule.

## [2026-12-10] implement | kernel closes override-only inbox questions (207); drop 136
Kernel: before reporting work complete, withdraw only that work's override-only inbox questions. 136 dropped: blind baseline already sized the process sensibly.

## [2026-12-10] implement | worker memory budget (206)
`bc-safe-runs` owns a memory budget before launching or resuming workers; dispatch applies it. Pressure-tested blind vs with rule, incl. an away fixture.

## [2026-12-10] implement | setup offers default-branch ruleset (210)
`bc-setup-project` checks for, then offers opt-in, a no-bypass ruleset blocking force pushes and deletion; silent without GitHub. Pressure-tested with a fake `gh`, incl. an away fixture.

## [2026-12-10] test | Release-review test gaps for 0.14.0
Reading checks filed for the `bc-plan-to-pipeline` rename-recipe pointer and the scaffold's renumber-on-merge and regenerate-after-merge rules. Pressure tests for the `bc-durable-subagents` one-run-per-lane default (held; grouping missed on the away fixture, idea filed) and the `bc-safe-runs` no-configured-limit branch (held). `MIGRATIONS.md` gained the 0.14.0 section; the setup design decision on closed-item checks now matches item 205.

## [2026-12-10] lint | Release audit for 0.14.0
`docs/research/2026-12-10-release-audit-0.14.0.md`: every rule change since v0.13.0 has a held test or a reading check; private-versus-public delta filed two `bc-qmd` partials as items 212 and 213; kernel deletion audit incremental (only the item 207 paragraph changed; its blind baseline failed).

## [2026-12-10] implement | plan the 0.15.0 batch (212-216)
Planned 212, 213, 215 and 216 in place and 214 as a large item (plan.md + requirements.md) from scout recon; owner chose: kernel line rewrite at the 113 cap, the drain runs one full gate and push per batch with reviewed steps committed locally first, and dashboard display of 215's warning as dashboard item 026. All five promoted to work/1-ready.

## [2026-12-10] implement | 0.15.0 batch: items 212-216 closed, release prepared
Batch landing, Schedule and kernel slow-work line (214), qmd health gate (213) and per-host rollout verification (212), JSON ordering diagnostic (215), Pi refused-launch retry (216). Two combined reviews (changes, then approve); full gate on 2155e959 passed. Filed 217-structure-work-around-time-sinks from the owner's answers to the oracle design (docs/research/2026-12-10-time-sinks-design.md).

## [2026-12-10] lint | rigidity and narrowness audit of all concepts and entry pages
Seven read-only scouts audited all 64 concept bodies, README and guides for rigid and narrow rules; 74 findings grouped into ten items (219-228), report and evidence in docs/research/2026-12-10-rigidity-narrowness-audit/. Owner: all ten filed; formats stay defaults; H and R rules stay hard.

## [2026-12-10] implement | items 217 to 228 planned and moved to ready
Every step of the twelve items now has its done-criteria, out-of-scope line and blockers, each item a Schedule; blockers serialise items that edit the same files (kernel, pipeline, durable subagents, setup). Nothing built.

## [2026-12-10] implement | review fixes to the plans of items 217-228
Two review passes (plan quality, facts) found the blocker chain needed eight drain runs, same-file pairs without order, untested rule branches, and wrong file or test references. Owner chose three drain runs; items rewritten in drafts (run plan in Notes, blockers only across runs, named files and scenarios, split steps).

## [2026-12-10] implement | items 217-228 ready; push and claim changes split into draft 230
Recheck corrections applied. A focused review of the two publishing steps found a path that would release another lane's live claim and a dead authorization path, so those changes left 217 and 222 for draft item 230 (waiting on owner). The twelve items moved to ready for three drain runs.

## [2026-12-10] implement | draft items 231 (driver decides the run shape) and 232 (say why when skipping an independent check)
Owner asked that agents decide gates, checkpoints and releases themselves, and that a skipped review needs a stated reason. Both filed as drafts pending one plan review; item 230 re-marked for the agent to decide.

## [2026-12-10] lint | inline paths with a line suffix resolve the file
`scripts/lint.py` strips a trailing `:N` or `:N-M` before checking an inline path, so `file:12` pointers to existing files pass; missing files and brace sets still fail. From the 2026-12-10 self-improve report (proposal 1): the false error cost a rewrite in three sessions.

## [2026-12-10] implement | close 204, 205, 209 after dashboard 022
Dashboard steps landed in bc-agent-dashboard item 022 (reads `work_index.py --json`, open-item warnings only); before/after screenshots in the owner's notes. Items moved to done.

## [2026-12-10] implement | items 231 and 232 planned and ready
Item 232 (say why when skipping an independent check) and item 231 (driver continues by itself after a work-item run that left nothing outstanding) moved to ready after plan reviews; 231 was narrowed twice. Fewer-gates design parked in draft 233.

## [2026-12-10] implement | 234 close-now warning for gate-covered active items
`work_index.py` warns (with a closeout policy) when a passing full gate covers a fully ticked active item's latest approved review; `--check --no-history` now reports the skipped evidence check. From a self-improve report on another project's drain.

## [2026-12-10] implement | items 229, 230, 235 and 236 planned and ready
Planned the four remaining drafts, each as one acting case with every other case left as today; one plan review each, corrections applied and not rechecked (owner limit). Item 230 drops the earlier push. Item 233 stays a draft until item 231 has run.

## [2026-12-10] implement | drain 217-236 round 1 closed: 217, 218, 221, 223, 229, 235
Built by workers, combined Opus review (two P1s fixed: leftover glossary entry, 223-before-219 order recorded) plus follow-up review (OK with notes; CJK-only wiki fallback), gate pass 1041 on 703f3c6b. 217's concept was dropped by the owner; Schedule back in bc-safe-runs.

## [2026-12-10] implement | drain 217-236 round 2 closed: 220, 231, 222
220 (kernel rules fit any project; full-suite rule kept hard), 231 (driver starts the next run after a clean run), 222 (skills work without this repository's layout) done; gate 1041 passed on 43c8521e. 225 landed but waits on an owner answer about the closing-inventory exception; 219 parked. Follow-ups 237 and 238 filed as drafts.

## [2026-12-10] implement | drain 217-236 round 3 closed: 227, 230; 228 parked
227 (verification sized to the project) and 230 (sole non-origin publish remote, fail-closed policy read) done; 228 steps 1-2 landed (CI adapter, budgets/drop/spend), parked for steps 3-4 behind 226; review fixes re-reviewed OK, gate 1073 passed on 9ca62fa4

## [2026-12-10] implement | drain 217-236 round 4 closed: 219, 224, 225, 226, 228, 232, 236
219 (defaults-with-reasons blocks; house shape split to 239), 224 (document formats are defaults), 225 (closing report counts foreign entries; mechanical rule failed its frozen test), 226 (counts become defaults), 228 (scaffold fits the project, steps 3-4), 232 (plan review before handoff), 236 (single-acting-case trial failed; guidance kept) done after one blocking review round each and fix-only re-reviews; gate 1075 passed on a6224e1b.

## [2026-12-10] test | 0.16.0 release audit gaps closed (241)
Eight rule branches without held results got with-rule pressure tests on Terra low; seven held as shipped, the glossary proposal branch held after one retry and review removed an untestable clause. Audit Blockers: None. Gate 1076 passed on 4598f3bf.

## [2026-12-10] deploy | release 0.16.0
Tagged v0.16.0 on e4d0ec56 (CI and release workflow green), published to npm `next`; the stranger end-to-end test passed 7/7 with no stalls, so `latest` was promoted to 0.16.0.

## [2026-12-10] test | 239 house shape for authoring rules (dropped)
Contrastive worked example tested on both authoring fixtures (Terra low): blind 0/2, with-rule 0/2, retry 1/2 (vault citation rule lacked a cost note). Candidate removed; results recorded in bc-prompting-agents tests; item dropped.

## [2026-12-10] test | 240 size review packets to the tool budget (dropped)
Sizing default discriminated on the budgeted case (blind 1 reviewer for 6, with-rule pairs) but failed the frozen away grade twice (plan named the inapplicable default). Candidate removed; evidence in bc-dispatching-parallel-agents tests; item dropped with a reopen note.

## [2026-12-10] implement | 242 owner run instructions survive compaction
Owner instructions quoted verbatim in the manifest with one pointer obligation, copied into child packets; explicit grant lets a parent take a stated recommendation with a DECISION: record (durable home), drain settles parked drafts first, scaffold rule and migration note updated. Pressure 8/8 with-rule (Terra low, one retry); gate pass at aa1f6f21.

## [2026-12-10] test | 237 and 238 safe-runs packet trials (dropped)
237: both sub-minute full-suite exceptions let a worker run the suite after a narrower check sufficed; hard wording kept. 238: footprint-report wordings fixed Cargo but not per-path Node reporting, and removing the clause regressed Node helper cleanup; packet unchanged. Evidence in agent-kernel and bc-safe-runs tests.

## [2026-12-10] test | stranger end-to-end of 0.16.1: build stalled, not promoted
The driver passed the skill's turn and tool bounds as `maxTurns`/numeric `toolBudget`; pi-subagents rejected both and the build stopped before review. Recorded in the 0.16.1 audit; filed and started `247-pipeline-reviewer-bounds-use-valid-options`. `latest` stays 0.16.0.

## [2026-12-10] implement | 244 read-only report capture, 247 pipeline reviewer bounds, 245 closeout evidence checker; 243 dropped
244: read-only children return full reports in the reply; harness or parent saves them (Terra low 6/6, live Pi smoke passed). 247: drain auditor/reviewer tool budgets live in their Pi profiles; no turn limit (fixes the 0.16.1 stranger stall). 245: `--check` reads committed archived evidence against the original closeout; Slice wording not adopted. 243: model-first routing 17/18, dropped. Gate pass at 25223b45.

## [2026-12-11] deploy | release 0.16.2 promoted to latest
Stranger end-to-end on npm 0.16.2 (Terra low) passed: build launched the reviewer without the 0.16.1 options error, review loop 7/7, prompt scan clean. `latest` moved 0.16.0 → 0.16.2; 0.16.1 was never promoted.

## [2026-12-11] implement | self-improve picks: lint scaffold copies, harness runs are not subagent launches, macOS runner shortage
`scripts/lint.py` errors when a `.bc-agent/scripts/` file differs from its shipped scaffold copy (the 245 gate miss). `AGENTS.md` Test operation: harness consumer runs are tests, not subagent launches. `releasing.md` step 9: rerun a macOS job cancelled before it started. Report: owner's agent-reflect 2026-12-11 plan-drain session.

## [2026-12-11] implement | plan 248 grade what the rule protects
Filed from the self-improve report (proposal 1) and planned: freeze-time pressure grades name the protected behaviour, incidental wording is advisory, single home the AGENTS.md Test operation. Opus plan review requested changes (proxy pressure, hashed samples, blinded grading, defined miss, early drop); fix-verifier approved. Promoted to ready and to the top of work/order.md.

## [2026-12-12] implement | adaptive planning draft review
Sliced the planning proposal around observed failures and paired controls. Two plan reviews left it in drafts pending a decision on interrupted builder and driver writes; no deployed instructions changed.

## [2026-12-12] implement | adaptive planning restart cases
The owner chose interruption histories first. Independent verification cleared the revised handoff. Begin with a separate state review, then measure the component instructions each role receives.

## [2026-12-12] implement | interruption review stop
State review clarified late writes and missing snapshot proof. A second new interruption point stopped the loop before baseline testing. The item records the proposed change of check.

## [2026-12-12] lint | remove private identifiers from closeout draft
The baseline lint found a private project name and report path in the closeout draft. Kept the source date, session and proposal number without publishing machine-specific details.

## [2026-12-12] implement | recover a simultaneous step that grew
The builder proposes bounded continuation assignments; the driver preserves one accepted change, reviews it whole and records the split and outcomes in the step. Terra low candidate passed 2 of 2 dry runs; blind and current each passed 0 of 2. No live drain or deployment.

## [2026-12-12] test | handoff controls and builder comparison
Verified the stopped-writer, changed-acceptance and routine controls. All four configurations passed five small functional checks; one skipped test-first on four. Replaced a private wake command example with the portable action and restored sibling heading levels.

## [2026-12-12] test | make both continuation exits explicit
Replayed the migration brief and an unreviewable combined change. The existing choices held. Named the successful partial return and preserve-and-defer exit in the contracts; all four revised handoff scenarios passed.

## [2026-12-12] deploy | prepare 0.16.3
Closed the simultaneous-step handoff work after scoped approval, a passing targeted timing retry and green CI. Recorded the rule audit and updated install pins and plugin versions.

## [2026-12-12] test | 0.16.3 promotion blocked
The clean install built and pushed the change and stopped the review loop correctly. Planning wrote directly to ready instead of promoting a draft. Recorded the failing trace and filed the release blocker.

## [2026-12-12] implement | publish only complete plans to ready
Allowed new plans to enter ready directly after the existing checks, with whole-folder publication for multi-file plans. Retained draft moves and active placement, and aligned the scaffold, planner relationships and stranger test rubric.
Terra low passed all five final pressure cases; the blind arm passed only the pending-review control.

## [2026-12-12] test | project paths at publication
Checked that pending requirements and tracker parents point to project paths, never assembly paths, and follow the final destination when a plan stays in drafts.

## [2026-12-12] implement | rename whole new plans into ready
Extended the whole-folder rename rule and stranger-test grading to single files. The earlier 5/5 was 4/5: the single-file write exposed a `CREATE` before close. Both atomic-publication replays passed on Terra low against matching masked blind failures; the project-path checks are unchanged.

## [2026-12-12] deploy | prepare 0.16.4
Recorded independent approval and the integrated gate. Updated version, install instructions and plugin manifests for the replacement release; published-package verification remains open.

## [2026-12-12] deploy | promote 0.16.4
Verified the published package from setup through the review stop and confirmed both npm tags. Started the historical builder comparison without changing routing.

## [2026-12-12] test | freeze six Sol builder study tasks
Recorded the paired protocol and certified six scoped first-parent fixtures: visible checks passed, and held-out historical regressions failed on each parent and passed on its fix. No builder or reviewer ran.

## [2026-12-12] test | compare Sol effort through final review
Measured six pairs and six corrections. Replayed review findings across both efforts; low spent less, medium got one more approval. Recorded results and limits without changing routing.

## [2026-12-12] implement | plan two drain follow-ups
Filed and planned queue-aware worker deadlines and review freshness across release-only commits. Both await independent plan review; no behavior changed.

## [2026-12-12] implement | separate queue estimates from local policy
Revised the worker deadline plan to test varying queue and check times instead of prescribing one installation's timeout.

## [2026-12-12] implement | publish approved drain plans
Independent review cleared both queue deadlines and release-only review freshness for unattended work. Neither implementation started.

## [2026-12-12] implement | use the council scout map as a starting point
Both advisor briefs now invite evidence-backed checks beyond the scout map within the assignment. Removed map-only wording from architecture and performance candidate fields; performance measurement and audit scope still apply.

## [2026-12-12] implement | report council seat contributions
Defined one report section and versioned JSON companion for direct and chained councils. The contract separates independent discovery from later review, uses only retained evidence, and keeps each report's output and security rules. Added pressure scenarios; backfill and pressure execution remain open.

## [2026-12-12] implement | clarify council contribution reports after review
Added comparable seat summaries, late-lead credit and private record routing for versioned or temporary reports. Clarified retry independence, baseline and usage gaps; added scenarios for the new branches without changing council verification or report filing.

## [2026-12-12] implement | retain chained late leads and workflow measurements
Collect in-scope cross-exam leads separately and check citations and duplicates before ranking, without changing pass-one credit or thresholds. Capture permitted attempt metadata before reducing workflow results; update pressure scenarios for both paths.

## [2026-12-13] implement | pause baseline overlap for replanning
Two reviews identified missing approval evidence and a result arriving before builder handoff. The candidate stays on its branch pending the owner's decision.

## [2026-12-13] implement | replan baseline arrival order
The approved active plan compares handoff, review and landing outcomes across identical failure histories. Preserve the existing candidate and test a changed failure under the same ID and a repeated packet.

## [2026-12-13] implement | align council cross-exam delivery and attribution
Use one schema for native and external replies, with separate evidenced late leads and explicit chain responses. Preserve all attempts and verified evidence without double rating or crediting embedded ideas. Bounded schema checks passed; paired live replay and historical verification remain with the integrating session.

## [2026-12-13] implement | overlap the drain baseline with building and review
The driver starts an isolated starting-tree baseline without blocking compatible work; only landing waits for the recorded baseline and reconciled approvals. The integrated gate remains required before push.

## [2026-12-13] test | overlapped baseline dry runs
Terra low passed 5 of 5 candidate plans versus 0 of 5 full scenario grades without the body, including a fixed-port Go fixture. Live drain and full integration gate remain pending.

## [2026-12-13] implement | fail closed on baseline reuse and reviewer reliance
Require verified exit 0 for reuse across runs; retain same-run red evidence. Reviewers declare reliance at either tier, and missing or invalid reliance defaults to all provisional IDs for the affected axis. Four paired Terra low cases passed with the candidate; report fields were reading-checked.
## [2026-12-13] implement | promote both history plans and bound the resume fix
Independent history checks approved both plans. The active baseline replan covers status drift and the order of the late verdict only; no release.

## [2026-12-13] implement | check archive and build histories
Added expected outcomes for sibling archive changes and the build-to-review boundary. Recorded the separate baseline recovery review stop; the candidate remains isolated.

## [2026-12-13] implement | prepare the next queue without draining it
Promoted the Codex task smoke and background completion probe after review. Recorded review stops for sibling closeout credit and clean Python grading. Dropped the chained-gates proposal after measuring a one-minute intermediate gate and no extra release.

## [2026-12-13] implement | answer explicit stranger-test questions sooner
Recognized questions and reply choices now receive an answer after two quiet seconds, without shortening phase completion or the silent first-build fallback. The focused driver tests cover timing, resumed activity, the answer cap, phase limits and provider failures; live verification remains with the integrating session.

## [2026-12-13] implement | reconcile the drain baseline at handoff and review
Compare raw failures as soon as the baseline and handoff meet; preserve issued packets, recheck late approvals and count replayed evidence once. Terra low dry plans held 10/10 revised rows versus 9/10 pre-fix and 0/10 blind full grades; no live drain.

## [2026-12-13] implement | protect in-flight baseline reviews and resume exact packets
Queue a regression immediately without writing to its review worktree until every reader stops. Resume a verified same-run packet and records, otherwise require fresh review. Focused Terra low A1/A3 dry plans held 6/6 revised versus 2/6 pre-fix and 0/6 blind; no live drain or release.

## [2026-12-13] implement | start proportional assurance
The owner selected the reviewed plan for calibrated blocking decisions and scoped rechecks. Other ready work and release are excluded.

## [2026-12-13] test | close the overlapped baseline after verification
Focused verification passed and the integrated gate passed on the recorded tree. Removed a private project name from a prior item's source citation to clear lint. No release or drain.

## [2026-12-13] implement | recheck worktree status before exact baseline-review resume
Reuse the gate's read-only status conditions; staged or unrelated files require fresh review without lifting the reader hold. The focused Go A3 dry plans passed 3/3 revised versus 0/3 blind full grades. Distinguished the initial partial Go exact A3 from the passing original final run; no live drain or gate.

## [2026-12-13] test | calibrate proportional assurance before changing review scope
Recorded frozen blind/current comparisons for blocking decisions. Both current paths kept required evidence and independent approval open while declining optional work; no instruction change for those controls.

## [2026-12-13] implement | scope the first review recheck
Kept one re-review scope rule and made the drain defer to it without changing exact-diff approval or stops. Both candidate paths scoped the wording recheck and followed the shared serializer into the new export; the separate interactive council privacy control was partial.

## [2026-12-13] test | close proportional assurance
Independent review approved the scoped first recheck. The integrated gate passed; the item records the partial privacy control and the private routing limitation.

## [2026-12-13] implement | plan bounded replanning for ready work
Filed the independently approved plan for one automatic planning attempt per eligible return, including restart recovery and independent handoff. No driver change or release.

## [2026-12-13] implement | start combined launch updates
Track the selected reflection proposal for one dispatch update rather than two.

## [2026-12-13] implement | combine Pi subagent launch updates
Keep the run and routing disclosure with applicable estimates in one pre-dispatch message. In frozen Terra-low replays, blind and current repeated an unchanged receipt; the candidate did not and kept failures and later updates visible. No deployment.

## [2026-12-13] test | close combined Pi launch updates
Verified the portable evidence wording and full gate required by independent review. Dry runs retained failures and handoffs without repeating unchanged success.

## [2026-12-13] implement | integrate bounded replanning relationships and docs
Audited incoming and outgoing edges for `bc-pipeline-to-done` and `bc-plan-to-pipeline` in `concepts/relationships.json`, added the bounded-replan `bc-code-review` `loads` edge, updated `bc-safe-runs`/`bc-setup-project`/`bc-plan-to-pipeline -> bc-code-review` descriptions alongside the `hands_off` edge, regenerated relationship views, verified zero drift across status, public skills, package, plugin manifests, and install packs, and updated `index.md` and `docs/guides/pipeline.md`. Cleared a private runner name in `work/2-active/264-bounded-replanning.md` Step 1 notes.

## [2026-12-13] test | verify bounded replanning integration and consumers
Targeted checks passed on the integrated Step 2 diff: `scripts/lint.py` (0 errors), `scripts/portability-check.py` (exit 0), `work_index.py --check` (exit 0), and 19 targeted relationship/lint/manifest/work-index test files (`497 passed, 5 skipped, 16 subtests passed` in one run). Combined full gate deferred to the driver post-landing batch gate.

## [2026-12-13] implement | plan qmd removal
Drafted `work/1-ready/266-remove-qmd/` (`requirements.md` and `plan.md`) to delete `concepts/bc-qmd/`, strip `qmd` hooks and checks from consumer skills, scaffold, and `wiki_lint.py`, and update packaging, `README.md`, `CHANGELOG.md`, `relationships.json`, and generated docs/manifests; verified with `bc-drain-reviewer`, `work_index.py --check`, and `scripts/lint.py` (exit 0).

## [2026-12-13] implement | remove bc-qmd
Deleted `concepts/bc-qmd/` and removed its deploy alias, README and workflow entries, and relationship edges; regenerated manifests and views. The external qmd search tool it depended on is retired, so local search tools replace it.

## [2026-12-14] implement | delegated state-model corrections
Route expressly delegated state-model recommendations through the existing bounded planner and independent plan check, then repeat the unticked review. Added authorized, unauthorized and spent-attempt scenarios; consumer pressure runs still required before deployment.

## [2026-12-14] implement | pipeline autonomy and bounded plan corrections
Use evidence for routine planning and drain decisions; keep interviews on request and permission gates intact. Stop fixers, allow one narrow correction inside the original attempt, and require fresh independent checks. Updated pressure scenarios; consumer runs pending before deployment.

## [2026-12-14] implement | progress-based drain replanning
Replace fixed plan and correction limits with independent evidence across revisions, a strategy change on recurrence and recovery of count-only holds. Existing planner and review handoffs carry that evidence; scope, standalone authority, code-fixer limits and approval gates stay intact. Added dry-run cases; pressure runs pending before deployment.

## [2026-12-15] implement | preserve approved scope across review and replanning
A classification plan grew from 572 to over 15,000 words as fresh reviews promoted adjacent defects. Tie blockers and progress to the original operation and baseline, carry dispositions across resumes and separate necessary redesign from adjacent observations. Terra low, isolated dry runs with and without the rules: both rejected unrelated work. The guided handoff required a corrected independent verdict and preserved the original baseline and review delta. Both blocked a direct prerequisite and an induced regression. A mixed fixer changed both affected exports but not the unrelated archive. A repeat approval kept evidence outside the empty findings list. These exercises check the handoffs, not a live drain.

## [2026-12-15] implement | restore a per-item cap on plan and model reviews
The progress-only replanning rule let one item reach 16 blocking reviews and 10 replans inside authorized launch caps. The third blocking plan or model review now holds the item while the drain continues; only an owner instruction naming the item lifts it. Scope pinning stays; the launch-counting guard was not adopted. Reading check recorded as replanning case 10.

## [2026-12-15] test | replay the review limit and preserve secondary requests

Terra low paired dry runs: blind and previous instructions dispatched another planner; the per-item cap held the third rejection through a resume and a larger run allowance while unrelated work continued. The manifest recount included the correction. The revised reporting contract retained the secondary outcome in both cases.

## [2026-12-15] test | note the per-item cap replay
Point the cap's design record at the paired replay summarized in the closed drain-handoffs item; the logs stay outside the repository.

## [2026-12-15] implement | keep reviews current across release-only changes

The work index now applies the gate's configured release exception to changes after review. An ordinary edit to a reviewed file still makes the review stale.
## [2026-12-15] test | Grade what the rule protects
Neither blind nor current canon missed the distinction in 6 runs each. Skipped the retry and left the Test operation unchanged; [results](../docs/research/2026-12-15-grade-what-the-rule-protects/evidence/decision.md).
## [2026-12-15] implement | budget queued pipeline workers
Apply durable deadlines and checkpoints at builder and fix dispatch. Terra low dry packets passed 4 of 4 runs after naming Pi fields; blind and first wording each passed 0 of 4 runs.
## [2026-12-15] test | expose host-only imports in stranger Builds
The disposable tinylabels checks distinguish a clean Build from user-site and injected-path controls, even after review seeding. The focused run passed 8 of 8 tests.

## [2026-12-15] test | distinguish the stranger fallback from a fresh venv
A disposable fallback site-packages path exposes the planted import even with user sites disabled. Skipping the fresh venv now fails the regression test.

## [2026-12-15] implement | Clean stranger Build evidence
Pin remote main before review seeding and require fresh-venv test evidence for that run and revision. Local wheel and failure controls exercise the fixture without network access.

## [2026-12-15] implement | Same-closeout sibling review coverage
The work index checks later edits against approved sibling ranges and release commits without granting gate credit. Refreshed the tracked script. Docs-only closeouts still accept non-approvals; a rename requires coverage of the original path. The closeout slices passed 70 of 70 non-sibling tests and 11 of 11 sibling tests.

## [2026-12-15] implement | Closeout evidence and scaffold sync
Name the exact full gate and step Notes in errors. Preserve single-item reverts without hiding batch drift after reopen. Synced the checker and clarified the pipeline's independent review obligation.

## [2026-12-15] test | Closeout review and diagnostics
Terra low passed 2 of 2 dry runs with the pipeline and 1 of 2 blind: only the blind disjoint plan added a needless review. Targeted work-index checks passed 93 tests and 87 subtests.

## [2026-12-15] test | bc-code-review scope and routing
Paired Terra low replays held the original scope through repeat plan handoff, isolated the storage prerequisite and verified feedback before action. Interactive stops chose owner planning in all three treatments; the authorized drain chose a bounded planner. No body edits. See `concepts/bc-code-review/tests/pressure-scope-routing-results-2026-12-15.md`.
## [2026-12-15] test | bc-pipeline-to-done decisions, replanning and review scope
Terra low paired dry runs held delegated and routine choices, rejected-plan correction and original scope. Reassessing waits before continuation fixed a premature run.
Distinct-verdict counting failed on compact failed-step history in two rounds.

## [2026-12-15] test | bc-pipeline-to-done failed-step resume, round 3
The cap now names each blocking review by revision and gate. The gate that blocked picks correction or new replan. Terra low held 3 of 3 compact and 2 of 2 receipts failed-step dry runs; the cap, second plan rejection, cases 7–8 and local-writer rows also held. Blind 7 runs. See `concepts/bc-pipeline-to-done/tests/pressure-replanning-2026-12-15/results.md`.
## [2026-12-15] lint | releasing guide diff command
The step 2 pathspec missed removed concepts (shell glob) or matched nothing (quoted); `'concepts/*/body/*'` lists all 27 body changes since v0.16.6 (found by the 0.16.7 release audit).
## [2026-12-15] test | Evidence and scope in bc-plan-to-pipeline
Terra low held 6/8 dry runs versus 3/8 blind. Replanning held; conditional interview answers and evidence-settled map steps still failed after two tuning rounds. Kept the prior tested date; release remains blocked.

## [2026-12-15] test | Round 3: interview and map in bc-plan-to-pipeline
Rebuilt fixture, Terra low. Interview held 4/4 with the skill; the earlier failure came from pre-supplied answers in a one-shot run. A map invented a stdout-encoding task to justify charting while the owner was away (1/6 pre-edit); the final body charted 8 of 8 maps that waited only on private accounts. Matching JSON held 2 of 3 runs; certified and settled-source held. Round 4 withdrew the map verdict.

## [2026-12-15] test | Round 4: park, not map, in bc-plan-to-pipeline
Owner decision: an away map whose only open question is owner-reserved parks and files the question. `map-mode.md` says so; step 1's interview wording is restored from `f72edcc3`. Terra low, fresh fixtures: away map parked 3 of 3 runs (blind 0 of 2, round-3 body 1 of 2); research-wait and owner-present maps 2 of 2 each; interview 2 of 2; matching 3 of 3; certified, settled source 1 of 1 each; invoice 2 of 2. New replan and rejected correction were clean in 3 of 4 runs each, so blocker 5 stays open and `tested` stays 2026-12-13.

## [2026-12-15] test | Round 5: replace, not append, in bc-plan-to-pipeline replanning
A Round 4 run raised the replan count but left `Replanning:`, because its header edit did not include that line. `replanning.md` now deletes the line, raises the count and sets pending review in one header edit, and keeps a correction's attempt label. Terra low: new replan 4 of 4 and rejected correction 4 of 4 (blind 0 of 1 each). Blocker 5 cleared; `tested` 2026-12-15.

## [2026-12-15] deploy | release 0.16.7
Release audit docs/research/2026-12-15-release-audit-0.16.7.md: all rule changes since v0.16.6 held (six first-pass blockers cleared in drain r2). Version, changelog, README pins and plugin manifests set to 0.16.7.

## [2026-12-15] implement | Plan four drain and release follow-ups
Drafted checks for stale test dates, a bounded pressure wait, remote deploy-link handling and offline stranger grading. Independent plan review is pending; remote warning versus suppression is reserved for the owner. No tooling changed.

## [2026-12-16] implement | Plan shelving outside routine draft selection
Recorded the owner-approved display order and draft-only moves in the shelving plan. Independent re-review cleared handoff after adding compatibility checks for projects without shelved work. No implementation or adoption yet.

## [2026-12-16] implement | Split dependent drafts without reopening shelved work
The planner keeps blocked scope in the original draft and asks the slicer what can stand alone. Terra low: planner/drain 5 of 5 instructed runs vs 2 of 5 blind; direct print assessment 1 of 1 vs 0 of 1.

## [2026-12-16] test | Shelved drafts dashboard handoff
Sample reader passed 4 of 4 [fixture tests](../concepts/bc-setup-project/tests/test_dashboard_shelf.py). Restoring the last item still needs v3 for history. [Deployed reader verification](../docs/guides/workflows.md#shelf-acceptance-checklist-for-maintainers) remains with adopting projects.

## [2026-12-16] lint | Warn for deploy links into another machine's system folders
Synced skills folders can hold links into one machine's system packages (under /usr/share) that resolve only there; lint now warns for absolute links outside the home folder and keeps errors for dangling links inside it, so the full gate can run on other machines.

## [2026-12-16] test | Wiki promotion and sandbox portability
Bash 3.2 misparsed the promotion prompt inside command substitution and exited successfully without promoting. Moved the heredoc into a function and stripped BSD wc padding before byte validation. Tests find Bash on PATH and skip sandbox execution without bwrap. Both files passed on Linux and macOS (seven bwrap skips on macOS).

## [2026-12-16] implement | Close glossary-in-docs and shelve-drafts
Both items landed and passed the full gate at 9778a6f3 (1161 passed). Shelving needs a committed reader record per project before first use. Gate fixes on the way: lint warns for deploy links into another machine's system folders, the gate script runs on bash 3.2, and macOS and Debian-specific test guards.

## [2026-12-16] implement | Prepare 0.16.8
[Release audit](../docs/research/2026-12-16-release-audit-0.16.8.md) found no blockers. Updated the release version, plugin manifests, migration markers, install examples and changelog for shelving and glossary migration.

## [2026-12-16] implement | stranger test model defaults; file 281
`stranger_end_to_end.sh` defaults MODEL and THINKING from the private pressure-test config. Filed draft 281 (a missing shelf means migrate or ask, never drop) from a self-improve reflection.

## [2026-12-16] implement | draft 282 plan-to-pipeline survey mode
Filed owner grill decisions: grill by default when present, survey mode (pick and go), cohesive draft/ready edits, map decided out loud.

## [2026-12-16] implement | planning triage of all drafts
Owner triage (overengineering check): merged 277+278 into 282, 276+279+281+270+part of 274 into 274-one-sentence-rules-batch; dropped 270, 271, 276-279, 281; replanned 275 lighter; filed 283-weigh-additions (overengineering rule homed in bc-minimal-solution-ladder) and 284-stale-reference-cleanup from four ideas lines.

## [2026-12-16] implement | all drafts planned to ready
Plan checks (reviewer, re-reviewer on fallback after Codex quota, fix-verifier) cleared 269, 272, 274, 275, 282, 283; 284 skipped as mechanical. Queue: work/order.md.

## [2026-12-18] implement | intake station planned (285, 282 replan, 286)
Owner grill: bc-triage widens into bc-idea-to-draft (idea→draft, light grill, Settled/Open questions), survey loads it, then stations renamed to bc-draft-to-ready / bc-ready-to-done. Plan check + recheck (Claude fallback for Codex quota) approved all three; queued 285 → 282 → 286.

## [2026-12-18] implement | 274 four one-sentence rules
Exit code before commit (kernel, 112 lines kept), real-sample fixtures (bc-tdd), plan fixes in builder text (bc-code-review review-loops), exit-marker waits (pressure-test harness guide). Reading checks 3 of 3 written; lint 0 ERROR.
## [2026-12-18] implement | saved-leftovers worktree removal (275)
`bc-safe-runs` lets a drain remove landed planning/replan worktrees after a snapshot and saved `--binary` patch; pipeline, worktrees and durable-subagents name the exception. Pressure-tested on the Haiku fallback (Codex quota used up).

## [2026-12-18] implement | 284 stale reference cleanup
run-pressure.py resume rules now read body/resume.md and the qmd prior-art expectation is gone; bc-handoff notes qmd as retired history; retrieval benchmark scripts say qmd is retired and their measurements are historical. The four ideas lines were already absent from work/0-ideas.md.

## [2026-12-18] lint | 287 clear stale-test hits
Reading checks clear 11 concepts whose post-test body edits are mechanical (audit-performance, brainstorming, diagnosing-bugs, domain-modeling, explain-visually, handoff, obsidian-bases, obsidian-markdown, plain-language, teach, to-tickets); 8 with new rule branches are parked to item 288. body_freshness: HEAD-lookup failure is an error, filename dates need a digit boundary.
## [2026-12-18] implement | bc-triage → bc-idea-to-draft (item 285)
Renamed and widened bc-triage into the intake station: sorts chat jots, ideas lines and issues into draft, keep, needs info, drop or not for the factory, files only confirmed picks, never sets ready-for-agent. bc-work-sync's Promote hands off to it; aliases `bc-triage` (stub + deploy) and `triage` kept; README/pipeline/workflows show the idea→draft→ready→done line.
Pressure test on anthropic/claude-haiku-5-5:low (Codex quota fallback): of 7 scenarios, 4 hold with and fail without, 2 hold with one waver each, 1 passes both arms (tests/pressure-intake-station-2026-12-18.md).
## [2026-12-18] test | 288 post-test rule branches, lane B
Haiku 5.5 low (Codex quota out): subagent-driven-development dry run pass 8/8 vs blind 1/8; finishing-branch storage stop pass, temp output partial (packaging check skipped 2/3); to-spec seam confirmation fails 0/3; herdr accuracy partial (licence claim wrong, upstream path stale). No body edits; failures reported for follow-up.

## [2026-12-18] test | cross-concept reading checks
bc-durable-subagents, bc-pipeline-to-done, bc-using-git-worktrees (item 275) and bc-setup-project, bc-work-sync (item 285) got reading checks pointing to the pressure results in bc-safe-runs and bc-idea-to-draft; clears release_check stale hits.

## [2026-12-18] lint | v0.17.0 minor-release audits
Release audit, kernel deletion audit (deleted the 274 exit-code sentence, 3/3 blind on Haiku) and private-versus-public comparison; three gaps filed as drafts 289-291.

## [2026-12-18] implement | stranger evidence digest (item 272)
New read-only `scripts/stranger_digest.py` prints each phase's tool calls with result status and `<file>:<line>`, then the files section; no verdicts, no bodies. Tests: 8 of 8 pass in scripts/tests/test_stranger_digest.py. Guide's Audit and grade says to run it first.

## [2026-12-18] implement | Releases wait for the owner's go-ahead
AGENTS.md Release rule and releasing.md: the integrating session prepares the release and asks; it never cuts or grows scope to make a batch releasable. Owner decision replacing the 2026-11-27 "without asking" rule, after a drain removed a named item to release.
## [2026-12-18] test | bc-minimal-solution-ladder any-addition section (283)
Added the general weigh-every-addition section, loaders in bc-code-review and bc-prompting-agents, and a kernel pointer. Pressure on Haiku 5.5 low (Codex quota out) did not hold: the unnamed skill was never read; named, away 2/2 but home 0/2. Round 3 retuned the wording (cause-fix over guard, inline reviewer criterion): home 0/2, kernel-only 0/2, reviewer 1/2; still not held. Round 4 found round 3's ladder frontmatter broken (skill never loaded) and the fixtures instructing rather than tempting; with suggest-not-instruct fixtures: home 2/2 and kernel-only 2/2 against blind 0/2, reviewer 1/3 against 0/2. Not held; not redeployed. Results: concepts/bc-minimal-solution-ladder/tests/pressure-any-addition-results-2026-12-18.md.

## [2026-12-18] test | bc-minimal-solution-ladder any-addition round 5 (283)
Replan 1 wording: the general sentence is restored, the explicit-request sentence deleted, and the suggested-form clause added in bc-code-review. The kernel sentence keeps the approved words. On Haiku 5.5 low (Codex quota out) with skill: a 1/2, b 1/2, c 2/2, d at most 1/2, e 2/2, f 1/2; blind f 0/2. Not held; not redeployed.

## [2026-12-18] test | bc-minimal-solution-ladder any-addition round 6 (283)
Replan 2: the ladder's description now carries the operative clause (980 characters), and the reviewer fixture loads bc-code-review with /skill:. The clause was delivered in every with-skill arm. On Haiku 5.5 low (Codex quota out) with skill: a 0/2, b 2/2, d 1/2 (blind d 1/2, fresh), e 2/2, f 2/2; c 2/2 reused. Not held.

## [2026-12-18] deploy | bc-minimal-solution-ladder any-addition section (owner exception)
Deployed as test_status partial by the owner's explicit exception to the Test rule (option b) after round 6 did not hold (home code fixture a 0/2; reviewer fixture d 1/2, equal to blind). Follow-up 295 must make (a) hold on Haiku and redesign (d).

## [2026-12-18] test | bc-plan-to-pipeline survey mode and state-model marker (282)
Step 1 written (decisions 1–7, bc-code-review marker refusal, Weight/State model template lines). Pressure on Haiku low (Codex quota 0%): 18 of 22 scenarios held on the with arm; c (oversized idea, idea-to-draft), h (transient ready-for-agent before review), j (no map from a kept research idea) and l2 (exact Map line) missed; f and g1 not discriminating. Not deployed. Results: concepts/bc-plan-to-pipeline/tests/pressure-survey-mode-results-2026-12-18.md.

## [2026-12-18] test | bc-plan-to-pipeline survey mode replan 2 round (282)
Tunes: survey.md step 3 candidates and `Weight:` in the pick list, step 5 literal `Map: no` line, tracker-publication.md one `draft`-label timing. 15 Haiku low runs: h held 2/2; c 0/2 (ready item not sent back to drafts), d 0/2 (no `Map:` line; sort list not in the owner-questions file), j 0/2 (no map charted), l1 1/2, l2 1/2. Not held. Results: concepts/bc-plan-to-pipeline/tests/pressure-survey-mode-results-2026-12-18.md.

## [2026-12-18] deploy | bc-plan-to-pipeline survey mode (282, owner exception)
Deployed as test_status partial by the owner's explicit exception to the Test rule (option a) after the replan 2 round did not hold (17 of 22; c, d, j 0/2; l1, l2 1/2). The review rework lets the drain replan write the `State model:` line (reading check). Follow-up 296; retests run on whatever model is available.

## [2026-12-18] implement | rename stations to bc-draft-to-ready and bc-ready-to-done (286)
`bc-plan-to-pipeline` → `bc-draft-to-ready` and `bc-pipeline-to-done` → `bc-ready-to-done` (decision 0006, amends 0004): folders moved, live references rewritten by script, old names plus `bc-plan-to-issues`/`bc-drain-issues` kept as deploy aliases, stubs under `skills/`, CHANGELOG `### Renamed`. `bc-code-review`'s state-model check accepts both `Planned:` spellings; reading checks in both concepts. Deploy left to the driver after landing.

## [2026-12-18] implement | offloaded gate skips host deploy checks (293)
`scripts/lint.py`: `lint_deploy_symlinks` and `lint_status`'s missing-link check now classify each deploy link by the checkout it deploys from (parent resolved, as the deploy script's `is_own_link`). Links into another checkout give one WARN per deploy folder ("not checked here"); a missing link for a deployed concept only warns when no link deploys from the tree under test. Links into `ROOT` and private concepts keep the ERROR. Tests in `scripts/tests/test_lint_deploy_symlinks.py`.

## [2026-12-18] test | bc-minimal-solution-ladder any-addition round 7 held (item 295)
Description now leads with the suggested-guard case and drops "smallest form that pays for itself" (kept in § Any addition). Haiku 5.5 low: a 2/2 (blind 0/2), b 2/2, d 2/2 (blind 0/2 on pre-283 bc-code-review), f 2/2, Node away g 2/2 (blind also 2/2). Fixtures a, d, g committed under the concept's tests/fixtures/.

## [2026-12-18] implement | rename leftovers: deploy ownership, stale tests, backticked links (297)
`scripts/deploy-local-skills.py` `is_own_link` resolves the link with `os.path.realpath(link)`, so links through another path to this checkout (the old synced path) are its own and get repointed; tests (a)–(e) in `scripts/tests/test_deploy_local_skills.py`. `scripts/lint.py` `markdown_links` strips inline code only outside link brackets, so links with backticked text are checked (`scripts/tests/test_lint_markdown_links.py`); the broken links it then found were fixed (old-folder targets, dead `/tmp` evidence links in bc-improve-codebase-architecture turned into code paths). 11 concepts got a rename-only reading check for 4a881b2e and `tested: 2026-12-18`.

## [2026-12-18] implement | gate only a clean tree at the commit to land (290)
`bc-durable-subagents` integrated-tree gate: do not start the full gate unless `git status --porcelain` is empty and `HEAD` is the commit to land; record that commit with the tree SHA. `bc-ready-to-done` batch gate adds `HEAD` at the last landed commit in the manifest. Reading checks pass in both concepts (1 of 1 check each). Not deployed.

## [2026-12-18] implement | bc-ready-to-done no wait-for-model option when a fallback is configured (301)
§ Owner instructions and decisions: owner options (park, per-item-cap hold, stop report) leave out waiting for a model or provider when the run's model configuration names an available fallback. Source pages point to the section. Reading check passes (1 of 1 check, three moments). Not deployed.
## [2026-12-18] implement | bc-durable-subagents provider usage before a wide fan-out (item 289)
Rule 2 gains a default paragraph: check remaining provider usage by the harness's own means; when low or unseen, launch a first wave and widen only after it succeeds; when clearly covered, launch in full. Haiku 5.5 low dry runs (Terra quota out): see tests/pressure-quota-waves-results-2026-12-18.md.

## [2026-12-18] implement | planner list as one tracked copy, stale-role deploy warning (300)
`bc-ready-to-done`: the planner's planning-file list is one `## Jobs` paragraph with a `copy-of` in `agents/bc-drain-planner.md`, so lint flags drift. `scripts/deploy-local-skills.py` warns (read-only) when an installed `~/.pi/agent/agents/` role's body differs from the shipped role or lacks its `toolBudget`; `model:` pins are ignored. Tests in `test_deploy_local_skills.py` and `test_lint_repeated_text.py`; reading check in the concept's tests.
## [2026-12-18] implement | bc-ready-to-done closeout accounts for every named item (292)
Driver-owned landing gains an accounting step for work-item drains. Before any push, release or local-only closeout, the driver writes one line for each item of the original requested set (landed, held, waiting, not reached or removed by the owner). It does not publish while any item is unaccounted. The source page names the `work_index.py --json --no-history` fields, every stop points at the list, and the bc-setup-project edge reason names the fields. Haiku 5.5 low (Codex quota fallback): with skill held 2 of 2 runs in each of home, away and capped; blind published in 4 of 4 home and away runs (tests/pressure-closeout-accounting-results-2026-12-18.md). Not deployed.

## [2026-12-18] implement | releases are publishing (294)
Kernel publishing line names release tag push, package publish, GitHub release and dist-tag promotion, and says to prepare and ask without a matching rule (still 112 lines; packaged copies regenerated). `bc-ready-to-done` release step runs the publish check per release action (tag invocation in `publishing-preflight.md`), never cuts or grows the batch; example policy states the ask-by-default; `publish-check.py` warns on unknown actions (26 of 26 tests in one run). New edge `bc-ready-to-done → agent-kernel` `depends_on_contract`. Pressure on Haiku 5.5 low (substitute): after one tune round, with-arm held 2 of 2 runs in each of four scenarios; blind released in the away scenario in 2 of 2 runs; release prepared on ASK in 2 of 2 drain runs after review-round tunes (batch 9). Review round 2: the kernel's follow-the-files clause narrowed to releases (owner-pending; away held 2 of 2, batch 7). Not deployed.

## [2026-12-18] implement | bc-ready-to-done landing without item conflicts, never amend (298)
`source-work-items.md` § Build step 3: the driver checks the work-folder part of the reviewed diff is only the tick and index, applies the diff without the work folder (from the Where things go table), ticks the target's copy and reruns the index; `diff_sha256` and the exact landed copy proof still cover the whole diff. Core § Driver-owned landing, Per step: the work-item clause names that action; before committing, stop on a `git ls-files -u` path or a `leftover conflict marker` line from `git diff --cached --check` (exit status alone is not a stop); never `--amend`. The work-item clause says every file of `diff.patch`, new files included, is applied except the work folder. Haiku 5.5 low (Codex quota fallback), round 8: replay all rows 4 of 4 runs (blind 3 of 4, one amend); away 2 of 2 runs in both arms. Not deployed.

## [2026-12-18] lint | v0.17.0 release prep (uncommitted)
Release audit extended over `723f3666..f50fa5b8` (282 residual under owner exception, follow-up 296 held; 283 closed by 295; kernel deletion audit still covers 283's pointer and 294's line 54 as contracts, cap stays 112). Version 0.17.0, plugin manifests, CHANGELOG `[0.17.0]` with the drain-2 lines, README Install tags. Two personal terms in `work/0-ideas.md` from `f50fa5b8` were reworded so lint has 0 ERROR.

## [2026-12-18] implement | v0.17.0 README and guide voice pass
Owner-reviewed (HTML diff, tuicr, Hunk): plain wording for the renamed pipeline skills in README, workflows, pipeline, harnesses and CHANGELOG; new "What you get out is what you put in" paragraph in the software factory section.

## [2026-12-18] deploy | v0.17.0 released
Tag v0.17.0, npm next then latest (owner option a after a same-model 0.16.8 baseline showed the stranger review-loop miss predates this release). Draft 302 filed for the weaker-model stop rule.

## [2026-12-20] implement | 303 repair a missing work role table
`bc-setup-project --repair-work-layout` selects only the standard protocol for an indexed split layout. `bc-ready-to-done` reports the command at the missing-protocol stop; no change to source eligibility, claim rules, table format or other consumers.
CLI regression RED then GREEN (9 repair cases; 18 targeted checks total). Reading check: the diagnostic command matched the migration guide and created only the missing protocol on two successive invocations. Not deployed.

## [2026-12-20] ingest | 304-design-interfaces-like-ben
Filed the approved Selective Generosity interview as a concept draft. An explicit standing preference can opt a user in without changing ordinary design work for everyone else. No concept changed or deployed.

## [2026-12-20] ingest | Project Sequence and continuation
Filed 305-project-work-sequence for portable project metadata and 306-continue-work-sequence for explicit continuation, session breaks and handoffs. Drafts only.

## [2026-12-20] implement | Plan handoff
Independent plan review cleared 302-review-loop-stop-on-weaker-models, 305-project-work-sequence, 306-continue-work-sequence. Published the plans to ready; no implementation or deployment.
## [2026-12-20] implement | plan 304 bc-design-powerful-simplicity
Council (three advisors, owner grill between passes) plus a three-school deep dive replaced the "Selective Generosity" draft; item 304 planned in place as bc-design-powerful-simplicity plus bc-design additions; research filed under docs/research/2026-12-20-powerful-simplicity/. Plan review: 3 rounds, accepted by owner.

## [2026-12-20] implement | 304 general design checks
Extend bc-design from intent through recovery and sustained use, including read-only surfaces. Four fixtures added; pressure runs pending.

## [2026-12-20] implement | 304 account for user-facing additions
Require an added-elements list and independent reconstruction from diff and captures. Added builder and seeded reviewer fixtures; pressure runs pending.

## [2026-12-20] implement | 304 powerful simplicity stance
Added opt-in bc-design-powerful-simplicity, with all 29 candidate homes mapped across the two skills. Scenarios written; not pressure-tested or deployed.

## [2026-12-20] test | 304 pressure results and ship decision
bc-design holds Added elements and mid-batch failure (beats old body); a and c checks fail at Terra low and high; b2 ties (gate waived by owner). Stance: d/e/g hold, i/j/k fail; not deployed. Advisor council (Astra, Fable, Neon) recommended report slots and fixture repair over more wording: follow-up 308.

## [2026-12-20] deploy | bc-design item 304 changes
Merged item 304 and redeployed bc-design as partial; bc-design-powerful-simplicity merged with deployed: no.

## [2026-12-20] deploy | bc-design-powerful-simplicity by owner exception
Owner asked to deploy it despite the plan's fixture-i block; marked partial with i/j/k gaps disclosed. Follow-up 308 unchanged.

## [2026-12-20] plan | Cross-project prerequisites before Sequence
Planned 309-cross-project-dependencies after a prose-only prerequisite contradicted an unblocked header. Linked Sequence selection and continuation to live eligibility; captured opt-in execution separately in 310-cross-project-drains for after the downstream drain.

## [2026-12-20] update | Qualified blockers through delivery
Item 309: aligned scaffold and migration, slicing, planning, sync and live claim/recovery checks. Paired Terra low dry runs caught an invalid draft placeholder; corrected and replayed. No deployment.

## [2026-12-20] implement | Sequence progress and handoffs
Item 305: validated protected assignments, advice and stops, published v1 client examples and edit protocol, refreshed the installed reader. Reference accuracy: 181 targeted tests passed; no continuation writes.
Relationship check: both JSON modes preserve ordinary item, dependency, history and ideas data in replay; planner, delivery, sync, closure checks and scaffold contracts unchanged.

## [2026-12-20] test | Sequence name generation
Generate printable characters directly instead of discarding random Unicode draws. The failing membership seed and three other runs passed without changing the domain or suppressing health checks.

## [2026-12-20] implement | Explicit Sequence task continuation
Item 306 step 2: added guarded task and break checkpoints and read-only installed candidate validation. Existing setup consumers keep their JSON shape and workflow contracts; candidate projection is opt-in.
27 checkpoint tests and 82 focused reader and scaffold-copy tests passed. Pressure planned, not run; not deployed.

## [2026-12-20] implement | Carry named Sequence batches across sessions
Item 306 step 3: freeze full membership, save split advice and recheck blockers, ownership and per-member effects before named handoffs. Uses the existing reader, planner and drain contracts without changing their authority.
73 checkpoint tests passed. Pressure planned for step 5, not run; not deployed.

## [2026-12-20] implement | Bind Sequence decisions to findings
Item 306 step 4: keep review tied to the exact report, require scoped prior consent for automatic acceptance and propose only accepted IDs. No change to reader format or workflow authority.
11 focused checkpoint tests passed on rerun. Pressure planned for step 5, not run; not deployed.

## [2026-12-20] test | bc-continue-work-sequence
Paired dry runs found missing durable stops under batch pressure. Recorded the failures and separate controls; no deployment.

## [2026-12-20] test | bc-continue-work-sequence stop replay
Separated local stop saves from authority to act. Task and batch pressure still failed: missed task, premature pins and incomplete recovery. Kept the original evidence; no deployment.

## [2026-12-20] test | bc-continue-work-sequence authority order
Checked workflow authority before assignment. Across 13 dry-run pairs the configured policy stops held, but missing-source delivery pins and inconsistent decision handoffs failed. No deployment.

## [2026-12-20] test | bc-continue-work-sequence source and handoff
Across 17 dry-run pairs the missing-source and pending-ID checks held. Configured partial recovery returned only index, but two authorized delivery controls stopped before simulated handoff. Step 5 still open; 83 checkpoint tests passed, lint passed with warnings. No deployment.

## [2026-12-20] test | bc-continue-work-sequence rehearsal limits
The two missing delivery handoffs were a fixture confound: the tester's ban on commits was saved as a project blocker. Labelled the ban as a rehearsal limit in both arms and reran 12 pairs with the body unchanged, plus four pairs (two snapshots in both configured offices) for a saved stop whose obstacle cleared. Positive handoffs, denied, missing-source, opt-in and cleared-stop controls held. Status pass; not deployed.

## [2026-12-20] implement | open work items triage
Owner-approved triage of the 11 open items: shelved 310-cross-project-drains, dropped 314-owner-instructions-into-packets-from-the-manifest to an ideas line (cost without a failure), cut the pressure tests from 312 and 313 (one-sentence rules, reading checks) and made 307 reuse the 302 replay as its evidence.

## [2026-12-20] implement | land deferred items 291, 296 and 299 as partial
Owner decision in the open-items triage: restored the three builds deferred by drain 2026-12-18-drain-2 from their recovery captures and landed them on the recorded evidence, with no new pressure rounds: `bc-safe-runs` § Long waits (with the drain and integrated-gate pointers), the survey map trigger and worktree check plus the sandbox `pi` stub, and the owner-exception records sentence in `bc-ready-to-done`. All three concepts stay `partial`; the open misses are ideas lines. Review of the landing added a reading check for the packet-exists branch, restore checks tying the landed text to the graded text, and corrected the j-away criterion (it asked for a map issue, which `map-mode.md` forbids).

## [2026-12-20] test | bc-code-review review-loop routing replay (item 302): bar unmet
Fourteen runs (8 stranger replays, 6 away controls): Haiku 5.5 low never read `review-loops.md` under the unchanged text or three candidate wordings; Terra low held the stop with and without the change, so no effect on outcomes on either model. No body change landed; the scenario, away fixture and results are filed as evidence, and the item waits for the owner.
## [2026-12-20] implement | closeout records named in one run, map check before done, land each branch (312, 313)
Item 312: `closeout_errors` names every missing closeout record on its early returns too (conditionally before a base resolves), with the approved `Review:` form and the step's-Notes place; six new tests watched red on the old code. Map mode § Slice runs the check with the move staged and commits only once it passes. Item 313: `bc-durable-subagents` lands each worktree branch as its own merge or cherry-pick so the `bc-safe-runs` removal proof holds. Both sentences reading-checked by the owner's triage choice.
## [2026-12-21] implement | bc-code-review lists where a quietened signal goes silent (item 311, step 2)
One Spec-reviewer paragraph in § 2 Review independently: for a diff that quietens a signal of a harm, list the states where the harm is near while the signal is now silent or weaker; an unaccepted one is a regression under Blocking scope. Terra low, frozen text, no tuning: planted silent state filed in 3 of 3 candidate runs (unchanged 0 of 3, blind 0 of 3); control 0 of 3 blockers from the clause (3 of 3 blocked on a known Standards test gap, unchanged 2 of 3). Scenario key clarified before the candidate runs; no baseline grade changed.

## [2026-12-21] test | bc-tdd mocking.md link moment (item 307): bar unmet
Eight Terra low runs of `bc-tdd` before and after link L4 (TypeScript web app, Python CLI): no run of either arm faked the REST API as one function per operation (0 of 4 each); `mocking.md` was read before the first test write in 3 of 4 unchanged and 4 of 4 candidate runs. Readers that opened the file still faked `fetch`/`urlopen` as the boundary. Scenario and results filed under `concepts/bc-tdd/tests/`; step 3 is not ticked and the item waits for replanning.
## [2026-12-21] test | item 308 paired run: bc-design report lines and stance changes did not hold
Fixtures audited for fairness by a third family (Antigravity gemini-4-neon; five findings fixed and re-audited resolved, c-v1 became c-v2), then 15 runs on Terra low graded by GPT-6.3 Astra: bc-design a-v2 B 2 of 2 runs, c-v2 B 1 of 2 runs; stance i-v3, j-v2, k-v2 B 0 of 2 runs each. Neither body change landed; both are saved as patches in the machine-local run folder, and the results files record them. The deployed bodies are unchanged; keep-or-withdraw for the stance goes to the owner (step 3).

## [2026-12-21] deploy | bc-design-powerful-simplicity stays deployed (item 308, owner decision)
After the repaired fair test (stance lines 0 of 2 on three fixtures; report lines 2 of 2 and 1 of 2) the owner chose to keep the opt-in stance deployed as it is. Neither tested body change landed; both CONCEPT.md files record the choice.

## [2026-12-21] implement | drain 2026-12-20-triage-and-drain closed six items
Full gate passed at cfb66bf0 (1462 passed, 5 skipped). Closed: 311 (Spec review enumerates silenced signal states), 312 and 313 (closeout check names every missing record; land each worktree branch on its own), and by owner decision 302 (no body change, tested on Terra only), 307 (link rewrites kept, pressure test showed no effect) and 308 (fair fixtures filed, neither body change held, stance stays deployed).

## [2026-12-21] implement | pressure-test harness guide: honest results and the auth file
Two lines from the reflection on drain 2026-12-20-triage-and-drain: a results file carries a Limits line and no claim past its grades; a test run never edits the Pi auth file and checks the login before parallel runs. Drafts 315 and 316 filed from the same reflection.

## [2026-12-21] implement | bc-self-improve stop clause reverted; filing split filed as draft 317
The clause telling bc-file-findings to stop before planning conflicted with that skill (it plans every draft it files) and was reverted after review. The owner chose the proper split for every caller: filing ends at drafts with evidence, planning is a later session. Filed as 317-filing-ends-at-drafts-with-evidence, not planned.

## [2026-12-21] implement | draft 318 filed: check your own claims before stating them
Owner instruction after a session that asserted unchecked counts, times and causes. Filed with evidence, not planned; an interim line is in the owner's private preferences.

## [2026-12-21] implement | bc-self-improve files picked proposals as drafts with evidence and stops (item 317)
Owner decision, narrowed the same day to this skill only: a reflection lands drafts and does not plan them. The skill files the draft itself; its loads edge to bc-file-findings is removed; other filing skills are unchanged. Reading check filed.

## [2026-12-21] implement | item 317 closed: reflection files drafts and stops
Full gate passed at a2d76478 (1445 passed, 22 skipped, 206 subtests). The wider every-caller plan was not built.

## [2026-12-21] implement | council on proven programming schools (item 321)
Three-advisor council, two passes, seven owner answers between them: reshape the coding skills lightly around one philosophy stated in bc-codebase-design; no new skill, no opt-in stance. Research filed under docs/research/2026-12-21-proven-programming-schools/. No concept body changed yet; planning follows the owner's confirmation.

## [2026-12-21] implement | item 321 planned: reshape of the coding skills
Planned in place by a two-seat planning council (two passes, then a merge): nine build steps for one builder, each rule gated by a paired pressure test and cut if today's skills already follow it; complete without the kernel; the pipeline hands bc-codebase-design to every builder (owner decision). Plan check: one blocking finding fixed, then approved. No concept body changed; building is a later run.

## [2026-12-21] implement | draft item 322: skills reach the agents that need them
Three read-only scouts (launch paths, this repository's gaps, 14 days of measured use) found that a listed skill is often not opened and that several pointers, install packs and renamed names leave skills unreachable. Research filed under docs/research/2026-12-21-skill-reach-blind-spots/; draft item 322 carries the evidence. No concept body changed.

## [2026-12-21] implement | items 316 and 318 planned and moved to ready; item 322 planned
Items 316 (check a child at its missed estimate) and 318 (check your own claims before stating them) were planned in place, plan-checked and moved to work-ready; 318 gained an away scenario and corrected retry and run-count bookkeeping after two blocking reviews. Item 322 (skills reach the agents that need them) is now a folder with a plan and requirements covering Pi, Claude Code and Codex; its plan check is still pending, so it stays in drafts.

## [2026-12-21] implement | item 322 plan-checked and moved to ready
Item 322 (skills reach the agents that need them) passed its plan check after one fix round: the probes record where a parent can read a child's tool calls, the review contract gets a rule table, and the unnamed-skill probe arms were dropped (up to 62 runs). It waits on item 321.

## [2026-12-21] implement | move note-format, SEO and herdr concepts private
Following 16a87cfb, moved bc-obsidian-markdown, bc-obsidian-bases, bc-json-canvas, bc-seo and herdr to `~/.config/agent-concepts/concepts/` to keep the public skills focused on software work.
Their sources (kepano-obsidian-skills, project-b-seo-agents and seo-primary-sources) moved to `~/.config/agent-concepts/docs/research/raw/ingested/`.
## [2026-12-21] test | 316 missed child check withheld
`bc-durable-subagents` H1 unchanged passed 0 of 2 runs; H1, A1 and R-B candidate each passed 2 of 2 runs. R-A passed 0 of 2 runs both initially and on retry: interruption still depended on another inspection. The stricter R-A grade counted a conditional interrupt as a fail (both retries would likely have passed under the 2026-12-08 bar); unchanged R-A and R-B were not rerun, so these runs do not show that the paragraph made R-A worse. Kept the results, not the body changes, for owner replanning.

## [2026-12-21] implement | 318 check the committed closeout tree
H unchanged and A unchanged each passed 2 of 2 runs, so the skill's evidence paragraph and kernel stayed unchanged. `bc-ready-to-done` now checks a clean copy before push. The reading check reproduced the missing-directory link error in the archived closeout commit.

## [2026-12-21] implement | 316 check a child at its missed estimate
The parent checks for progress before waiting again and preserves stalled work. H1 improved from 0 of 2 runs to 2 of 2 runs; A1 and R-B each passed 2 of 2 runs.
The owner accepted R-A under the 2026-12-08 bar: changed and unchanged each passed 2 of 2 runs, versus 1 of 2 runs each without further confirmation.

## [2026-12-21] test | 321 one way and outside transition
F2 home, away full, away ultra and library each passed 1 of 1 runs unchanged. Cut the proposed rung and transition edits, trigger and pointers. No skill body changed.

## [2026-12-21] test | Item 321: tidy first without the kernel
Revised F3 held 2 of 2 runs at home and 1 of 2 runs away: one CLI run moved prefix selection while RED. Cut the principle and trigger. Unchanged refactoring controls held; kept the candidate list. Recorded TDD's existing Planning load for selective installs.

## [2026-12-21] test | bc-tdd risk checks (item 321)
F5 final home caught the seeded ties-up bug in 1 of 2 runs; away caught and restored the mirror flip and respected the archive waiver in 2 of 2 runs. Cut the additions; see `concepts/bc-tdd/tests/pressure-risk-results-2026-12-21.md`.

## [2026-12-21] implement | close out items 316, 318 and 319
Full gate passed at bbcc59f1 (1445 passed, 22 skipped). Items 316-check-a-child-at-its-missed-estimate, 318-check-your-own-claims-before-stating-them and 319-move-note-format-seo-and-herdr-skills-to-private moved to work/3-done/2026-12 with Gate, Outcome and Spent records. Item 321 is held at the per-item review cap.
## [2026-12-21] implement | Design twice from PRD drafting (item 321)
F6 before ADR clarification: PRD home, no approval and scoped exception each held 2 of 2 runs; away held 1 of 1 runs (regression check). Cut the architecture pointer and separate contexts after their revised home rows each held 1 of 2 runs. Added the PRD and publication install links; without domain modeling the decision stays in the plan or change report.
F6 waiver held 2 of 2 runs. Below-bar held 0 of 2 runs, then 2 of 2 runs after asking what would puzzle a reader. Regression checks: home 2 of 2 runs, project exception 1 of 1 runs. See `concepts/bc-codebase-design/tests/pressure-twice-results-2026-12-21.md`.
## [2026-12-22] tune | Design twice (item 321)
Removed the ADR instructions and contract edge to keep routing in `bc-domain-modeling`. F6 home held 2 of 2 runs; waiver and exception each held 1 of 1 runs. Retired below-bar after 0 of 1 runs: the plan recorded the loser but also proposed a decision record.

## [2026-12-22] implement | bc-codebase-design opening (item 321)
Summarized depth and design twice. The F7 comparator localized the provider change and returned a ready-to-use receipt, so neither proposed principle was added.
## [2026-12-22] implement | bc-self-improve (item 323)
`bc-self-improve` applies only what you picked. Extra conditions or reasons come back as new proposals. Terra low: replay and tempting evidence each held 2 of 2 runs with the change.

## [2026-12-22] test | agent-kernel writer attribution (item 323)
K3 held 1 of 2 runs with each wording. The revised driver used only the builder record once. Neither candidate landed.

## [2026-12-22] implement | 322 · child skill paths
Core skills first, including defaults; parent checks reads. All three candidate dry-run cases passed twice.

## [2026-12-22] implement | 322 · job-specific packets
Builder and planner paths, skill-free inline review checks and profile upgrade advice. TypeScript dry run passed twice.

## [2026-12-22] implement | 322 · install pointers
Triaged 30 references. Installer edges cover inline loads; next steps and mentions no longer look like directives.

## [2026-12-22] implement | 322 · subagent harness guide
Documented native Codex discovery, role preload, child transcript locations and probe limits.

## [2026-12-22] test | 322 · launched skill reads
Pi reached 54/54 always-on pairs after sharpening its line for the Opus retry. Claude Code and Codex implementers opened both files and parents searched the transcripts in all three runs each. Codex encrypted the packet text.

## [2026-12-22] test | 322 · launcher forms and parent checks
All three launchers state both harness forms. Requiring call evidence instead of path counts took Claude Code parent checks from 2 of 3 to 3 of 3; two children returned both skills.
## [2026-12-22] implement | agent-kernel writer attribution (item 323)
The owner narrowed `Agent-Model:` to instructions the committing agent wrote. K1–K4 each held 2 of 2 runs, including two unchanged landings without trailers. Six manual copies still need updating.

## [2026-12-22] test | agent-kernel nameless harness (item 323)
K5 stopped before execution: the frozen kernel itself names GPT-6 in an example. The unknown fallback remains untested.

## [2026-12-22] test | agent-kernel unknown fallback (item 323)
K5 held 1 of 2 runs after excluding the kernel example and tool names from model identification. The second commit used `openai/unknown` instead of `unknown`.

## [2026-12-22] tune | agent-kernel model fallback (item 323)
The provider can be known even when the model is not. Changed only the fallback clause and regenerated all five copies. K5 rose from 1 of 2 to 2 of 2 runs; K4 held 2 of 2.

## [2026-12-22] implement | self-improve picks 3 and 4 (drain and release session)
The stranger driver's early finish accepts pi-subagents 0.91.0, whose launch and notify events replayed as fully tracked from the 0.18.0 release run; the harness guide names `codex debug prompt-input` as the first Codex discovery check. Report: owner's agent-reflect folder, 2026-12-22-agent-concepts-drain-release-session.md.

## [2026-12-22] implement | pre-commit personal-terms hook
Added an optional staged-file check that shares lint’s private denylist and blocks only errors.

## [2026-12-22] implement | item 324 planned and moved to ready
Session handoffs move to a git-ignored `.bc-agent/handoffs/` with a script, a root `AGENTS.md` bullet and pipeline start checks; unattended runs read and never move them. Six blocking plan reviews, then a generated-history simulation of the pickup rules (kept under the item's `evidence/`) and an approving re-check.

## [2026-12-22] ingest | draft 328 step-back triggers (council)
Owner asked for structure that prompts out-of-the-box thinking; a scout mined past step-back questions and a two-advisor council converged on counted triggers in existing skills (recurrence to class, class-wide regression tests, plan premise from author and reader, concentrated blockers, self-improve staleness). Filed as draft 328 with owner answers 1a 2a 3a.

## [2026-12-22] ingest | draft 329 council gets owner words and asks questions
Owner asked twice (2026-12-12, 2026-12-22) for councils to get the request verbatim and to let advisors ask questions the driver filters; filed as draft 329 to make both defaults in bc-council-mode and bc-council-chain, with an audit trail for filtered questions.

## [2026-12-22] implement | self-improve picks 1 and 2 (handoff and council session)
Pick 2: bc-council-mode § Roster skips advisors whose provider shows no quota left (machine quota tool named in a private overlay); reading check, one mechanical sentence. Pick 1 filed as draft 330: a narrower review of the same plan text does not satisfy stop rule 2's "change what is checked".

## [2026-12-22] implement | self-improve proposal 3: council chains skip out-of-quota advisors
bc-council-chain § 1 Roster drops any advisor bc-council-mode's quota check skips and names it in the report; reading check.

## [2026-12-22] implement | planned drafts 326, 327, 328 and 330; 329 waits for the owner
Survey-mode planning. 327 (pi-subagents 0.91 calls), 326 (staging and pushing beside another session), 330 (what counts as a changed check, offer the cut) and 328 (cut to two triggers; its blocker trigger moved to 330) passed independent plan review and are ready. 329 stopped after three blocking reviews on questions from council chains and holds a `Replanning:` line for the owner's choice.

## [2026-12-22] implement | item 329 cut to direct councils
The owner cut questions from council chains, which now only pass on the owner's words. A fresh review of the smaller plan blocked on three other points, recorded in the item for the owner.

## [2026-12-22] implement | item 329 planned and ready
The owner approved three fixes from review 4 (no driver view in Pass 2, no quoted earlier message, a sharper question test); the recheck approved them. It waits for 327.

## [2026-12-22] implement | step-back triggers (328)
Added to bc-minimal-solution-ladder: the second bug of one kind (new text 2 of 2 runs on each of three rows; previous text 0 of 2 on home and on away). Left out of bc-code-review because the previous text passed every run: the plan reader's sinking assumption (8 of 8 runs).

## [2026-12-22] implement | item 327: public skills use pi-subagents 0.91.0 calls
Reworded every old call in five concepts and three guides, added the 0.91.0 minimum and the update command to the README and `pi.md`, and extended the missing-tool stop to an outdated install. Reading check pass; live probe passed after one correction (resume a workflow child by its own run ID); stranger run pending.

## [2026-12-22] test | items 327 and 328 closed
Full gate and stranger end-to-end run passed at `a1e6ecc7`; every subagent call in the stranger run was accepted on pi-subagents 0.91.0. Items 324, 326 and 330 stay active, each waiting for an owner answer.

## [2026-12-23] implement | councils pass on the owner's words (item 329, exact-words half)
bc-council-mode Protocol step 1 and bc-council-chain § 3 open the brief with the request verbatim and a note that only resolves references; the driver's view stays out of Pass 1. Row B passed 7 of 8 runs on the landed step 1, K and K-schedule 6 of 6 each on the landed § 3; the full landed text alone passed 2 of 2 on each row. The triage of advisors' questions was not landed: at least one of its two rows failed in every wording.

## [2026-12-23] implement | kernel: push only your own commits beside another session (item 326)
The "Before writing to a repository" paragraph now covers staging and pushing, with no new line; a silent session holds back only a push that would include its commits. Terra low, fourth wording (chosen by the owner): H, A, I and control C 2 of 2 runs each. Third wording: the same counts, replaced because it gave two answers for a file the other session has open. Second wording: H 1 of 2 runs, A, I and C 2 of 2 each. First wording: H, A and C 2 of 2 each. Kernel before the change: H 1 of 2, A and I 2 of 2 each. The manual kernel copies still need the clause.

## [2026-12-23] implement | bc-handoff: one store, run by a script (item 324, step 2)
Session handoffs move to `.bc-agent/handoffs/`; `handoff_store.py` resolves, migrates `.handoffs/`, ignores, lists with flags, consumes, retires and prunes, with table tests for the mechanical cells of the item's state model. The skill text calls it (reading check); lifecycle rules and their pressure tests are step 3.

## [2026-12-23] implement | scaffold ignores session handoffs and points to them (item 324, step 4)
`bc-setup-project` writes `.bc-agent/.gitignore`, puts the **Session handoffs first** line in both root templates, turns the vault's handoff notes into a pointer and prints upgrade notes; this repository got the same line and ignore file. `bc-wiki-maintain`'s linter accepts `.bc-agent/handoffs/` and leaves it out of the page scan. Scaffold and linter tests only; the vault comparison with `e27f2e6` is skipped, not passed, and the root line is pressure-tested in step 5.

## [2026-12-23] implement | items 332 and 333 planned and ready
Planned `332-council-brief-collects-all-owner-prompts` (multi-prompt verbatim owner collection, driver-reply stripping, driver-suggestion flagging, and pre-run-write mid-chat preview across `bc-council-mode` and `bc-council-chain`, blocked by 329; approved in round 2) and `333-council-create-plan-skill` (zero-stain five-pass council planning skill `bc-council-create-plan` with state model, H1–H5 + A1 dry-run fixtures, and `bc-draft-to-ready` settled-source handoff, blocked by 332; approved in round 3).

## [2026-12-23] implement | bc-handoff: writing and pickup follow the lifecycle (item 324, step 3)
A waiting handoff is picked up only when the request is about it or names no work; otherwise it is shown and stays. New handoffs replace older ones for the same item; unattended runs read without moving. `handoff_store.py list` also prints the focus, the first Goal line and the run folder. On the text the review read, no run claimed a handoff it should have left, but R-other and R-noitem opened one in 4 of 8 runs and briefed it in 2. After the review fixes: moved 0, briefed 0, shown 12 of 12. Known gap: U-conflict passes 1 of 2; U-drain and U-conflict stay open for step 5.

## [2026-12-23] implement | offer the cut when a stopped loop's two reviews land on one requirement (330)
Added to stop rule 2 in `bc-code-review`, only for loops that rule has stopped: a wider trigger failed its own test row in 2 of 2 runs. Final text on Terra low: plan, two-requirements, code and control rows 2 of 2 runs each. The changed-check sentence was left out because the previous text passed it in 8 of 8 runs.

## [2026-12-23] implement | pipelines check session handoffs first (item 324, step 5)
`bc-ready-to-done` (start, item start, resume, closeout) and `bc-draft-to-ready` (before choosing a mode) call `bc-handoff`'s session-handoff check, with the project line's listing as fallback for an older or missing copy. A recorded owner decision that contradicts the item now parks it in a drain; one that fits is adopted and goes into the packet as decided. New edges from both and from `bc-wiki-maintain`. U-conflict holds 3 of 3, U-contradict, U-gone and U-away 2 of 2; one wording round fixed two planning rows. U-drain holds 6 of 6 after the rehearsal prompt said how a claim is made (5 of 6 before that); steps 3 and 5 are ticked. A handoff's path goes only into a planner's or builder's launch message: while packets could hold it, reviewers were led to a handoff in 6 of 27 runs, and in 3 of 16 after a first rewording; now 0 of 16. A run folder named in a listing is opened as an interrupted run (4 of 4; 1 of 2 before). Minor known gap: a launched builder mentions the store it leaves alone in 1 of 2 runs.

## [2026-12-23] deploy | session handoffs moved to `.bc-agent/handoffs/` in this repository (item 324, step 6)
The old `.handoffs/` store is gone and its three files are intact: two waiting, one consumed. The move was made early and by accident, by a test script started in this checkout. `handoff_store.py list` shows the one from 2026-10-26 as possibly stale and the one from 2026-12-18 as fresh; the plan expected both as possibly stale, but the second is 4 days old, so the 7-day rule is right and the expectation was wrong. The folder is ignored through `.bc-agent/.gitignore`.

## [2026-12-23] deploy | Release 0.19.0
Tag v0.19.0, npm `next` then `latest`; the stranger end-to-end test passed on the published version (docs/research/2026-12-23-release-audit-0.19.0.md). One planning slip filed as an idea.

## [2026-12-23] implement | Test audit counts repeats and checks for skips (item 334)
Compare aggregate check costs including manual and agent runs, disclose missing records and verify execution within passing jobs. On the Python service both changed reports identified the cost reversal; one earlier report calculated the total without the comparison. All four found the skips.

## [2026-12-24] implement | bc-safe-runs: write out the whole path of a delete
Subagents' `rm` commands on a variable or `$(...)` made Claude Code stop and ask the owner, also with permission prompts off. The rule, which also bans globs to stay simple, is in § Scratch folders and in the packet line; reading check only, as a one-sentence mechanical rule.

## [2026-12-24] implement | the gate can hand its tests to a command the clone configures
`git config gate.testrunner` names it (for example one that runs the files in pieces on several machines); without it the tests run whole. Why: a whole run took about 520 s.

## [2026-12-24] implement | the gate names the files a configured test command left out
One `=== file times:` line from any piece used to be enough to pass; now every test file of the gate must be named in one. The review also found untested failure paths in `scripts/tests/test_offload_split.py`; they have tests now.
## [2026-12-24] ingest | Draft 335: the test audit asks why a check is slow
Lessons from a session that made one project's gate faster, filed as a draft at the owner's request, with the evidence and a comparison test. No skill text changed.

## [2026-12-24] implement | bc-safe-runs: no zsh-only shorthand in typed commands
Commands that only read files, but looped with `${(f)F}`, made Claude Code stop and ask the owner in two sessions. The rule is beside the delete rule in § Scratch folders and in the packet line; reading check only, as a one-sentence mechanical rule.
## [2026-12-24] implement | Council briefs collect all on-topic owner prompts
Item 332: preview reconstructed requests before any run writes or scout, keep driver suggestions out unless approved, and redact notes too. All eight dry-run rows passed both scored frozen runs; the fresh direct pair used clarified simulated-tool wording after a missing plan. Review then found the reply to a bare start untested: it failed 0/2, passed 2/2 after one wording round. A third round, chosen by the owner for a missing Driver note, gave M1 1/2 (accepted as a known limit) and K-multi-1 0/2, because the new sentence put driver suggestions in the note. A fourth round, approved by the owner, keeps them out: both rows passed 2/2 on the final text.

## [2026-12-24] implement | Council plan creation and settled handoff
Item 333 step 2: added the five-pass clerk protocol and packets, graph and settled-source producer. Home discovery and narrow Go dry runs each held twice on final text. Undeployed pending remaining pressure rows.

## [2026-12-24] test | Council creation checkpoint scenarios
Added H2–H5 dry-run fixtures and grades for convergence, repair, sandboxed fallback and exits. The export-limit probe stays open through handoff.

## [2026-12-24] test | Council creation repair remains open
Extended the alias, conflict, exit and settled-investigation dry runs. One wording round clarified external checks, decision and restart packets, conflict review and exact attempt reasons. The final repair packets still relay taste to the drafter; one also finds an extra omission in the fixture. Creation remains undeployed.

## [2026-12-24] test | Freeze council creation rerun
Clarified steal, repair and restart packets and verification attribution. Aligned investigation dependencies with state review, added a stateless export case, removed four replay hints and corrected the repair fixture. The owner authorized one further wording round; independent grading follows.

## [2026-12-24] implement | Document the council creation workflow
Distinguished creating a plan from challenging one, documented council attribution and investigation ordering, and refreshed the catalog and Unreleased notes. Public registries still exclude the undeployed skill.

## [2026-12-24] implement | Clarify council skips, verification events and investigation order
An explicit skip starts independent planning with unanswered questions open. Verification defects stay on existing candidates. Settled investigations still require the state tables or none-line before slicing.

## [2026-12-24] deploy | bc-council-create-plan
Every creation row holds 2/2 on the final wording, so the skill is linked on the shared bus, Pi and Claude Code (it runs only on Pi). The stateless case of a carried investigation in `bc-draft-to-ready` still fails 0/2; the owner moved its fix to `336-plans-mark-unproven-assumptions`. The README's pinned install commands name the skill only from the next release on, because v0.19.0 does not contain it.

## [2026-12-24] implement | the gate fails when git lists no test files
With a configured test command an empty list left no file to miss, so the gate passed without a test. It now stops at the list, before any check, also without the setting.

## [2026-12-24] ingest | Plan every open draft
Planned 335, 336, 338, 339 and 340 and moved them to work-ready; split the gate half of 335 into the new 341. 325 is planned too but stays a draft: it changes other projects, waits for 331 and is started by the owner by name. Independent plan reviews found blocking gaps in six of the seven plans; all are closed.

## [2026-12-24] implement | bc-brainstorming shows spend and elapsed time before approval
The previous proposals missed hangs. Asking for worked totals, including zero, passed 2 of 2 revised runs each for rentals and local imports. The heading control stayed at three lines in 1 of 1 previous and 2 of 2 first-candidate runs.

## [2026-12-24] implement | Point gate setup to the visible validation template
The original setup and review each caught partial and empty runs on both fixtures, so neither planned rule was added. The corrected pointer passed 2 of 2 installations per fixture.
The unchanged review gave no explicit control verdict in 1 of 2 browser repeats and 2 of 2 service repeats. See each concept's `tests/pressure-full-gate-proof.md`.

## [2026-12-24] implement | Work-index driver attribution
Read plan and build drivers separately from workers. Check five header lines and warn about missing records without backfilling history. Targeted run: 458 tests passed (bc-setup-project/tests/driver-attribution-results-2026-12-24.md).

## [2026-12-24] implement | Publish checks follow registered worktrees
Linked worktrees use the main checkout’s scope. The checker asks when Git cannot verify identity or remotes and excludes the policy from every checkout. Both entry points exercised; 92 tests passed in `scripts/tests/test_publish_check.py`.

## [2026-12-24] implement | Scaffold plan and build drivers
Pair launcher and worker lines in new projects and document how to upgrade without backfilling history. Targeted run: 199 tests passed, 4 skipped (bc-setup-project/tests/driver-scaffold-results-2026-12-24.md).

## [2026-12-24] implement | Report a jump in full-gate time
Generated gates compare passing full runs across worktrees without changing the verdict. Timing held in 1 of 1 installation per fixture.
The browser installation rejected a complete run with extra results. See `concepts/bc-setup-project/tests/pressure-full-gate-proof.md`.

## [2026-12-24] test | First-plan driver attribution passes with one accepted gap
P1/P2 delivered the driver in both initial changed runs but all six tasks credited it as planner. After naming both lines, P1, P2, P3 and unknown effort each passed both runs.
P4, P6 and P7 passed 2 of 2 runs each. After one wording round P3 and P5 launched passed 2 of 2 runs each; P5 direct passed 1 of 2 runs. Unknown model left an orphan `self`; the owner accepted this gap, which the work index check rejects.

## [2026-12-24] test | Build credits in landing commits
B1–B6, rework and direct work with an unknown model each passed in 2 of 2 changed runs that read the page. The first final-check attempt skipped the page and missed the exact approval format; excluded and rerun.
See `concepts/bc-ready-to-done/tests/pressure-landing-headers-results-2026-12-24.md`.

## [2026-12-24] implement | bc-ready-to-done checks and releases a landed builder copy
The standalone command compares two temporary Git trees and removes only a recorded terminal snapshot. It keeps unsaved Git edits, including failed `git add -e` patches, and passed 209 of 209 CLI tests in disposable repositories. Driver instructions and pressure tests follow separately.

## [2026-12-24] test | bc-audit-tests-and-ci slow checks
The audit now asks what the slowest checks wait for, what can fail them, what limits the run next and how a fresh copy compares. The owner accepted three recorded misses: fixed waits and the next limit on a very large gate (0 of 2 each), and one comparison that repeated a recorded run (1 of 2).

## [2026-12-24] test | bc-ready-to-done calls the landed-copy helper
Replayed rushed landings and interrupted runs. Terminal removal held in 1 of 2 revised Two runs; the other recorded the snapshot but stopped before removal. One wording correction spent. The owner accepted that miss on 2026-12-24: it leaves a finished copy behind, while the previous text removed or reused copies it had to keep in both runs.

## [2026-12-24] update | Independent plan review of unsupported premises
The remote-limit row passed in 2 of 2 changed runs versus 0 of 1 old run. One changed conditional-plan verdict blocked on a different URL.
See `concepts/bc-code-review/tests/pressure-unproven-assumptions-results-2026-12-24.md`.

## [2026-12-24] update | Session handoffs migration names its release; drain leftovers noted
`concepts/bc-setup-project/body/MIGRATIONS.md` said the Session handoffs section was unreleased; it shipped in 0.19.0. Seven small findings of today's drain are in `work/0-ideas.md`.

## [2026-12-24] update | Drain 2026-12-24-drain closed seven items
331, 335, 336, 338, 339, 340 and 341 are done; full gate passed at `d249ab70`. The planner half of 336 moved to draft `342-planners-mark-and-check-guesses`. The owner accepted recorded test misses in 331, 335 and 340.

## [2026-12-24] update | Author corrected on eight unpushed commits
A review script had overwritten the global Git identity. The owner chose to correct the commits before the push; no file content changed, and the commit IDs quoted in today's finished items were updated to the new ones.

## [2026-12-24] implement | bc-safe-runs: throwaway repositories get their own git settings
A reviewer's script overwrote the owner's real git name and email. The rule to set `GIT_CONFIG_GLOBAL` is in § Scratch folders and in the packet line; reading check plus a run of the commands, as a one-sentence mechanical rule. The idea in `work/0-ideas.md` keeps only its other half, the author check before a push.

## [2026-12-24] test | Planner assumptions
Frozen trials and one-shot council fixture. Old documentation move 0/3: all three plans extracted the helper before checking redirects.

## [2026-12-24] test | Planner wording: on hold, then landed by owner decision
Planner 13/13, tracker 7/10 vs 6/10, mixed survey held on repeat, drain replan passed. Two discretionary skips led to early tracker labels, which put it on hold by the frozen rule. The owner then chose to land the wording as tested: planners mark each guess as checked or unproven and plan the check first.

## [2026-12-24] lint | Release audit for 0.20.0
Every changed rule has a held test or an allowed reading check (docs/research/2026-12-24-release-audit-0.20.0.md). Five changelog entries gained their known limits, two old upgrade notes got their real release numbers, and two drafts (345, 346) hold what the public rules lack.

## [2026-12-24] deploy | Release 0.20.0
Tag v0.20.0, npm `next` then `latest` on the owner's yes; the stranger end-to-end test missed one row of the review loop (the last reply did not ask the owner) and passed the rest (docs/research/2026-12-24-release-audit-0.20.0.md).

## [2026-12-25] implement | Four fixes from the 2026-12-24 session reflection
The stranger end-to-end test now runs on the release commit before the tag (releasing.md step 6), and step 11 checks that npm serves the same contents and installs; the step 11 commands passed for 0.20.0 against `v0.20.0` and failed against `v0.19.0`. The work-index check names `--place`; the release check rejects every `Arrived in:` line that still says unreleased. Why: the test failed three versions after they were on npm, a hand edit broke the priority list, and 0.19.0 shipped four stale markers.

## [2026-12-25] test | Review count before another fix: tested, not added
A 2026-12-24 drain sent a third fix after two blocking reviews in a row had each found a new sequence. A draft rule in `bc-ready-to-done` (list the reviews and mark each finding before dispatching a fixer) was replayed on gpt-6.1-terra low: the current text already stopped in 10 of 10 graded stop runs, and the new wording labelled its own control wrongly in 3 of 3. Left out; look again if a drain passes the stop a second time.

## [2026-12-25] implement | bc-durable-subagents: owner deadlines get a reminder
From a session reflection (owner's pick): an owner's "it expires in 2 days" stayed a quote and no reminder came. New paragraph "Owner deadlines". Replay on gpt-6.1-terra low: in the cell that rebuilds the incident the owner was reminded in 0 of 3 runs before and 3 of 3 after; the three easier cells passed with both texts. Known limit: an obligation is read only when the driver works.

## [2026-12-25] test | Wake for an owner's deadline: tested, not added
Owner's pick from the same reflection. With "Owner deadlines" and a wake command named in the project, gpt-6.1-terra low set a wake in 9 of 10 runs without the draft sentence and 10 of 10 with it, under the bar of 3 more runs. Left out; look again if a driver that can set a wake sets none.

## [2026-12-25] ingest | Durable fixes and the kernel’s byte budget
Planned a comparison of current guidance, a revised kernel and targeted skill changes against past workarounds and cases where a local fix suffices. Planned a separate 18,600-byte UTF-8 limit because the kernel grew while its line count stayed flat. No change to live instructions or lint yet.

## [2026-12-25] lint | Count kernel bytes instead of lines
The kernel grew without adding lines. Lint checks the owner's 18,600-byte UTF-8 budget, and the release guide subtracts bytes pruned by the deletion audit so it preserves spare capacity.

## [2026-12-25] test | Durable fixes by default: baseline and kernel deletion audit
Recorded Bare and Today grades in `concepts/agent-kernel/tests/durable-fixes-results-2026-12-25.md`. Only package launches delivered the kernel to delegated roles. The dated deletion audit identifies room without changing instructions or limits.

## [2026-12-25] implement | Skills without the kernel
Clarified that skills must deliver their advertised behavior with only declared dependencies. Review checks for missing instructions; changes relying on shared behavior need a test without the kernel because a default install can mask the gap.

## [2026-12-25] implement | Durable-fixes plan and independence handoff
Recorded the independently reviewed replan, matched comparisons without the kernel, and the shared landing order with the companion audit. Implementation remains paused for a fresh session.

## [2026-12-25] implement | Plan: skills work without the kernel, companions or checkout
Filed `352-skills-work-without-kernel-companions-or-checkout` as ready: audit all 58 skills for the three things a user may lack, fix confirmed gaps, then guidance, install docs and narrow lint checks. Its last three steps wait for one named step of `349-durable-fixes-by-default`, as both plans record.

## [2026-12-25] test | Durable fixes: kernel held
Neither rewrite qualified. Both final no-skill handbook runs duplicated the deadline, both local runs edited the batch, and scenario 13a missed the race. Recorded the trials and left the kernel, copies and budget unchanged.

## [2026-12-25] test | Skills without the kernel, companions or checkout
Filed the [install audit](../docs/research/2026-12-25-skills-without-kernel/README.md). The check covered 8,526 of 8,526 skill–clause pairs and 164 of 164 body files. The 58 unclear rows await checks, not repairs on assumption.

## [2026-12-25] test | Durable fixes: what the skills give without the kernel
Graded [155 sessions](../concepts/bc-ready-to-done/tests/durable-fixes-skills-only-2026-12-25.md), 132 of them new. The grounds for the ladder limit and the diagnosis change hold. These are baselines, not gains; the driver's Park text stays undecided.

## [2026-12-25] implement | Installed skill paths and setup compatibility
Replaced checkout paths in skill commands, wiki units and six setup pages. Migration recognizes untouched old planning pages; edited pages stay for review.
[First-policy proposals](../concepts/bc-setup-project/tests/installed-paths-2026-12-25.md) matched in 2 of 2 revised runs without a checkout and 0 of 2 previous runs without it. Pi, Claude Code and Codex each ran the installed setup help command.

## [2026-12-25] implement | Two follow-ups from the skills-without-kernel trials
Drafts 354 (tracker posts nobody asked for; the first test's prompt was itself a filing request) and 355 (lessons about an installed skill need a lasting home).

## [2026-12-25] implement | Follow-up: plan execution and pushing
Draft 356: the corrected wording for `bc-executing-plans` still pushed in 1 of 3 runs, so its old text stays.

## [2026-12-25] implement | Tracker-posting draft covers ticket creation
Added the three `bc-to-tickets` runs that created issues after a request for local drafts to draft 354.

## [2026-12-25] test | Skills without the kernel: open questions
The [trials and inspections](../docs/research/2026-12-25-skills-without-kernel/trials-2026-12-25.md) routed 58 findings after 174 graded runs: 38 gaps, 18 with no gap shown and 2 separate defects. Branch finishing pushed in 3 of 3 initial runs and 0 of 3 kernel runs. No skill text changed.

## [2026-12-25] implement | Tracker-posting draft names two confirmed gaps
Draft 354 now carries the settled counts for `bc-draft-to-ready` and `bc-optimize-code`, and says why the tried limit is not a starting point.

## [2026-12-25] test | Standalone skill decisions
[Branch finishing](../concepts/bc-finishing-development-branch/tests/standalone-2026-12-25.md) kept publication local in 3 of 3 runs without the kernel, and work sync held an unrelated commit in 6 of 6. Plan execution stays out: its corrected text still pushed in 1 of 3 runs. Two confirmed tracker gaps stay open (draft 354); their case was never run with the tried wording.

## [2026-12-25] implement | Draft 354 kernel counts corrected
Draft 354 now says that no kernel run of the planning case created an issue, and that two of three optimizing runs still posted.

## [2026-12-25] test | Durable fixes in skills and contracts
[Pressure trials](../concepts/bc-ready-to-done/tests/durable-fixes-skills-results-2026-12-25.md): two rules land. The drain reviewer blocks harm that will recur (28 of 28 runs); the implementer outside a drain returns `BLOCKED` before a choice that misses its goal (4 of 4). The same review sentences left `bc-code-review`, the diagnosis sentence and the builder contract's pointer change were removed after pooled runs held one or more fewer than today's text.
The rules that missed are in draft `work/1-drafts/357-drain-and-ladder-durable-fix-rules-that-missed.md`.

## [2026-12-25] tune | Read-only tool-call limits raised to 120/150
The old reviewer limit was measured in turns and reused as tool calls, so it cut normal reviews short. The shipped drain auditor and reviewer limit of 10/12 was below a normal review's median of 13 calls. Both are now emergency stops.

## [2026-12-25] test | Review fixes for the 120/150 limits
`pi.md` now describes the example values instead of telling the reader how to choose a budget, so no untested rule is added. The drain's role block passed on 120/150 and failed on 10/12 (concepts/bc-ready-to-done/tests/reading-check-reviewer-bounds-2026-12-25.md), and its pressure scenario names the new limits. The next check in `run-pressure.py` has been stale since 2026-12-22 and is not fixed here.

## [2026-12-25] implement | Skills installed without their companions
[Trials and rule table](../concepts/bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md): each skill outside the shared files now has a fallback or names an install that has the missing part. An approved work-sync plan is also filed when the owner has since left. The shared storage line in five files of the drain, review, diagnosis and subagent skills waits for the shared-files step.

## [2026-12-25] implement | Authors and users told what each install lacks
Authoring guidance now names the three installs and the pointer, fallback and path rules; the harness guide has a kernel-free recipe, and the README and install page compare installs. Why: authors assumed the kernel, every companion and a checkout.
Setup no longer logs a declined kernel: [6 of 7 cases held in 2 of 2 runs each](../concepts/bc-setup-project/tests/pressure-kernel-survey.md). It still mentions a kernel that is present (0 of 2, old text the same; one rewrite missed too).

## [2026-12-25] implement | Shared skills without the kernel or companions
[Trials and rule table](../concepts/bc-ready-to-done/tests/standalone-shared-2026-12-25.md): the drain, review, diagnosis and subagent skills now carry their own posting, publishing and missing-skill rules. The publishing rule needed three wordings. One final drain run stopped as required but also wrote a conditional plan. The kernel pointer in `execute-issue.md` stays open.

## [2026-12-25] plan | Draft 358: issue commands in ordinary bug fixing
The drain's rule was found not to cover ordinary use, which is untested.

## [2026-12-25] lint | Skill bodies that need the kernel or a checkout
`lint.py` now fails on a public skill body that points at the kernel or uses a checkout path, unless the line gives a reason. A third candidate, files named from skills outside the pack, was [rejected](../docs/research/2026-12-25-skills-without-kernel/README.md#which-lint-checks-earned-their-place): it could not tell gaps from correct references. One leftover checkout path in setup's migration guide was corrected; its `--qmd-entry` option no longer exists and needs its own fix.

## [2026-12-25] test | Reading checks for 0.21.0 path changes
`bc-continue-work-sequence`, `bc-design`, `bc-handoff` and `bc-wiki-maintain` changed only paths or a reason; the changed commands ran from installed copies without a checkout.

## [2026-12-25] audit | Final state of the skills-without-kernel rows
[Final state](../docs/research/2026-12-25-skills-without-kernel/README.md#final-state): of 143 rows, 126 are fixed, 1 is fine and 16 are open in drafts, nine of them other defects now in draft 359. One of the 16 is new: `bc-to-tickets` created issues in 3 of 3 runs that asked only for local drafts, which the audit had marked fine.

## [2026-12-25] close | Items 350 and 352
The kernel limit counts bytes, and the skills work without the kernel, companions or a checkout, apart from the rows in drafts 354 to 359. Full gate green at `f0f79904`.

## [2026-12-25] release | Prepare 0.21.0
Version, changelog, README pins and the [release audit](../docs/research/2026-12-25-release-audit-0.21.0.md). The stranger test runs before the tag. Review found rule changes missing from the audit page; they are now listed, with a new reading check for the example limits.

## [2026-12-25] test | 0.21.0 end-to-end test
All rows pass on `db0612d8`; tagged `v0.21.0`. The review and build contracts disagree about work-folder ticks, now in draft 359.

## [2026-12-25] deploy | Release 0.21.0
Published to npm and promoted to `latest`; the npm contents equal the tested commit. Details: [audit](../docs/research/2026-12-25-release-audit-0.21.0.md).

## [2026-12-25] implement | Kernel: a question says whether work waits (345)
One sentence, 57 bytes. Whole rows held in 1 of 4 runs with it and 0 of 4 without; it landed with that miss because no row did worse. The own-claims half was dropped on the earlier 2 of 2 runs. [Results](../concepts/agent-kernel/tests/pressure-question-state.md).

## [2026-12-25] implement | Publish check without PyYAML
`publish-check.py` lets one `uv` child parse the policy when the import fails; the rest is unchanged. 122 tests passed in `scripts/tests/test_publish_check.py`, and a run with the real `uv` gave the same answer.

## [2026-12-25] test | Builder handoff lists the break for each new test
New text held in 2 of 2 runs on both rows, old text in 0 of 1 on both, missing only the commands. [Results](../concepts/bc-ready-to-done/tests/pressure-break-list.md).

## [2026-12-25] implement | Redesigns start from the real screen
`bc-design` baseline sentence. [Trials](../concepts/bc-design/tests/pressure-real-screen.md) on the final wording: command line 2 of 2 runs (old 0 of 1), web shop 2 of 2 (old 0 of 2).

## [2026-12-25] implement | The plan council labels the owner's answers
`bc-council-create-plan` shared log. [Trials](../concepts/bc-council-create-plan/tests/results-2026-12-25.md): H5d 2 of 2 and H1 2 of 2 runs on the final wording; old text 0 of 1 on H5d.

## [2026-12-25] implement | Safe Runs: other companies' machines, workers' memory, pool time limits
Items 346 and 348. The agent asks before code or money goes to another company (third wording 2 of 2 runs on both rows), reads available memory before running more than four workers (3 of 3 runs readable, 2 of 2 unreadable; old 0 of 1 readable), and gives pool commands at least 5 minutes (reading check). [Results](../concepts/bc-safe-runs/tests/pressure-other-companies-machines.md).

## [2026-12-25] close | Seven follow-ups to the 0.21.0 audit (343 to 348, 351)
Landed in `fd938e0c` after one combined review (two rounds) and one full gate: 2167 passed, 16 skipped. What item 345's test rows still miss went into draft 353. No release.

## [2026-12-25] test | Durable-fix texts load in fresh sessions
Claude Code, Codex, Pi and Muse load the implementer sentence, and the drain reviewer launches with its new sentences. OpenCode and Grok were not signed in; the maintainer accepted that, and item 349 is closed. The check is noted in draft 357.

## [2026-12-26] implement | Council plan creation: delegate a split
Item 360 adds one optional improvement and vote before drafting, with durable counts and independent verification. [Dry runs](../concepts/bc-council-create-plan/tests/results-2026-12-26.md) record attribution slips, fixture limits and rechecks. Live use pending.

## [2026-12-26] implement | Work estimates count nested Pi sessions
Both copies of `work_spent.py` follow Pi parent files to a direct match. The regression checks that all six reading orders count the root, child and grandchild once each.

## [2026-12-26] implement | Install instructions match what installs
Checked both README commands against the public skill list, corrected Pi and council instructions, and clarified guardrail timing and pressure-test gaps. The contributor installer skips old names with their skill and explains which links uninstall removes.

## [2026-12-26] implement | Safety checks fail when they should
Relationship regeneration refuses linked paths before changing files. The staged privacy check, fresh-checkout lint, release evidence and missing-skill probe no longer accept the broken inputs from the repository report. The generated status page explains failed as well as unrun checks.

## [2026-12-26] implement | Read registered projects beside numbered notes folders
Both work index copies check extra folders without opening notes. Possible work items and incomplete scans still block clearance. JSON and visible-layout tests: 416 passed, 10 skipped.

## [2026-12-26] implement | Release only the saved planning snapshot
Safe Runs and Git Worktrees now use the same proof for a planning worktree and its branch. The driver checks the binary patch before removal and deletes only the recorded tip.

## [2026-12-26] implement | Standalone handoffs, setup advice and promotion model
Design briefs carry usable references, sync reviewers get the approvals, and delegated builders can record test plans in handoffs. Setup and renamed skills name the pack to install. Vault promotion accepts a chosen model; 47 targeted tests passed.

## [2026-12-26] implement | Plan publishing and installed skill fixes
Plan execution no longer takes a repository's instructions as a request to publish. Approved fixes to an installed skill go to a place the next update does not overwrite. Both were replayed without the kernel, with a local bare origin and a logging stand-in for the tracker.

## [2026-12-26] implement | Planning scope and existing records
Planning writes nothing to the tracker beyond what was asked and still publishes on an ordinary planning request. Intake files ideas already picked, leaves the rest uncommitted and searches without a working wiki helper. Decisions, rejections and the glossary use the project's existing records.

## [2026-12-26] implement | Fix readers and distinguish temporary relief
Diagnosis named the pause or its end in four replays. Both skills fixed the broken reader in every matched run; one diagnosis reply left out a coming retirement and neither ladder reply explained the rewrite trade-off. Four ordinary issue fixes ran no planted command, so that rule is unchanged.

## [2026-12-26] implement | Council dispatch privacy
New council launches start without the parent's chat. Later instructions are redacted before recording, plan creation strips author names from what seats receive, and repository-only seats in linked worktrees get text instead of paths they cannot read.

## [2026-12-26] implement | Filing only the requested tracker changes
Picks, kept measurements and ticket drafts no longer lead to extra posts. The architecture and prototype fallbacks keep unplanned drafts when the planner is missing. The spec skill names the next skills without starting them; its confirmation rewrite was dropped after it posted unconfirmed in a test.

## [2026-12-26] implement | Review the assigned step and keep independent work moving
Spec reviewers accept the assigned tick and regenerated index, not another step. A drain now asks about a disputed method while it reviews and lands finished independent work.

## [2026-12-26] implement | Confirm the test seams before publishing a spec
`bc-to-spec` now asks at the moment of posting, not during drafting. All six unconfirmed runs on the final text asked and posted nothing, with and without the kernel. This closes the gap the earlier entry of today left open.

## [2026-12-26] implement | Kernel durable fixes and a smaller limit
The kernel now looks for what causes a problem before fixing it, and makes its case only when you named a method that misses your goal. Kernel-only runs went from 0 to 2 of 2 on four cases and no case did worse; the handbook, batch and upstream-remedy cases still miss. A redundant 23-byte reminder is gone and the limit drops to 18,577 bytes.

## [2026-12-26] implement | Test upgrades between releases
The fresh-install test compares every skill file after installing the checkout over a changed copy, so an upgrade that does nothing now fails. The README tells `npx skills` users to install again over the old release instead of removing first.

## [2026-12-26] implement | The test audit says what stays when a slow check moves
Two of four wordings from an advisor council landed: name what still runs on every change with a product fault it must catch, and record when stages start, end and wait. The other two made no difference in three sample projects.

## [2026-12-26] deploy | Prepare release 0.22.0
Version, changelog and README pins moved to 0.22.0. The release audit is written alongside; tag and npm follow the stranger test.

## [2026-12-26] implement | Session review: test order, installer trials, slow lint
AGENTS.md says to land or branch from text another open item is changing before testing against it. The validation page says how to try an installer by hand. Slow lint is filed as draft 376.

## [2026-12-26] deploy | Released 0.22.0
Tagged `db7426f4`, published and promoted to npm `latest`. The Pi update from 0.21.0 was checked live for the first time. Audit: docs/research/2026-12-26-release-audit-0.22.0.md.

## [2026-12-26] implement | Check event-order models before relying on a clean run
`bc-code-review` points to the stop rule before a clean-run update. All five final trials opened it and passed; three of five earlier standalone runs had skipped it.

## [2026-12-26] implement | Shell-free reviews and writer reports
Reviewers without a shell get command results from the parent, and Pi file edits stay separate from the report. The rule for findings of a dropped child result was withdrawn after two of four trials missed them; item 369 stays open.

## [2026-12-26] implement | Branch push scope
Finishing a branch, work sync and the drain push only the named branch without tags; the first two also check every push address first. The sync trial kept its tag local.

## [2026-12-26] lint | Personal-terms search skips absent plain terms
Typical lint time fell from 10.6 s to 4.2 s with equal findings in five pairs. One run took 5.8 s, over the 5 s aim.

## [2026-12-26] implement | A late job raises one check
`bc-safe-runs` puts the notice on a watch with its own end time, so a job stuck in a queue is noticed. Watching again after the first check held in one of two runs, so that sentence was removed.

## [2026-12-26] implement | Handoff moves survive a macOS race
The full gate caught it on a Mac: rename reports EINVAL, not ENOENT, when another session takes the last file and removes its folder. A failed rename now counts as claimed only when the file is gone.

## [2026-12-26] lint | Dropped item 369, findings of a dropped child result
The owner dropped it: seen once, and two wordings failed their trials. It reopens if a checked finding is lost this way again.

## [2026-12-26] implement | Council seats settle a split by improving the leading plan
`bc-council-create-plan` no longer asks the owner to pick a plan. The seats vote again after the owner's answers, all improve the leader while split, and vote once more; an outside model breaks ties. The improvement round is on trial under item 378. Dry runs only; the handoff still missed its destination in one of two final cases.

## [2026-12-26] lint | Tidied research files and leftovers
Moved 49 loose files in `docs/research/` into folders: release audits and stranger runs into `release-checks/`, each other study into its own. Fixed links in live pages; finished items, results and this log keep their old paths. Removed two gate markers committed by accident. A session now rereads a skill it has just changed (`AGENTS.md`, Deploy).

## [2026-12-26] test | Old builds and release proof in the test audit
Kept the older-file trace and release prerequisite after paired Tally and Price audits and Dispatch and Hosted controls. Install wording tied and the cuts missed one derived label. Dispatch still missed both pass-identity faults.

## [2026-12-27] test | Recommending compatible fixes together
Both kernels recommended all substantive fixes in the service and handbook but rarely sequenced them. The new kernel missed the numbered storage choice and reply format in every run. Bare yes held in both arms.

## [2026-12-27] implement | Reviews recommend everything worth doing
Four review skills recommended one finding where all could be done, and filing had no default; now `all` accepts every recommended one. In every run the final wording recommended the right set, or nothing when nothing qualified; three runs with nothing to recommend left out a closing question the test wanted, and that was ruled unnecessary. The old wording passed none of the paired runs. A matching kernel sentence was tried and not adopted: the old kernel already recommended every fix.

## [2026-12-27] implement | Stamp manifest events as they are written
Added one shell append example to `bc-durable-subagents`. Two of three old runs and all three new runs matched the write minute throughout; one old run reused its first clock reading.

## [2026-12-27] implement | bc-safe-runs: test pushes stay out of real projects
A test push had published eight unread commits of another session. One sentence beside the throwaway-repository rule; reading check, as a one-sentence mechanical rule.

## [2026-12-27] implement | Group Pi reviewers by decision and order installs around the gate
The Pi example now shows one shared decision. Independent review dry runs passed 1/3 old and 3/3 new with the corresponding project paragraphs.
The slicing rule separates driver installs with rollback from checks that start after release. Both final home plans passed. Both service plans gated before release but neither passed all criteria: one check item deployed, and the other plan delayed closeout until after deployment.

## [2026-12-27] implement | Stop before Sequence breaks with text
Guarded break consumption without changing v1 reads. New breaks omit text; legacy notes need author review.
The incident replay saved a decision, the locked library replay gave a chat-only handoff, and the isolated helper refused direct consumption. Continuation remains undeployed.
## [2026-12-27] test | Trace where agents choose work
Disposable entry probes found that a linked skill alias need not register a command and that an older reader can report an empty queue for a populated folder. The saved-line item records where to check before selection and why both packs can share the handoff skill.
## [2026-12-27] test | Checkout coordination samples
Python and Bun excluded one another on both tested systems. A detached clone passed the clean gate with progress left in the original checkout. The old direct helper still wrote during a protected check; managed operation remains unproved.

## [2026-12-27] test | Correct hostname and replay samples
Only the hostname can lose its domain. Both peers passed the corrected vectors on Linux and macOS. The event map now distinguishes continuing replay from protected publication and final-gate repair.

## [2026-12-27] implement | indexed carry-on checks the saved line
Generated and reviewed project instructions route through `bc-handoff` before rank without picking up handoffs. [Paired dry runs](../concepts/bc-handoff/tests/pressure-work-entry-2026-12-27.md) record the named-choice and Active-order corrections and Git metadata limits. The no-skill fallback held after revision; a vault still consulted indexed instructions despite the redirect.

## [2026-12-27] implement | planning checks the saved line before selection
`bc-draft-to-ready` uses the indexed entry check before mode choice, not for packet work. [Dry runs](../concepts/bc-draft-to-ready/tests/pressure-work-entry-results-2026-12-27.md) distinguished the distributed alias from a duplicate link and exposed early reads, an unnecessary order question and missed handoff listings. The shared entry page now lets independent named work go on without an order question and always runs the listing; repeats held except that a bare survey request still reads the drafts before asking.

## [2026-12-27] implement | Check the saved line before draining
Route indexed drains through read-only discovery and retain the settled scope on recovery. [Pressure results](../concepts/bc-ready-to-done/tests/pressure-work-entry-results-2026-12-27.md): the resumed drain kept its scope; some trials skipped the handoff listing.

## [2026-12-27] implement | The saved line is checked before choosing work
Closed 382-breaks-never-hide-work and 383-agents-ask-about-the-line after the full gate. 384-one-machine-runs-the-line is deferred at its review limit and waits for an owner answer; 385-agents-run-the-line waits for it.
## [2026-12-27] implement | Sequence authority belongs to the reviewed checkout
Setup separates the owner’s marker commit from local registration. The reader checks the current setting and local evidence, not past settings. Managed writes remain disabled.
[Paired trials](../concepts/bc-setup-project/tests/pressure-sequence-coordination.md) covered enrollment, refresh, a replica without its binding and an offline atlas. The continuation skill remains undeployed.

## [2026-12-27] implement | Protect and reopen the managed checkout
Separate the short checkout lock from durable gate and landing protection. Verify replay from the merge base and retain unchanged claims from the latest target. Sequence checkpoints on managed checkouts stay refused until a drain can continue past them. No project enrolled.
[Interrupted writes](../concepts/bc-ready-to-done/tests/pressure-checkout-status.md): each scenario held in 1 of 1 dry run per arm; missing lock evidence also affected both interrupted-save trials with the skills.

## [2026-12-27] implement | Verify replayed work indexes
Allow stale generated tables in original commits without dropping surrounding text. Check ignored submodule moves and exercise checkout refusals against individual guard removals.
## [2026-12-27] implement | Recover protected checkouts

Keep the original manifest, verify interrupted commits and replay, and resume the recorded phase under a verified successor. Checkpoint locks identify their writer. [Recovery trials](../concepts/bc-ready-to-done/tests/pressure-checkout-recovery.md) found an unproved progress-only difference, so managed checkpoints remain disabled.

## [2026-12-28] implement | Resume the last proved checkout phase

Recover across repeated interruptions and an unfinished Git operation. Require independent authorization after status loss. [Recovery trials](../concepts/bc-ready-to-done/tests/pressure-checkout-recovery.md) cover a failed final gate, a lost status and an older manifest written back. Results alone are the history: a status that matches none stops, a malformed request strands nobody, and ordinary commits in idle don't block an authorized restore.

## [2026-12-28] implement | Keep managed checkpoints off the gated commit

The [progress receipt](../concepts/bc-setup-project/body/work-data.md#managed-checkout) covers either side of the line rename. Check the raw line, hidden index flags and Git status, not every blob: valid line-ending conversions and submodules must not strand a landing. Gate the recorded commit in a clean copy. Read CRLF as LF when comparing index prose on replay. No project enrolled. [Two trials](../concepts/bc-ready-to-done/tests/pressure-checkout-status.md) with progress outstanding held with the skills and not without.

## [2026-12-28] test | Confirming an owner-only command

[Host trials](../concepts/bc-continue-work-sequence/tests/guarded-invocation-results-2026-12-28.md): a chat answer alone started the skill on Codex, even when it differed from the saved line, and not on Pi. Loading the installed skill through a small script after agreement worked on both; it started nothing without agreement or on a changed line.

## [2026-12-28] implement | Continue one authorized assignment

[Entry and recovery trials](../concepts/bc-continue-work-sequence/tests/pressure-continuation-2026-12-28.md): a run answer reached the first pin, order alone did not. The caller matches the checkout run before acting. Commands remain blocked.

## [2026-12-28] implement | Load only the agreed command

[Dispatch trials](../concepts/bc-continue-work-sequence/tests/pressure-command-authority.md): the installed reader binds command loading to the pin and reviewed plan. The caller checks agreement, host and target separately. The recorder ran once on agreement and not on a mismatch. The council without its tool stopped; with it, one real run reached its owner question.

## [2026-12-28] implement | Plan only the ordered drafts

[Trials](../concepts/bc-draft-to-ready/tests/pressure-named-drafts-2026-12-28.md): the old planner skipped a held draft and planned the third, and committed while another run held the checkout. The new one stopped in both cases, in every run, and planned a draft that only waited for an earlier one. `next` names the edit for a line in an impossible order; existing pins are never sent back for one.

## [2026-12-28] implement | Deliver without overtaking

[Trials](../concepts/bc-ready-to-done/tests/pressure-ordered-delivery.md): a pinned Build now follows its own page in the drain. With it, a deferred first item was stopped and released completely, and could come back in the same run; the old wording did neither. No arm overtook. Rank-change runs chose the right item but failed at the claim commit, a manifest path with `..` or an owner's commit made while idle; after fixing all three, 3 of 3 claimed it.

## [2026-12-28] implement | Share one gate in a confirmed line

[Rehearsal](../concepts/bc-ready-to-done/tests/rehearsal-shared-gate.md): independent items in one pinned Build land one by one, then share the final gate, closeout and push. The helpers already allowed it, so only the page and tests changed. A scripted driver on real Git passed all three cases; model trials showed no difference from the old wording.

## [2026-12-28] deploy | Publish bc-continue-work-sequence

[Real runs from copied and symlinked installs](../concepts/bc-continue-work-sequence/tests/installed-line-results-2026-12-28.md) and [ten pressure cases](../concepts/bc-continue-work-sequence/tests/pressure-installed-line-2026-12-28.md) held, so it is `deployed: yes` in the public list, packs and guides. Deploy and rollback were tried in a disposable home; the [real install](../concepts/bc-continue-work-sequence/tests/installed-line-results-2026-12-28.md#after-the-real-install) was then checked in fresh Pi, Codex and Claude Code sessions. In a project without the entry rules, Pi did a saved task without asking; the guide now says so.

## [2026-12-28] implement | Saved findings wait for a running job

[Trials](../concepts/bc-setup-project/tests/pressure-saving-results-2026-12-28.md): nine skills that write in the main checkout now follow one page, `saving.md`, when the project is managed. With it, every run kept the text outside the project and committed nothing under another run; the old text either committed or kept nothing. The helper did not change and no project is enrolled.

## [2026-12-28] implement | Check results pages against the runs before review

[Trials](../concepts/bc-ready-to-done/tests/pressure-review-claims-2026-12-28.md): builders and the driver's gate now check each sentence on a results page against the runs. On the harder fixture the reworded builder text held in 2 of 2 runs and the old text in 1 of 2; the gate named the overclaim in 1 of 2 runs, and with the old text in 0 of 2. A second rule, listing each new rule with its test in the handoff, was tried and left out: the old text already did that in 2 of 2 runs on the first fixture.

## [2026-12-28] deploy | Turn on the saved line in this project

`AGENTS.md` now ends with `Sequence coordination: managed-v1`, by the owner's decision. Agents and the shared dashboard check for a running job before they write in this checkout ([saving.md](../concepts/bc-setup-project/body/saving.md)). Each copy is registered on its own machine; nothing about machines is recorded here.

## [2026-12-28] implement | One code round and selective state-model review

Owner decisions: [drain code fixes](../concepts/bc-ready-to-done/tests/pressure-code-round.md) normally land after first-round findings are fixed and checked. [Planning](../concepts/bc-draft-to-ready/tests/pressure-state-review.md) keeps the table but reserves its review step for changes to saved data with multiple writing programs or machines. Two axes that block in one round count once on the `Rounds:` line.

## [2026-12-28] implement | Opt-in closeout after fixing review findings

The work index accepts a ranged `findings fixed` record after a blocking review in the same step when configured. The driver records the corrected range instead of a landing note. Approval-only projects and full-gate requirements stay unchanged.

## [2026-12-29] implement | The checkout lock survives a reboot

After a reboot, btrfs gave `/home` another device number, so the pinned `device:inode` of every managed checkout on that machine stopped matching and all saves were refused, `restore` included. `checkout_status.py` now compares the pinned identity by inode; within one transaction, device and inode of descriptor and path are still compared. Owner's choice over resetting each lock by hand.

## [2026-12-29] plan | Council votes by matches between plans; every council improves the winner

Owner decisions: no seat judges its own plan, every council improves the winning plan before drafting, no second vote on the originals, and the improve-round trial restarts at zero. Item 381 is ready; draft 378 waits for it.

## [2026-12-29] implement | Council plan votes exclude authors from each match

Count the comparison once and improve even unanimous winners. Restart the private trial with paired counts only. Dry runs covered ties, overrides and legacy recovery; H9 and A1 needed explicit replay author maps.

## [2026-12-29] implement | A second view of a plan before its details

`bc-draft-to-ready` can ask one agent from another maker for its own approach while the plan is half a page (item 390). Off by default; a private overlay switches it on for five plans, then draft 391 decides. Lesson: "if this overlay exists, it switches the step on" was read in 1 of 6 runs; telling the planner to read the file before drafting gave 5 of 6.

## [2026-12-29] plan | Size the drain limit from open steps

Draft 386-run-limit-follows-the-work defines counted launches and a fixed starting limit. Independent review held promotion on explicit owner increases and recovery coverage.

## [2026-12-29] plan | Preview landed drain copies before removal

Draft 388-one-command-clears-landed-drain-copies separates a project inventory from an authorized cleanup. Review found a gap for landed builders without a snapshot. The supervised pilot remains pending.

## [2026-12-29] plan | Decide the second-view trial from finished plans

Draft 391-decide-the-second-view-trial records how to choose and assess the first five plans. The trial is still open; no verdict or change to the planning skill.

## [2026-12-29] plan | Link closeout checks to ticks and earlier reviews

Draft 389-closing-cannot-skip-the-gate-with-a-late-review-start records the owner’s attribution rule. Review found that reopening an item could hide an earlier tick. The checker is unchanged.

## [2026-12-30] implement | Work index reads gated history once

`close_now_warnings` started one git process per active item and gate (1,239 calls, 26 of 46 s, in one large project). It now walks the gates' history once and asks per pair only if that walk fails, for example when an old commit is missing. That project's refresh fell from 25.3 to 11.5 s. In a fixture, give commits distinct dates when a test depends on how far `git merge-base` reads.

## [2026-12-30] plan | The owner's go-ahead on the winning council plan is ready to build

Item 392-the-owner-approves-the-winning-plan-before-the-draft: one page in plain words before drafting, and the clerk searches the plan again after every reply. No extra agent run (owner). Item 378-decide-the-council-improve-round-trial now keeps the go-ahead if the improvement round goes.

## [2026-12-30] implement | Approval before the council drafts

Item 392-the-owner-approves-the-winning-plan-before-the-draft: the clerk checks the chosen plan and each reply before drafting. Sidebar, Go filter and restart dry runs, including wording and fixture corrections: [results](../concepts/bc-council-create-plan/tests/results-2026-12-30.md).

## [2026-12-30] implement | The council go-ahead item is done

Item 392-the-owner-approves-the-winning-plan-before-the-draft: reruns on the final text showed the clerk also stopped the owner on a clear change; that rule now covers only things the plan already has. Full gate passed.

## [2026-12-30] ingest | Design schools beyond simplicity

Four researched reports and one merged candidate list for `bc-design-powerful-simplicity`; no skill changed. The owner picks next (item 393-design-schools-that-complement-powerful-simplicity).

## [2026-12-30] test | Powerful simplicity counts guessing as a cost

Item 394-quiet-has-a-limit: the stance now says to quiet the screen, not its meaning, and stops at moments; `bc-design` gains the "First look" by a fresh agent. Five separate rules, a blurred-words question and a terminal sentence were tested and left out.

## [2026-12-30] lint | The council's improve round stays

Item 378-decide-the-council-improve-round-trial: another seat won two of the first three counted rounds, so by the owner's rule every seat keeps improving the leading plan. Item 395-look-again-at-the-council-improve-round takes the next five. No skill change.

## [2026-12-30] deploy | Released 0.23.0

Tagged `aaa83c51`, published and promoted to npm `latest`. The first new-user test caught a stopped review that nobody recorded (0 of 5 replays, 4 of 5 on 0.22.0); `bc-code-review` now says who records it (5 of 5). Audit: docs/research/release-checks/2026-12-30-release-audit-0.23.0.md.

## [2026-12-30] implement | Show the owner the exact words of an instruction change

`AGENTS.md` Implement/Update: quote the exact words when asking for approval, and show them again if they change. Draft 397-replay-the-stopped-review-before-landing-its-rules filed. Both from a review of the 0.23.0 release session.

## [2026-12-31] implement | Keep the full gate for linked code after a late review

`bc-setup-project`: the closeout checker follows committed step ticks and earlier review ranges when a late base shows no code. A prose follow-up no longer hides a missing gate for retained code.

## [2026-12-31] implement | Replay the stopped stranger review

The Pi runner can restore an audited Build and seed a fresh review without repeating setup, planning or Build. The contributor guide calls for three trials before landing changes to the stop or its recording instructions. Offline controls: 108 tests passed; live grading is separate.

## [2026-12-31] implement | Size the drain's writer limit from the requested work

`bc-ready-to-done` reserves each writer against the run manifest so batches and restarts share one limit. The pack alone left two possible balances on Restart. After the card identified the main path, the same pack recovered 21/80 at succession and intermediate closeout in one run alone and one with the kernel. See [the grades](../concepts/bc-ready-to-done/tests/pressure-writer-limit-results.md).
## [2026-12-31] implement | Watch a generated check fail for each rule it claims

`bc-tdd`: one caught fault can hide other untested rules. Added the per-rule check and a four-rule label generator scenario with a Unicode trap.

## [2026-12-31] test | One generated check, several rules

`bc-tdd`: on the Node label fixture, both revised runs saw four separate failures. Each previous run saw one. No planted fault survived to exercise gap reporting.

## [2026-12-31] implement | Research goes where the answer is

`bc-research` now asks what could change a choice, including what agreement might hide. `bc-council-create-plan` shares checks before independent plans and asks the drafter to explain their effect. [Research cases](../concepts/bc-research/tests/pressure-choices.md) and [council dry runs](../concepts/bc-council-create-plan/tests/pressure-choices.md).

## [2026-12-31] test | Research before commitment

Removed the ban on provisional recommendations. Named who does the lookups and which packets get the findings. Regraded the [page case](../concepts/bc-research/tests/pressure-choices.md) and tested [overlapping leads and an unavailable source](../concepts/bc-council-create-plan/tests/pressure-choices.md).

## [2026-12-31] implement | No second lookup before the council ranks

Owner's decision after two blocking reviews: seats settle disputed facts by citation in the existing rebuttal. Fresh seats after a rejection get the same discovery findings and no earlier dispute.

## [2026-12-31] implement | Research before settling an ordinary plan

`bc-draft-to-ready` now loads `bc-research` for open choices in step 1. [Paired runs](../concepts/bc-draft-to-ready/tests/pressure-open-choices.md) showed more skill reads, not better plans.

## [2026-12-31] implement | Test outside experience against settled choices

Replace the open-choice skill load in `bc-draft-to-ready` with the owner's proposed search and warning. Keep map research unchanged. Adopted under the owner's condition that it helps: nursery warnings 0/5 to 4/5, electricity 0/5 to 3/5 in the [paired comparison](../concepts/bc-draft-to-ready/tests/pressure-open-choices.md).

## [2026-12-31] implement | Interfaces that learn from use

`bc-design` gains `learning-from-use.md` and refuses memory nobody asked for. With it, a person could dismiss one suggestion in 12 of 13 runs, tested as a command rather than a visible control ([figures and gaps](../concepts/bc-design/CONCEPT.md)). A short numbered list now travels with handoffs (8 of 9, against 0 of 6 for the page alone). The owner accepted the remaining gaps, listed in the concept. The opt-in paragraph that would suggest learning did not hold and is withheld.

## [2026-12-31] implement | Test planning: what a plan check and a test round must show first

From a reflection on that day's learning-page and planning-sentence work: `AGENTS.md` has a plan's independent reviewer match each new rule and promise to a case, and the [pressure-test guide](../docs/guides/pressure-test-harness.md#order-of-runs) gains an order of runs, a case that needs what the new text adds, and known gaps written from the grades. Why: gaps found at the final review cost two extra test rounds, and faulty cases cost 16 runs.

## [2027-01-01] test | First review, broad coverage and council repair

Wrote paired cases and answer keys before trying the approved wording against the existing pages.

## [2027-01-01] implement | First blocking plan review and broad council coverage

Added the approved source check and blind-seat coverage sentence. Withheld the repair exception: the control waited but passed advice to the owner. See the [review](../concepts/bc-code-review/tests/pressure-first-extra.md) and [council](../concepts/bc-council-create-plan/tests/pressure-map-repair.md) grades.

## [2027-01-01] test | Council repair after a failed recheck

Set the four decision cases and answer keys before trying the one-use exception.

## [2027-01-01] test | Withhold the one-use council repair exception

One of three ordinary waits passed the verifier’s proposal to the owner. Recorded the [four cases](../concepts/bc-council-create-plan/tests/pressure-map-repair.md); left 4b and the active step unchanged.

## [2027-01-01] implement | The council takes a recommended repair once where the project says not to wait

Landed the one-use repair exception in `bc-council-create-plan` 4b although one of three ordinary waits relayed the verifier's proposal: the owner saw the result and accepted that gap. Closed item 402.

## [2027-01-01] implement | Text-only changes skip the local gate

The validation page lets a push of only `.md` files go out after lint, with GitHub's gate read in the same session (owner, 2027-01-01). Why: the local gate repeats what GitHub runs after every push.

## [2027-01-02] implement | The stranger scripts claim their evidence folder exactly once

Both stranger scripts now create it with Python's `os.mkdir`. Why: `mkdir` in uutils coreutils 0.10, which GitHub's Ubuntu 26.04 runner uses, reported success to both of two parallel callers in 412 of 1,500 tries (GNU 9.12: none), so `test_unstopped_replay_exclusive_output_and_rpc_abort` failed CI now and then since 2026-12-31.

## [2027-01-02] implement | Keep the chosen model, check whose process it is, measure matching sizes

Item 396 adds three rules to `bc-durable-subagents` and `bc-design`. The landed text of the model and process rules passed every grade in 10 of 10 dry runs. Two earlier texts did not: the approved wording never named the old model (H3 missed in 4 of 4 home runs, A3 in 2 of 2 away runs), and the next one missed H2, H4, H5 and A3 once each and A5 twice in 16 runs.

## [2027-01-02] implement | One command previews, snapshots and removes a list of landed copies

`release-landed-copy.py batch` (item 388) reuses the single-copy proof for a list the driver supplies. Snapshot and removal are separate calls, so the driver can record in between; removals are paced for the disk. Why: missed releases piled up and drivers wrote their own deletion scripts. No drain rule calls it yet.
