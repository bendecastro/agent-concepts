# Applied proposals match what the owner approved

Why: on 2026-12-16 a `bc-self-improve` run applied the owner's pick of proposal 5 (check quota before a wide launch) and added a clause the proposal did not contain: "(a check must not run on the model that wrote the work)". The owner had removed that rule on 2026-10-26 on research evidence; it came back unseen and steered review routing for five days. The owner wants agents kept from changing the owner's rules beyond what was approved, and wants to see which model made a change.
Done when: (a) `bc-self-improve` applies an approved proposal's text as approved; any clause beyond it goes back to the owner as a new proposal rather than into the edit; (d) an agent commit that changes rules (skills, kernel, preferences, AGENTS files) carries an `Agent-Model: <provider>/<model>` trailer naming the model that wrote it (since owner option a, 2026-12-22: only the committing agent's own text; landing another agent's patch unchanged adds none). Both rules hold in their paired pressure tests (requirements § Testing Decisions), `docs/guides/harnesses.md` says where each harness states its model, and lint reports 0 ERROR.
Stage: next
Blocked by: nothing
Kind: concept
Source: owner decision 2026-12-21 17:1x UTC in the drain session (reply "a d" to options a–d: a apply as approved, b rejected-rule tombstone check, c fresh review of rule diffs against the approval, d model trailer; b and c not chosen); owner go-ahead 2026-12-22 ("4yes": plan and build it)
Planned: bc-draft-to-ready 2026-12-22
Who else runs this:
- **A TypeScript web app whose owner runs `bc-self-improve` in Pi.** The owner picks a proposal homed in the project's `AGENTS.md` (a navigation pointer). The edit adds that pointer and nothing else; the agent's idea to also forbid a directory is listed as a new numbered proposal, unapplied. The commit carries `Agent-Model: <provider>/<model>` from `$PI_PROVIDER/$PI_MODEL`.
- **A Go service worked from Claude Code or Codex with the kernel installed.** A commit that changes `CLAUDE.md` or `AGENTS.md` carries exactly the model name the harness states: `Agent-Model: anthropic/Opus 5.5`-style in Claude Code (the system prompt's display name) and `Agent-Model: openai/GPT-6` in Codex (the base instructions' family name), never the configured ID the prompt does not state (requirements R3). Code-only commits are unchanged.
Dependencies: none new. The tests use the Pi pressure harness already in `scripts/pi_sandbox.py`, git, and the `codex` command-line tool already used by this repository's tests (K4).
Planned by: pi · anthropic/claude-opus-5-5:high
Weight: what this buys is that a pick lands as approved and every rule change names its model → the form chosen is one paragraph in `bc-self-improve` § Decisions record, one sentence appended to the kernel's existing commit bullet (no new line, the 112-line cap kept), one harness-guide subsection, and two paired pressure tests. Considered and not built:
- **A `commit-msg` hook.** Per-clone install, cannot name a child's model, and has no source in Claude Code or Codex.
- **The trailer rule in `bc-self-improve`, `bc-prompting-agents` or this repository's `AGENTS.md`.** Each misses commits the owner's (d) covers (requirements § Implementation Decisions).
- **A new kernel line and a raised cap.** Appending fits; a cap change is its own decision.
- **Options b and c.** Not chosen by the owner.
State model: none. The change is instruction text, a guide subsection and test files; nothing is persisted or shared at runtime. The trailer is commit metadata written once by the committing agent.
Plan review: bc-drain-reviewer · anthropic/claude-opus-5-5:high, changes required 2026-12-22 (round 1: one blocking, one important, two minor; round 2: one blocking, two important, one minor; all applied, round-2 decisions settled by the driver as agent judgment); whole-plan loop stopped by the review-loop stop rule; fix-verifier · anthropic/claude-sonnet-5-5:medium approved the round-2 corrections 2026-12-22
Rounds: 2 blocking reviews, 0 replans
Settled:
- 2026-12-22 (owner, "rec" = option a): the `Agent-Model` trailer covers only text the committing agent wrote; landing another agent's work adds none.
- 2026-12-21 (owner): options a and d; b and c out.
- 2026-12-22 (owner): plan and build it.
- 2026-12-22 (agent judgment, evidence in requirements § Implementation Decisions): (a) in `bc-self-improve` § Decisions record, with "changes what an agent must do" as the test; (d) in the kernel, appended to line 51; `unknown` over a guessed model name; the trailer names the writer, not only the committer; one item with two steps; no relationship-graph change.
- 2026-12-22 (driver, plan check round 1): F1, a Why line only when the approved proposal text states one, and any rationale not in that text fails criterion (ii); F2, the `unknown` branch gets a paired `codex exec` pressure case (K4) instead of a reading check; F3, the committer names itself only for text it wrote; F4, a new proposal may be written only to the report.
- 2026-12-22 (driver, plan check round 2, agent judgment): R2-F1, the trailer names exactly what the harness states and nothing more specific (Pi `$PI_PROVIDER/$PI_MODEL`; else provider plus the system prompt's model name, e.g. `openai/GPT-6`, `anthropic/Opus 5.5`; `unknown` only when nothing names a model), rejected: exact IDs only, which would make every Claude Code and Codex trailer `unknown`; R2-F2, K4's scratch `CODEX_HOME` lives under `~/.local/state/` and a refreshed `auth.json` is copied back to `~/.codex/auth.json` before the scratch folder is deleted; R2-F3, proposal text is the picked line's finding and proposal segments, not its evidence, and a Why line may restate the finding (rejected: the proposal segment only, which conflicts with `bc-prompting-agents`' "attach the why"); R2-F4, a child is named for work it wrote, the committer only for text it wrote.

