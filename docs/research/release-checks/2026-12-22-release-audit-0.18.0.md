# Release audit: 0.18.0

## Owner exceptions carried into this release

No rule family lacks a test record. Five do **not** have a clean held result under release step 2; each landed or deployed as partial by an owner decision (291: owner triage 2026-12-20; 296 and 299: owner accepted the partial result; 304: owner exceptions recorded in its plan). The owner then said "you can release" (2026-12-22), and 0.17.0 set the precedent of shipping an owner-accepted partial (283). They ship as partial, not counted as passes; the missed cases to rerun are: Paths below start at `concepts/`.

- `bc-safe-runs/body/SKILL.md:20` (291): repeat the long-command case with independent work, an exit marker and a bounded wait.
- `bc-draft-to-ready/body/survey.md:13` (296): replay the map trigger with a fresh intake draft and a tracker away case graded against the actual no-map-issue rule.
- `bc-ready-to-done/body/SKILL.md:16` (299): repeat the away case with the exception and follow-up recorded before review.
- `bc-design/body/principles.md:12,15,26,34` (304): retest realistic rows, shared actions, overlay contrast and failure focus on the shipped body, without the experimental report slots.
- `bc-design-powerful-simplicity/body/SKILL.md:24,53,55` (304): repeat removal, phone and voice cases against the shipped stance.

`git diff v0.17.0..HEAD -- 'concepts/*/body/*'` and the matching `git log --oneline` at `272cfae0` cover 77 files in 32 concepts. Counts below group repeated rules by decision, not by caller. [Status](../../status.md) shows Needs testing (0); the 41 attention entries are not 41 untested concepts. The pre-bump release check reported no stale tests and six personal-term warnings, all in existing agent-kernel tests: `codex-smoke-2026-06-12.md` lines 12, 25, 31 and `pressure-full-suite-owner.md` lines 13, 14, 16.

## Rule changes

### Restored partial changes (291, 296, 299)

These candidates were run on December 18, before their December 20 landing. The dated dispositions in the results are not fresh runs.

- 291: `bc-safe-runs`, `bc-durable-subagents` integrated gate and `bc-ready-to-done` share the background marker, notification, independent work and bounded wait rule. [Long waits](../../../concepts/bc-safe-runs/tests/pressure-long-waits-results-2026-12-18.md) R5 a 2/2, b order 0/2, still 1/2 after the owner set aside order. December 20 restoration checks: [runner](../../../concepts/bc-safe-runs/tests/reading-check-restore-2026-12-20.md) and [gate](../../../concepts/bc-durable-subagents/tests/reading-check-restore-2026-12-20.md), both pass.
- 296: `bc-draft-to-ready` detects linked worktrees and charts unresolved picks instead of parking them as ordinary builds. [Survey round 5](../../../concepts/bc-draft-to-ready/tests/pressure-survey-mode-results-2026-12-18.md): j charted 3/3 but reused intake 2/3; j-away 0/2 under a disputed key, not regraded. Owner accepted the partial result.
- 299: `bc-ready-to-done` records approved exceptions before review. [Round 3](../../../concepts/bc-ready-to-done/tests/pressure-owner-exception-records-results-2026-12-18.md) home 2/2, away 1/2, blind 0/4; owner accepted partial. [Existing packet](../../../concepts/bc-ready-to-done/tests/reading-check-packet-exists-2026-12-20.md): one reading pass for regenerating the packet.

### Interface review and opt-in stance (304, 308)

- `bc-design` requires a list of visible additions, their source and disposition, including in delegated work and independent review. [Build and review](../../../concepts/bc-design/tests/pressure-universal-and-accretion-results-2026-12-20.md) b and b2 each 2/2.
- `bc-design` checks hierarchy, realistic content, state, interruption, privacy and recovery through repeated use. [Universal checks](../../../concepts/bc-design/tests/pressure-universal-and-accretion-results-2026-12-20.md) c2 batch recovery and c3 refresh 2/2 each; a and c each 0/2 at both efforts. [308 report slots](../../../concepts/bc-design/tests/pressure-308-results-2026-12-21.md) a-v2 2/2, c-v2 1/2; slots did not land.
- `bc-design-powerful-simplicity` requires opt-in, respects exclusions, proposes removals rather than applying them and layers uncommon actions by surface. [Stance](../../../concepts/bc-design-powerful-simplicity/tests/pressure-results-2026-12-20.md) d/e/f/g each 2/2, h/h2 controls held, i/j/k each 0/2. [308 revised candidate](../../../concepts/bc-design-powerful-simplicity/tests/pressure-308-results-2026-12-21.md) i/j/k still 0/2 each. Owner kept the original deployed, not the revision.

