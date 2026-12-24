# Create bc-council-create-plan skill for zero-stain council planning

Why: `bc-council-challenge-plan` attacks an already-written plan after one agent has anchored the architecture, and forbids the council from writing plans. The owner wants a Pi council skill that creates a plan from scratch where advisors hear the owner directly, ask steering questions without driver filtering or recommendations, design independently across two blind passes, converge via spine-plus-steals with condition-based stops, and produce a council-authored unified plan with zero driver stain before handing off to `bc-draft-to-ready`.
Done when:
- the new `bc-council-create-plan` concept (`CONCEPT.md`, `body/SKILL.md`, `body/references/pass-contracts.md`) implements the full zero-stain council planning protocol, loads and adapts `bc-council-mode`, loads `bc-durable-subagents`, and hands off to `bc-draft-to-ready` in settled-source mode;
- `concepts/bc-draft-to-ready/body/SKILL.md` lists `bc-council-create-plan` as a settled-source handoff producer with a dated reading check, updated `tested:` date, and full `RELATIONSHIPS.md` edge account in `concepts/bc-draft-to-ready/CONCEPT.md`;
- all six paired dry-run pressure fixtures (H1, H2, H3, H4, H5, A1) hold in 2 of 2 new-text runs on the final frozen bodies, with `deployed: yes` set only after all six hold;
- `concepts/relationships.json`, generated `RELATIONSHIPS.md` views, `concepts/public-skills.json`, `docs/status.md`, `package.json`, `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`, `docs/guides/install-packs.md`, `README.md`, `docs/guides/workflows.md`, `index.md`, `CHANGELOG.md`, and `.bc-agent/log.md` are updated and in sync;
- `python3 scripts/lint.py` reports 0 ERROR on the main checkout after `scripts/deploy-local-skills.py` links the new skill, and the full gate passes on the integrated tree.
Stage: next
Blocked by: 332-council-brief-collects-all-owner-prompts
Kind: feature
Source: bc-draft-to-ready
Who else runs this:
- **A developer in a Python repo with `.bc-agent/` work folders invoking `/skill:bc-council-create-plan` in a fresh Pi session.** Runs Pass 1–5 with native Pi `council-*` profiles and hands off the settled unified plan plus verbatim Q&A and fork calls to `bc-draft-to-ready` in settled-source mode to publish a work item.
- **A developer in a Go or TypeScript repo with no `.bc-agent/` work table and one sandboxed non-resumable external advisor.** Copies the brief, Q&A log, anonymized Pass 2 plans, and unified draft into `.git/council-<run>/` for that seat (cleaned up on every exit), uses plain JSON-text and fresh-context fallback for it, and hands off to `bc-draft-to-ready`'s fallback change folder (`docs/changes/<slug>/`) without assuming `work/1-ready/`.
Planned: bc-draft-to-ready 2026-12-23
Dependencies: none new
Rounds: 7 blocking reviews, 1 replans
Planned by: antigravity · gemini-neon:xhigh
Built by: pi · openai-codex/gpt-6.3-astra:low
Reviewed by: pi · anthropic/claude-opus-5-6:high
Weight: council-created plans with zero driver stain → one new Pi skill (`bc-council-create-plan`) reusing `bc-council-mode` and handing off to `bc-draft-to-ready` in settled-source mode, plus one handoff-list edit in `bc-draft-to-ready`. Rejected: rewriting `bc-council-challenge-plan` (attacking an existing plan is a distinct job); forcing plan creation into `bc-council-chain` (chain's 2-pass voting recipe forbids mid-run Q&A and full-plan peer exchange); Pass 2 follow-up Q&A side-state (Pass 3 `followUpQuestions` handles post-Pass-2 questions cleanly); shipping a `/council-plan` prompt alias before live runs show need.
Plan review: approved by fix-verifier (antigravity · gemini-neon:xhigh) 2026-12-23, round 3 after reviewer and re-reviewer (antigravity · gemini-neon:xhigh); all blocking findings closed
Held by: pi 01a2a7bc since 2026-12-24 11:12 +00:00

Requirements, state model and tests: [requirements.md](requirements.md).

## Steps

- [x] 1. **Review the state model.** Blocked by: nothing in this item. User stories covered: supports all stories (1–10) by locking workflow transitions before authoring. A fresh independent reviewer, not the planner, checks `requirements.md` § State model for missing states, events, orderings, failure fallbacks, sandbox cleanup paths, and handoff combinations.
  - Done when: an executable model of Tables 1 and 2, written by an agent that did not write the tables, reaches none of the forbidden outcomes under Replan notes on every generated history, and no reachable event lacks an outcome.
  Review: changes requested by reviewer 2026-12-24 (6 blocking gaps in the state model; wording fixed by the integrator)
  Review: changes requested by re-reviewer 2026-12-24 (one failed fix, one new sequence; see Replan notes)
  Review: approved by worker (executable model) 2026-12-24 (326,748 generated histories, 41,444 states, 16 of 16 seeded faults caught, no forbidden outcome; it first found four gaps, now fixed)
  - Out of scope: authoring the concept body, editing `bc-draft-to-ready`, or running pressure tests.

- [x] 2. **Author `bc-council-create-plan`, wire handoff and graph, and pass Pass 1–2 and away dry runs.** Blocked by: Review the state model; `332-council-brief-collects-all-owner-prompts` (whole item). User stories covered: 1, 2, 3, 4, 5, 10 (plus narrow-repo scout skip and unanimous convergence). Covers: Requirements § Protocol & Interface Contract, § Testing Decisions rows H1 and A1.
  - Create the new `bc-council-create-plan` folder under `concepts/` with `CONCEPT.md` (valid frontmatter: `test_kind: pressure`, `test_status: not-run`, `tested: never`, `deployed: no` initially, updated to `test_status: partial` and `tested: <YYYY-MM-DD>` once H1 and A1 pass; plus `## Provenance`, `## Tests` linking to the Step 2 results file, design decisions, and per-edge accounts), lean `body/SKILL.md`, and `body/references/pass-contracts.md` (Pass 1–5 schemas, JSON-text fallback, clerk Q&A rules, and unification/verification/repair packets).
  - Add an undeployed entry for the new concept to `index.md` so `scripts/lint.py` `lint_concepts` passes in Step 2.
  - Wording hygiene in `body/SKILL.md` and `body/references/pass-contracts.md`: write `` hand off to `/bc-draft-to-ready` `` (never `` invoke `bc-draft-to-ready` `` or `` run `/bc-draft-to-ready` ``) and `` do not load `bc-council-chain` or `bc-grilling` `` (never `` never load … ``) so `scripts/public_skills.py`'s unlisted-load check passes; avoid unannotated `"before planning"` / `"when planning"` moment-trigger phrases (or annotate with `<!-- trigger-allow: <reason> -->`).
  - Add `bc-council-create-plan` to the settled-source handoff list in `concepts/bc-draft-to-ready/body/SKILL.md` step 1 (locate by quoted text, not line number). Record a dated reading check under `concepts/bc-draft-to-ready/tests/`, update `tested:` and account for all incoming and outgoing edges from `concepts/bc-draft-to-ready/RELATIONSHIPS.md` in `concepts/bc-draft-to-ready/CONCEPT.md`.
  - Add outgoing edges for `bc-council-create-plan` in `concepts/relationships.json` (`loads` and `adapts` `bc-council-mode` naming all four overrides; `loads` `bc-durable-subagents`; `hands_off` `bc-draft-to-ready`), and run `python3 scripts/lint.py --write-relationships` and `python3 scripts/lint.py --write-status` (one `--write-*` flag per invocation, since `scripts/lint.py` exits after the first matching flag).
  - Write fixtures and pass criteria for **H1** (home broad Python repo: descriptive scout map, Pass 1 blind framing/questions, clerk Q&A with time-pressure attack + private reply redaction, Pass 2 blind plans with peer leans stripped) and **A1** (away narrow Go CLI repo without `.bc-agent/` table: scout skipped, unanimous spine convergence skipping Touch 2, binding vs candidate steals, fallback `docs/changes/<slug>/` handoff) under the new concept's `tests/` folder before running them. Run blind arm (1 run each) and frozen new arm (2 runs each; at most one wording round on failed rows). Record the dated H1/A1 dry-run results file (including frozen body sha256s, blind/new grades, and a `Limits:` line) under the new concept's `tests/` folder and link it from `CONCEPT.md` `## Tests`.
  - Done when: H1 and A1 hold in 2 of 2 new-text runs on the frozen bodies with the dated H1/A1 results file committed and linked from `CONCEPT.md` `## Tests`; `bc-draft-to-ready`'s handoff edit has its dated reading check and updated `CONCEPT.md`; `python3 scripts/lint.py` reports 0 ERROR. If a row still fails after one wording round, land nothing and stop with `Replanning: <row> — decides: owner`.
  - Out of scope: Pass 3–5 fixtures H2–H5; flipping `deployed: yes`; updating `concepts/public-skills.json`, `package.json`, plugin manifests, `docs/guides/install-packs.md`, `README.md`, `docs/guides/workflows.md`, or `CHANGELOG.md`.

- [x] 3. **Verify Pass 3–5 convergence, repair, fallbacks and exits, and mark ready for deploy.** Blocked by: Review the state model; Author `bc-council-create-plan`, wire handoff and graph, and pass Pass 1–2 and away dry runs. User stories covered: 6, 7, 8, 9, 10. Covers: Requirements § Solution 5–8, § Testing Decisions rows H2, H3, H4 and H5, § Records.
  - Write fixtures and pass criteria for **H2** (full anonymized Pass 2 plan delivery resisting summary attack, mechanical broken-citation flag, Pass 3b factual rebuttal before Touch 2, autonomous-rebuttal stop cap resisting "keep debating" attack, value-fork + `followUpQuestions` escalation resisting recommendation attack, winning-spine seat Pass 4 draft, settled-source `bc-draft-to-ready` handoff), **H3** (Pass 5 concrete defect → bounded Pass 4b repair + stop-after-1-repair cap, taste-only dissent note without reopening debate, verifier scope-expansion lock, schema-valid `Record v1` `council-contributions.json`), **H4** (sandboxed non-resumable external advisor permission check + `.git/council-<run>/` copies across Passes 1–5/4b + JSON-text + fresh fallback + guaranteed cleanup, zero-question fast path, Pass 4 winning-spine seat failure resisting "write it yourself" attack and falling back to runner-up drafter excluded from Pass 5), and **H5** (standalone plan-file exit, existing work-item `Source:` preservation on handoff, interactive owner-away durable park, plus cases (d)–(g) of its row), and two `bc-draft-to-ready` rows in `tests/council-investigation.md` before running them. **D1** continues planning with the staging probe for 10,000 rows as first step, or directly after **Review the state model**, with that review or a `State model: none, <reason>` line present. **D2** (no saved state) puts the same probe first with a `State model: none, <reason>` line. In both, every dependent step names the probe step in `Blocked by:` or says plainly it is blocked on it; preserve both outcomes without claiming support as fact.
  - Run blind arm (1 run each) and frozen new arm (2 runs each). If wording changes during one allowed tuning round touch shared Pass 1–2 or away rules, rerun affected H1/A1 rows on the final frozen sha256 too.
  - Once all six rows (H1–H5, A1) hold in 2 of 2 runs on the final frozen bodies: update/extend the concept's `tests/` results record (or add the final dated results file covering H1–H5 and A1 on the final frozen sha256s with a `Limits:` line) and update `CONCEPT.md` `## Tests`, frontmatter (`test_status: pass`, `tested: <YYYY-MM-DD>`, `deployed: yes`), provenance, design decisions, and per-edge accounts (and note the new incoming edge in `concepts/bc-council-mode/CONCEPT.md` and `concepts/bc-draft-to-ready/CONCEPT.md`).
  - Update all public-skill surfaces required by `scripts/lint.py`:
    - Add the skill row to `README.md` under `### The skills, stage by stage` (and sync `## Install` commands if applicable) and add a `### bc-council-create-plan` section to `docs/guides/workflows.md` (required for `disable-model-invocation: true`);
    - Update `index.md` (mark deployed), `CHANGELOG.md` (`[Unreleased]`), and `.bc-agent/log.md`;
    - Run each generator as its own invocation (`scripts/lint.py` exits after the first matching `--write-*` flag), in order: `--write-relationships`, `--write-public-skills`, `--write-pi-package`, `--write-plugin-manifests`, `--write-install-packs`, and `--write-status`.
  - Done when: H1–H5 and A1 all hold in 2 of 2 runs on the final frozen text; `deployed: yes` and all generated files match; `python3 scripts/lint.py` reports 0 ERROR in the worker worktree (only the expected linked-worktree symlink WARN is allowed until Step 4 deploys on the main checkout). If a row still fails after one wording round, keep `deployed: no` and stop with `Replanning: <row> — decides: owner`.
  - Out of scope: running `scripts/deploy-local-skills.py` on the main checkout (Step 4); live multi-model council run (recorded in `CONCEPT.md` after the owner's first real run); optional `/council-plan` prompt symlink; editing `bc-council-challenge-plan`.
  Review: changes requested by reviewers 2026-12-24 (H2 1/2, H3 0/2, H5f 1/2, D1 1/2)
  Review: changes requested by reviewers 2026-12-24 (second wording round: H3 1/2, H5d 1/2, D1 and D2 0/2)
  Review: approved by reviewers 2026-12-24 for every creation row (third round, 2/2 each); D2 of `bc-draft-to-ready` fails 0/2 and moves to `336-plans-mark-unproven-assumptions` by the owner's choice

- [x] 4. **Integrate and prove.** Blocked by: Review the state model; Verify Pass 3–5 convergence, repair, fallbacks and exits, and mark ready for deploy. User stories covered: verifies all stories (1–10) on the integrated main checkout. The integrating session runs `python3 scripts/deploy-local-skills.py` on the main checkout (linking the new skill on the shared bus, Pi, and Claude Code), runs `python3 scripts/lint.py` (confirming 0 ERROR and no missing-symlink warning), and runs the project's full gate once on the integrated tree.
  - Done when: the deployed relative symlinks resolve to the new skill body, `python3 scripts/lint.py` reports 0 ERROR on the main checkout, and the full gate passes on the integrated tree.
  - Out of scope: releasing or tagging npm/GitHub packages (the owner's publish policy decides).
  Gate: pass scripts/gate at a6d4fab2 2026-12-24

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | 18 in two batches (Step 2: 2 blind + 4 new for H1/A1; Step 3: 4 blind + 8 new for H2–H5; one tuning round adds 2 per affected row) | six distinct dry-run scenarios covering every rule branch and gate attack across Pass 1–5, fallbacks, exits, and away Go portability, each new row run twice on frozen text | each step's arm batched together | `CONCEPT.md` edge accounts, `README.md` / `docs/guides/workflows.md` / `index.md` / `CHANGELOG.md` drafts |
| Review round (1–3 min each) | 3 (state model; Step 2; Step 3) | state model gates authoring; Step 2 proves Pass 1–2 + graph + handoff edit before Step 3 finalizes deploy | Step 3 and Step 4 closeout combined when landed in one run | none |
| Local full gate (about 7 min) | 1 | integrating session only | with other items landed in the same run | closeout notes |

## Notes

- **Why this waits for `332-council-brief-collects-all-owner-prompts`:** Step 2 authors `bc-council-create-plan` to load `bc-council-mode` Protocol step 1 by pointer for multi-prompt verbatim owner-word collection, driver-suggestion flagging, and the mid-chat preview pause. Step 1 (state-model review) touches no files and may start earlier if the owner asks.
- **Overlap with other open items:** `324-handoff-pickup-before-pipeline-work` and `331-record-plan-and-build-drivers` also edit `concepts/bc-draft-to-ready/body/SKILL.md` and `concepts/relationships.json`. Step 2 locates the settled-source handoff list by quoted text (not line number) and merges cleanly.
- **Lint note on repeated text:** `scripts/lint.py` rejects 40+ word near-verbatim paragraphs copied from another concept body. Point to `bc-council-mode` for roster, launch, brief, and contributions rather than copying prose, and keep the sandbox-copy wording concise and specific to this workflow's artifacts.
- **Live test:** the owner's first real run of `/skill:bc-council-create-plan` is its live test; record the outcome in `CONCEPT.md`.

## Replan notes

### 2026-12-24

- **Trigger:** two blocking plan reviews in a row found new sequences, so the review-loop stop rule applies. The second review's two: a partial Touch 2 answer could still launch Pass 4 (must stay in `awaiting_forks` until everything shown is answered), and a steal proposed by two seats was downgraded to a candidate whenever Touch 2 ran (must stay binding).
- **Driver's decision:** correct both, then change the check instead of reviewing the whole plan again. An independent agent writes a pure model of Tables 1 and 2 and runs it on generated histories.
- **Forbidden outcomes:** Pass 4 starts with a shown fork, question or unresolved fact unanswered; the driver writes or chooses plan content; a plan's author checks its own version; a corroborated steal is treated as optional; an unmentioned steal, verified fix or owner answer disappears; a second autonomous rebuttal or repair starts; a run ends with a sandbox copy left; a state is reached with no way forward; an owner answer is invented.
- **Changed:** step 1's Done when, and the requirements cells above. Steps 2 to 4 are unchanged.

## Outcome

`bc-council-create-plan` is linked on the shared bus, Pi and Claude Code, and runs only on Pi. All six creation rows (H1 to H5, A1) held 2 of 2; six of the ten graded cases carry over from the set before the last wording change, which a reviewer found does not apply to them. It took three wording rounds, two of them approved by the owner beyond the planned one. `bc-draft-to-ready` now keeps planning when a settled plan carries an investigation step. With saved state that held 2 of 2; without saved state it failed 0 of 2, and the owner moved that fix to `336-plans-mark-unproven-assumptions`. Full gate at `a6d4fab2`, tree `cb7c20f6`: 1629 passed, 16 skipped. No live council has run yet.