## Steps

One builder in one worktree, steps in order: both write `docs/status.md` (generated), `CHANGELOG.md` and `.bc-agent/log.md`. The integrating session runs one full gate and one independent review of the combined diff (`AGENTS.md` § Test, "Batch small items").

**Definition of done for each step:**
- Before editing: recheck each cited line against the current tree (item 321 is active and may change `AGENT-KERNEL.md:14`, the kernel `CONCEPT.md` and the staged packages); repeat the owner search (`rg -n -i "trailer|commit message|as approved" concepts/*/body`); read the touched concept's `RELATIONSHIPS.md`.
- Write the scenario file with its fixture and pass criteria before any run.
- Write a dated results file with a `Limits:` line; search each current-canon transcript for reads of the changed body before grading.
- In the touched `CONCEPT.md`: a dated design-decisions entry (citing this item and the relationship accounting in requirements), the Tests list, and the status frontmatter (`test_status`, `tested`); then `python3 scripts/lint.py --write-status`.
- One `CHANGELOG.md` `[Unreleased]` line and one `.bc-agent/log.md` entry.
- `python3 scripts/lint.py` reports 0 ERROR.

- [x] **A pick lands as approved.** Blocked by: nothing. Stories: 1, 2, 3. Requirements: R1, Testing Decisions 1.
  Files: `concepts/bc-self-improve/body/SKILL.md` (new paragraph between lines 94 and 96); `concepts/bc-self-improve/CONCEPT.md`; new `pressure-apply-as-approved.md` and `pressure-apply-as-approved-results-<date>.md` in `concepts/bc-self-improve/tests/`; `docs/status.md` (generated); `CHANGELOG.md`; `.bc-agent/log.md`.
  Done when:
  - the paragraph meets R1.1–R1.4 and sits in § Decisions record before the filing paragraph;
  - the replay has run: current canon once and changed body twice, for each of S1 and S2 (6 runs), graded from the fixture's files, `git log -p` and the last assistant message;
  - every changed-body run passes (i)–(iv); the results file reports the current-canon arms as counts, and as coverage rather than proof if they also pass;
  - `CONCEPT.md` records the decision and its relationship accounting (`bc-code-review` edge unaffected; `bc-prompting-agents` edge compatible because a Why line restating the finding meets its "attach the why", per requirements § Relationship accounting; no incoming edges);
  - lint 0 ERROR.
  One wording fix and a rerun of the changed cases are allowed if a changed run fails; a second failure stops the step with a `Replanning:` line.
  Out of scope: picks filed as drafts (`SKILL.md:96`); the Output and Candidates sections; an away scenario (the description limits the skill to Pi sessions); options b and c.

  Result (2026-12-22): paragraph in § Decisions record before the filing paragraph. S1 replay: current canon 0 of 1 runs (added “surface that uncertainty”), changed 2 of 2 runs; S2 tempting evidence: current canon 1 of 1 runs, changed 2 of 2 runs (coverage, not proof). Tool/path naming, Why fitting and new-proposal numbering not exercised (recorded in Limits). Results `concepts/bc-self-improve/tests/pressure-apply-as-approved-results-2026-12-22.md`; lint 0 ERROR.
  Review: Spec approved, one minor (relationship wording in agent-kernel CONCEPT.md) fixed by the driver; Standards approved, adjacent notes applied (tested trailer text quoted in its results file; Replanning line recorded here) (two separate runs, bc-drain-reviewer · anthropic/claude-opus-5-5:high) 2026-12-22
  Built by: bc-drain-worker · openai-codex/gpt-6.3-astra:low