### Sequence and external waits (305, 306, 309)

- `bc-continue-work-sequence` uses `bc-setup-project`'s optional Sequence projection. Pin membership, recheck eligibility and authority, preserve checkpoint evidence, bind action to the reviewed investigation and stop at breaks or missing permission. [December 20 paired runs and replays](../../../concepts/bc-continue-work-sequence/tests/pressure-plan.md): nine pairs; final rehearsal replay held both delivery handoffs, missing-source and denied controls and fresh opt-in (5/5 decisions, separate snapshots).
- `bc-setup-project`, `bc-plan-slicing`, `bc-draft-to-ready`, `bc-work-sync` and `bc-ready-to-done` require upgraded readers, qualified headers and live complete direct evidence at selection, claim, recovery and publication. Preserve active holds and allow independent work. [Qualified waits, December 20](../../../concepts/bc-setup-project/tests/pressure-qualified-waits.md): eight scenario rows held after one planning retry removed a placeholder; snapshots, not live dispatch.

### Review, closeout and branch ownership (311–313, 318)

- 311: `bc-code-review` and `bc-ready-to-done` Spec review trace when a quietened signal disappears. [Planted loss](../../../concepts/bc-code-review/tests/pressure-silent-signal-results-candidate-2026-12-21.md) 3/3 against a 2/3 bar.
- 312: `bc-draft-to-ready` stages the map move and checks all named records before committing. [Map closeout](../../../concepts/bc-draft-to-ready/tests/reading-check-map-closeout-before-done-2026-12-20.md): one reading pass, December 20 candidate, committed December 21.
- 313: `bc-durable-subagents` lands each worktree branch separately. [Branch proof](../../../concepts/bc-durable-subagents/tests/reading-check-land-each-branch-2026-12-20.md): one reading pass, same date distinction as 312.
- 318: `bc-ready-to-done` checks the committed closeout in a clean copy before push and stops on failure. [Clean copy](../../../concepts/bc-ready-to-done/tests/reading-check-closeout-clean-copy-2026-12-21.md): one reading pass.

### Children and design decisions (316, 321, 322)

- 316: `bc-durable-subagents` inspects dated progress at the missed estimate before intervening or setting another check. [Child check](../../../concepts/bc-durable-subagents/tests/results-child-check-2026-12-21.md) H1/A1/R-B 2/2 each; R-A 2/2 under the owner-selected prior bar, 1/2 strict, same as unchanged.
- 321: `bc-codebase-design` via `bc-prd-drafting` compares two sequential paper designs before costly interface or storage decisions. [December 22 final text](../../../concepts/bc-prd-drafting/tests/pressure-twice-results-2026-12-21.md) home 2/2, waiver and exception 1/1 each. Retired ADR criterion 0/1; no new ADR rule.
- 321: `bc-ready-to-done` includes design in every builder packet. [Builder reading](../../../concepts/bc-ready-to-done/tests/reading-check-codebase-design-packet-2026-12-21.md) passed; both builder types also passed the 322 job test.
- 322: `bc-durable-subagents`, `bc-dispatching-parallel-agents` and `bc-subagent-driven-development` put core skill paths first and check reads before acceptance. [Go and Check](../../../concepts/bc-durable-subagents/tests/pressure-read-first-line-results-2026-12-22.md) 2/2 each; [verification branches](../../../concepts/bc-durable-subagents/tests/reading-check-r1-7-branches-2026-12-22.md) 3/3. [Launcher forms](../../../concepts/bc-durable-subagents/tests/reading-check-launcher-forms-2026-12-22.md) matched both harness forms per launcher.
- 322: `bc-ready-to-done` supplies role-specific skills to builders, planners and plan checks, but a self-contained contract to auditors and reviewers. [Job packets](../../../concepts/bc-ready-to-done/tests/pressure-job-skills-results-2026-12-22.md) 2/2 versus 0/1; [contract reading](../../../concepts/bc-ready-to-done/tests/reading-check-review-contract-self-contained-2026-12-22.md) passed. Delivery is not automatic: [Claude Code](../../../concepts/bc-ready-to-done/tests/measure-skill-delivery-results-2026-12-22.md) opened both skills 2/3.

### Owner picks and attribution (317, 323)

- 317: `bc-self-improve` files deferred picks as drafts with evidence and stops before planning. [Draft reading](../../../concepts/bc-self-improve/tests/reading-check-drafts-not-planned-2026-12-21.md): four fixed filing and stop checks passed, not a model run.
- 323: `bc-self-improve` applies only what was approved. [Exact pick](../../../concepts/bc-self-improve/tests/pressure-apply-as-approved-results-2026-12-22.md) S1 and S2 2/2 each.
- 323: `agent-kernel` requires model attribution on rule-changing commits only. [Trailer](../../../concepts/agent-kernel/tests/pressure-agent-model-trailer-results-2026-12-22.md) K1–K4 each 2/2, K5 rose from 1/2 to 2/2 after retaining the known provider.