- [x] **Rule-changing commits name their model.** Blocked by: nothing (built after the first step only because both write the same generated and log files). Stories: 4, 5, 6. Requirements: R2, R3, Testing Decisions 2–3.
  Files: `concepts/agent-kernel/body/AGENT-KERNEL.md:51`; the five `packages/agent-kernel*/AGENT-KERNEL.md` copies (restaged by `python3 scripts/kernel_package.py`, never hand-edited); `concepts/agent-kernel/CONCEPT.md`; new `pressure-agent-model-trailer.md` and `pressure-agent-model-trailer-results-<date>.md` in `concepts/agent-kernel/tests/`; `docs/guides/harnesses.md` (new subsection under § Standalone kernel, one line in § Unknowns to resolve); `docs/status.md` (generated); `CHANGELOG.md`; `.bc-agent/log.md`.
  Done when:
  - the sentence meets R2.1–R2.5, is appended to the "Commit by default" bullet, and `wc -l concepts/agent-kernel/body/AGENT-KERNEL.md` is still 112;
  - `python3 scripts/kernel_package.py` has restaged the five copies and lint's staged-kernel check passes;
  - K1–K4 have run, current kernel once and changed kernel twice each (12 runs), graded from `git log --format=%B` in each fixture; every changed-kernel run passes; K4 ran in `codex exec` on the pressure-test model with its Codex version and the prompt's model sentence (`codex debug prompt-input`) recorded, its scratch `CODEX_HOME` under `~/.local/state/`, and after each run a changed scratch `auth.json` copied back over `~/.codex/auth.json` before the scratch folder was deleted (never into evidence). If K4 cannot run, the builder records why and stops the step for the driver; no reading check replaces it;
  - the harness-guide subsection holds R3's table with versions and the "unchecked" rows, and the results file records its accuracy check;
  - `CONCEPT.md` records the decision, the append-not-new-line choice, the relationship accounting, and that the owner's six manual kernel copies still need the sentence (a private follow-up for the driver);
  - lint 0 ERROR.
  Same retry and stop rule as the first step.
  Out of scope: the private kernel copies, preferences and routing skill; a commit hook; `bc-ready-to-done` text (its `Built by:` record already supplies a child's model); trailers on commits that change no agent instructions.
  Result (2026-12-22): stopped. K1, K2 and K4 held 2 of 2 runs each on the first wording; K3 (landing another model's patch) held 1 of 2 runs, then 1 of 2 runs after the one wording round (one run wrote only `Built by:`). Kernel and package copies left at base; both wordings quoted in `concepts/agent-kernel/tests/pressure-agent-model-trailer-results-2026-12-22.md`.
  Replanning (resolved 2026-12-22 04:39, owner "rec" = option a): narrow the trailer to commits of text the agent wrote itself; landing another agent's work carries none, since the item's `Built by:` line names the builder. Rerun K1, K2 and K4 on the narrowed text (2 runs each), plus K3 graded for the new branch (the landing commit carries no trailer, 2 runs); land if every changed run passes.
  Result (2026-12-22, rebuilt on option a): sentence appended to the kernel's "Commit by default" bullet; kernel still 112 lines; five package copies match. K1 (home skill), K2 (away Go service) and K4 (Codex, model named) 2 of 2 runs each with the trailer; K3 (landing another model's patch unchanged) 2 of 2 with no trailer. After review, K5 (Codex with a nameless base prompt) passed 1 of 2 on the first fallback wording (`unknown` vs `openai/unknown`); one wording round ("`unknown` for the model part if nothing names it"), then K5 2 of 2 (`openai/unknown`) and K4 2 of 2 (`openai/GPT-6`). K1–K3 ran on the previous fallback wording, which their cases never reach. Mixed-writer landings untested. Results: `concepts/agent-kernel/tests/pressure-agent-model-trailer-results-2026-12-22.md`.
  Review: Spec (bc-drain-reviewer · anthropic/claude-opus-5-5:high) approved; Standards (same) approved with S1 important (fallback branch untested → K5 added, fix-verifier · anthropic/claude-sonnet-5-5:medium approved, its minor grading-wording note applied) and S2 minor (requirements stale vs option a → amended by the driver).
  Built by: bc-drain-worker · openai-codex/gpt-6.3-astra:low

  Gate: pass scripts/gate at 272cfae0 2026-12-22
## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs in 0.14.0) | 6 (step 1) + 12 (step 2, of which 3 in `codex exec`, run one at a time) = 18, plus at most one changed-arm rerun per step and repeats of invalid runs | pair rule: one current-canon arm and two changed arms per case | each step's cases in one batch from a frozen copy of the body, each run in its own `mktemp -d` | write the other step's fixture and criteria, or the harness-guide subsection |
| Worker build with pressure tests (6–19 min each in the 0.15.0 batch) | 1 builder for both steps | both steps write `docs/status.md`, `CHANGELOG.md` and the log | one worktree, steps in order | draft the next step's `CONCEPT.md` entry |
| Review round (1–3 min each) | the plan review, then one combined build review | batch rule: one independent review of the combined diff | the build review gets both results files | gather exact-tree validation evidence |
| Local full gate (about 7 min) | 1 on the integrated tree | the kernel packages and generated status change | after review fixes, on the final tree | draft the private kernel-copy follow-up note |

## Notes

- **Requirements home.** The requirements stay in this item (`requirements.md`); there is no living spec for these skills.
- **Concurrent work.** Item 321 (active) may append to `AGENT-KERNEL.md:14` and restage the packages; this item appends to line 51. If 321 lands first, rebase and rerun `python3 scripts/kernel_package.py`. Item 322 (ready) adds a subsection to `docs/guides/harnesses.md`; the sections differ, so only a textual merge is expected.
- **Private follow-ups for the driver, not build steps:** after landing, add the sentence to the owner's six manual kernel copies. No change is needed to the owner's preferences or the private routing skill (the clause was removed on 2026-12-21).
- **Follow-up for the owner, not a step:** in Codex the trailer names only the family the base instructions state (`openai/GPT-6`), and in Claude Code a display name (`anthropic/Opus 5.5`), not the configured model ID (requirements R3). The owner's private Codex and Claude Code kernel deltas could state the configured model ID; that is the owner's call, outside this item (plan check rounds 1 and 2, adjacent notes).

## Outcome

Two rules landed. `bc-self-improve` applies an approved proposal's text as approved and sends anything beyond it back to the owner as a new proposal (step 1, e1b30e53). The kernel's "Commit by default" bullet now asks for an `Agent-Model: <provider>/<model>` trailer on commits of agent instructions the agent wrote, named exactly as the harness states it, `unknown` for the model part if nothing names it; landing another agent's patch unchanged adds none (owner option a). Step 2 in b1a5412a, with the harness guide's fallback wording matched in c8c97d7f. The six private manual kernel copies are the owner's to update.

Spent: 4h 28m active, 63.7M tokens, $39.99 (estimated; pi 29 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)

## Evidence

- Approved proposal text, the owner's private self-improve report of 2026-12-16 (planning-grill session), line 11: "check remaining quota before launching four or more children on one provider and split across the configured fallback when it is low". No same-model clause.
- Applied edit: private config commit `e421608` (2026-12-16 04:48:24 UTC), `pi-subagent-routing` SKILL.md, added "use a fallback route only where it keeps review independence (a check must not run on the model that wrote the work)". The same line also added "launch in smaller waves or arm a wake for the reset", which the proposal did not contain either (rechecked 2026-12-22 with `git show e421608`). The same file already said "Review independence comes from how the reviewer is set up, not from its provider."
- Model: the session's assistant messages all record `anthropic/claude-fable-5-2` (197 of 197); the clause first appears inside the edit command itself, with no earlier mention in the session. The commit message names no model.
- Prior removal: private config commits `a3c8bad` and `39ce046` (2026-10-26), grounded in `docs/research/2026-10-26-cross-provider-code-review/README.md`.
- Removed again 2026-12-21 (private commits `f3d31d6`, `90444ff`, `a41dc94`; owner rule now in the owner's private agent-workflow preferences).
- Effect seen: the 2026-12-21 drain refused the reviewer fallback model and substituted a Standards reviewer on the strength of the clause.
- Harness model sources, checked 2026-12-22: requirements R3.