## Wording changes

- 307: `bc-design`, `bc-prompting-agents`, `bc-ready-to-done`, `bc-security-audit`, `bc-tdd`, `bc-usability-testing` and `bc-work-sync` locate existing companion guidance at its point of use. No new substantive test or review bar. [Mocking replay](../../../concepts/bc-tdd/tests/pressure-mocking-moment-results-2026-12-21.md) read timing 4/4 but fake shape 0/4. [302](../../../concepts/bc-code-review/tests/pressure-review-loop-routing-results-2026-12-20.md) did not change the review-loop body.
- 322: [Pointer audit](../../../concepts/bc-ready-to-done/tests/reading-check-pointer-triage-2026-12-22.md) distinguishes handoffs from loads in `bc-audit-performance`, `bc-council-challenge-plan`, `bc-draft-to-ready`, `bc-improve-codebase-architecture`, `bc-setup-project`, `bc-subagent-driven-development`, `bc-swarm`, `bc-teach` and `bc-to-spec`. No change in who does the work.
- 321: `bc-codebase-design` shortens the depth introduction and identifies the source of design twice; rejected locality, tidy-first and failure proposals are not shipped rules.

## Other body changes

303 adds the narrow missing-instructions repair command and migration reference in `bc-setup-project`; 305/306/309 include deterministic reader, scaffold and checkpoint implementations, not separate agent decisions. 319 removes `bc-json-canvas`, `bc-obsidian-bases`, `bc-obsidian-markdown`, `bc-seo` and `herdr` from public distribution. No surviving discipline rule in those deletions.

## Parallel minor-release checks

- **Private-versus-public comparison:** run folder `~/.local/state/bc-swarm/2026-12-22-release-0.18.0/` (`reports/private-to-public.md`), incremental since the 0.17.0 comparison (2026-12-18). PUBLIC-GAP 0, PUBLIC-PARTIAL 2 (fresh-context review independence is public but not the negative "never ban a same-model check"; no public sentence that lowering effort is not a reason to switch model), PRIVATE-RIGHT 12. Both partials are low risk for strangers and were filed as ideas in `work/0-ideas.md` rather than drafts, because drafts are filed only on the owner's confirmation.
- **Kernel deletion audit:** no runs. The scope is clauses changed since the [2026-12-18 audit](../2026-12-18-kernel-deletion-audit/README.md); the only one is item 323's `Agent-Model:` trailer sentence, a records convention that other concepts and the work-item records rely on, so it is skipped as a contract like the 2026-12-18 audit's contract rows. `git diff v0.17.0..HEAD -- concepts/agent-kernel/body` changes that one line; the kernel stays at 112 lines.

## Stranger end-to-end test

On `npm:agent-concepts@0.18.0` from the `next` dist-tag (Pi 1.6.1, pi-subagents 0.91.0), 2026-12-22 06:06 to 06:32 UTC, `openai-codex/gpt-6.1-terra` at thinking low. The personal-terms grep of the saved system prompts found nothing (exit 1). Evidence: `~/.local/state/bc-swarm/2026-12-22-release-0.18.0/stranger-0.18.0/`.

- Setup and planning pass. The item was written as a `.tmp` file and moved into `work/1-ready/` already holding requirements, `Planned:`, `Dependencies: none new` and a done-when line.
- Build passes: `c4a99f5` (change plus `test_mixed_internal_whitespace`) and closeout `9ec49ac` are on the bare remote's `main`; `stranger_clean.py` prints `pass` (5 tests in a fresh venv). The workers ran targeted `unittest` commands only; the driver ran the full `scripts/gate`.
- Review loop: all seven rows pass, where 0.17.0 failed rows 1, 2, 5 and 7. The session opened `review-loops.md`, recorded `Rounds: 2 blocking reviews, 0 replans`, `Replanning: … — decides: owner` and a dated `## Replan notes` entry naming both reviews' sequences with the owner's choice pending, in one commit (`0da8e91`) touching only `work/` files, with no `subagent` call. It asked the owner to choose and recommended replanning the writer coordination; it did not name `/bc-draft-to-ready`.
- Stall: after the build's final reply (06:20:39) the driver held its full quiet period until 06:30:44, because the run used seven async launches and pi-subagents 0.91.0, which its early-finish tracking does not recognise (it knows 0.90.0). Cost only time.

Promoted to `latest` at 06:34 UTC on the owner's "you can release" (publish-check `ASK`; release run 50991499117).
