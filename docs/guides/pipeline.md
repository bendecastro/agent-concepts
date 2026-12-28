# The plan→execute loop

Type `/bc-draft-to-ready` to start planning. In Pi, put `skill:` in front of every skill name here: `/skill:bc-draft-to-ready`.

Use `/bc-draft-to-ready` to turn an idea into ready work. Build it in a normal session or use `/bc-ready-to-done` to build the queue while you're away.

**Before you run the build pipeline:** You need a Git repository with worktrees, ready work items or GitHub issues, and a tool that can launch [fresh agents in auditor, builder, planner and reviewer roles](#what-the-pipeline-needs). The pipeline lands changes on the target branch. It can keep commits local or push directly to that branch if authorized. It does not open pull requests.

If your team requires approved pull requests, skip `/bc-ready-to-done`. Run [planning](../../concepts/bc-draft-to-ready/body/SKILL.md) and [review](workflows.md#bc-code-review) separately, and use your team's usual pull request process. The [install packs](install-packs.md) list the skills each of those workflows needs.

Terms such as PRD, ADR, driver and preflight are defined in the [glossary](../../glossary.md).

```
  idea / issue / bug report
   │
   ▼   /bc-idea-to-draft (sort; or keep as idea, ask for info, drop, hand to a person)
   │
  drafts: `work/1-drafts/`
   │
   ├──► /bc-prototype (optional evidence for state/UI uncertainty)
   │
   ├──► /bc-improve-codebase-architecture (optional architectural runway)
   │
   ▼   /bc-draft-to-ready   ── interactive planning (human in the loop) ──┐
   │     grilling ─► bc-domain-modeling ─► bc-prd-drafting ─► [publish PRD issue] │
   │                                     └► bc-plan-slicing ─► [publish slices]
   │                                    (slices finalized by the agent)     │
   │     (no tracker: slices become the work item's steps; no issues)       │
   ▼                                                                        │
  ready queue: work items in `work/1-ready/` ◄────────────────────┘
               or ready-for-agent issues
   │
   ├──► attended (standard): "continue the work" in a session
   │
   ▼   /bc-ready-to-done ── unattended execution (AFK) ──┐
   │     loop: claim next ready item or issue                         │
   │       └► fresh worker: bc-tdd OR bc-diagnosing-bugs ─► validate        │
   │            └► deterministic gate ─► tiered review                │
   │                 (tier 1: combined; tier 2: Spec + Standards axes)
   │                 └► same-worktree rework/re-review (up to 3 cycles)
   │                      └► driver-owned local commit (per step)
   │       └► batch end: one full gate by default on the combined tree ─► one push ─► close
   │       └► terminal outcomes: HUMAN_BLOCKED / REWORK_DEFERRED / SYSTEMIC_FAILURE
   ▼                                                                       │
  shipped (trunk) ◄────────────────────────────────────────────────────────┘
```

## Optional architecture feedback edge (bounded, not an autonomous phase)

```text
bc-draft-to-ready → bc-ready-to-done → optional observation inbox
                                      → human-approved bc-improve-codebase-architecture → bc-draft-to-ready
```

After a landed issue, `bc-ready-to-done` may prepend at most one bounded structural observation to the project's declared context inbox. New entries are written in the consumer's current newest-first order, so bounded reads cannot hide new observations below older history. This is a separate context-only, non-authoritative update. `bc-improve-codebase-architecture` verifies the open evidence before exploration and keeps its existing human decision points: choosing a candidate, and the grilling. This is feedback, not another autonomous drain phase or a direct issue-creation path: only the human-approved route back through `bc-draft-to-ready` can turn a verified runway candidate into planned issues.

## Setup (once per repo) — `/bc-setup-project`

Run `/bc-setup-project` once. For a fresh code project it creates a root `AGENTS.md` and keeps project knowledge in ordinary folders:

- `work/0-ideas.md` holds undecided ideas. Incomplete plans stay in `work/1-drafts/`. The owner can set a draft aside in `work/1-shelved/` after [reader verification](workflows.md#shelf-acceptance-checklist-for-maintainers). It remains decided work, but batch planning and drain skip it. Asking to plan that item restores it as a draft; discussion alone does not. Complete new plans can enter `work/1-ready/` directly; existing drafts move there with `git mv`. Ready items move to `work/2-active/` when claimed. Finished or dropped work goes to `work/3-done/YYYY-MM/` or `work/4-dropped/YYYY-MM/`. `work/README.md` shows the work index. The owner can add `work/order.md` to rank unshelved open items; setup does not create that file.
- Decisions and research go in `docs/decisions/` and `docs/research/`; the domain glossary is `docs/glossary.md`.
- `.bc-agent/` holds agent mechanics: `AGENTS.md` (including the **Where things go** table), `map.md`, `log.md`, `conventions/`, `references/`, `templates/`, and `scripts/`, plus git-ignored session handoffs in `handoffs/`. The planning and execution skills use the table to find project paths.

For indexed projects, “carry on” starts with [read-only discovery](../../concepts/bc-handoff/body/work-entry.md): waiting handoffs, Active work, then the saved Sequence before ordinary rank. When those choices compete, one question offers the ordinary alternative and a run through the next stop with the displayed commands. Only an explicit run answer goes to [`/bc-continue-work-sequence`](workflows.md#bc-continue-work-sequence); choosing the order alone does not. If that skill is missing, the agent stops and names [its pack](install-packs.md#bc-continue-work-sequence). [Command checks](../../concepts/bc-continue-work-sequence/body/SKILL.md#command-checks) bind the answer to the reviewed plan and installed skill; a saved task never invokes a shell. For existing instructions use the [reviewed entry edit](../../concepts/bc-setup-project/body/MIGRATIONS.md#indexed-work-entry).

Setup can also offer a `publish.yaml` push-authorization rule if the project will use unattended pushes.

### What the pipeline needs

`/bc-ready-to-done` checks that your harness can launch fresh subagents and has executable roles for the auditor, builder, planner and reviewer. If the harness cannot launch them or any role is missing or does not meet the job's limits, the pipeline stops before claiming work. To work from GitHub issues, also install and sign in to the [GitHub CLI](https://cli.github.com/) (`gh`); `/bc-setup-project` checks it when the project has a GitHub remote, and local work items do not need it.

In Pi, the [Pi install](../../README.md#pi) brings `pi-subagents` and the pipeline's auditor, builder, planner and reviewer [roles](../../concepts/bc-ready-to-done/body/roles.md), with nothing to copy. If `pi-subagents` is missing, the pipeline offers to install it, then asks you to restart Pi.

### Optional machine tools

The skills name a few machine tools a project may have configured. None is required; without one, the agent does this:

| Tool | If you have not configured one |
|---|---|
| Guarded pytest runner | Run plain `pytest` in the project environment. Use `tmp_path` for test fixtures, clean up temporary files even on failure and do not set a custom `--basetemp`. |
| Storage health check | Skip the check and say so in one line of the run report. If a configured check fails to run or reports critical or unknown health, stop and report it. |
| Wrapper for heavy checks | Run the project's full validation command directly. The session combining the changes runs it, not each worker. |
| Publish-policy checker | The pipeline uses its bundled checker. With no policy file, it asks once before pushing if you can answer; otherwise it commits locally and pushes nothing. |

## The two halves

**Intake — `/bc-idea-to-draft`** (interactive, as needed). Sorts chat notes, ideas-file lines and issues into drafts for planning, and files only what you confirm. Ideas that are not ready are kept, sent back with a question, dropped with a reason in `work/4-dropped/`, or handed to a person. Planning is left to `/bc-draft-to-ready`. (Old name `/bc-triage` still works.)

**Evidence / runway — `/bc-prototype` and `/bc-improve-codebase-architecture`** (interactive, optional). Use prototypes when a state/UI decision needs a throwaway artifact before the PRD. Use architecture review when a feature or bug exposes poor seams and needs a deep-module plan before slicing.

**Planning — `/bc-draft-to-ready`** (interactive, run once per feature). On indexed projects, the planner checks the saved line before choosing work. It uses the same run choice as carry-on. For ordinary planning, it grills the idea one question at a time, captures the domain model inline (glossary + ADRs), drafts a PRD, then slices it into vertical tracer bullets (small pieces that each run the whole path from user action to result). It publishes only complete plans to ready, including an independent plan check or a valid skip. With a tracker it also publishes the slices as `ready-for-agent` issues in dependency order. The agent finalizes slices without an approval stop. Composes model-invoked disciplines only (`bc-grilling`, `bc-domain-modeling`, `bc-prd-drafting`, `bc-plan-slicing`) — never the user-invoked single-step orchestrators.

**Building — attended (the standard way).** Open a session and tell the agent to continue the work. It follows the project's work rules in `.bc-agent/AGENTS.md`: it reads the active items and checks for a live holder before resuming unfinished work. Then it takes the next item in pipeline order and ticks the steps as they land, using your own agent, skills and checks. It asks you when something is unclear.

**Building — unattended, `/bc-ready-to-done`** (AFK, for when you are away; use `/bc-ready-to-done` if the old `/bc-pipeline-to-done` alias does not load). On indexed projects it checks the saved line before choosing a source, even with no Ready items. It uses the same run choice as planning. A recorded exception names the deferred work and leaves rank alone. It builds the same queue from one of two sources: work items in `work/1-ready/` whose blockers are done, or GitHub issues labelled `ready-for-agent`. A linked draft cannot start from an issue either. For a legacy `work/1-planned/` project, run `scaffold.py --migrate-work-layout` from `bc-setup-project` before draining. While you are away, an unresolved order choice waits; covered work can continue. The extra checks cost more tokens and take longer than attended work.

- **Claim.** The driver claims each unit before any work starts so two drivers cannot build the same thing: a no-force `bc-drain-claims/issue-<n>` or `bc-drain-claims/item-<slug>` branch on the remote recorded at publishing preflight. A work item is claimed whole; one builder works through its steps in order and ticks each as it lands. With no Git remote, only one driver may run, the committed move of the item to `work/2-active/` is the claim, and the run commits locally without pushing.
- **Audit and build.** High-risk units get a read-only audit first. A **fresh builder** then builds the unit test-first (or runs `bc-diagnosing-bugs` for bugs) in its own worktree; it cannot commit, push, or change the issue or work item. Performance, size, memory and structure fixes follow the [builder's guardrails rule](../../concepts/bc-ready-to-done/body/execute-issue.md#build-loop).
- **Review and land.** A deterministic pre-review gate (an automated check with fixed rules, not an agent's judgment) runs, then tiered review: tier 1 uses one combined reviewer, while tier 2 uses two independent axes (Spec and Standards). The driver commits a step on the local target branch (with its tick or issue update) only when every review approves the exact final diff. By default the driver runs one full gate at batch end. It may schedule an earlier gate for a concrete reason, such as a risky migration that later steps depend on. Only a passing final gate on the combined tree lets the driver push once to the preflight-recorded target branch and close the finished issues and items. A failing gate names the step from the failing tests, gets a reviewed fix, and is rerun. Material findings receive bounded same-worktree rework/re-review for up to three cycles. A finished work item gets its Outcome filled and moves to `work/3-done/`.
- **Outcomes.** `HUMAN_BLOCKED` for a human decision, unavailable access, contract clarification, or irreparable environment repair; `REWORK_DEFERRED` when fixable findings outlast the round or token bound; `SYSTEMIC_FAILURE` for repeated tooling, base, or environment failure. A work item that needs a decision is parked: the driver moves the item to `work/1-drafts/`, adds `Waiting on owner: <question>` and moves on. The driver holds every claim taken in the run, including parked and deferred items, until the batch push succeeds (or local closeout in local-only mode). After you answer, record the answer, clear the waiting line and move the item back to `work/1-ready/` if it is ready. A ready item sent back for replanning also moves to drafts; an active item being replanned stays active with `Replanning:`. An in-scope item returned with `Replanning: <reason> — decides: agent` gets one automatic replanning attempt per request from a separate planner and an independent `bc-code-review` plan check before resuming. Preflight (the checks and decisions made before a run starts) is the only planned human decision point.
- **When the driver starts another run.** If you asked for an open-ended drain of work items, the driver continues in the same session when an in-scope item becomes newly eligible because a clean closeout moved its blocker to `work/3-done/` or an independent plan review approved its bounded replan (and resumes in the same run when nothing has landed yet). Any landed work must have cleared closeout, the final gate, publication (or local closeout), and any required release, with no unresolved claims or non-bounded stops; a safely recorded bounded replan hold does not block unrelated items from continuing. The driver reports why it continues or stops. It keeps any limits you gave, never widens a saved-line choice, override or request for named items, one run, or local-only work, and stops if the choice between work items and issues is open. Each new run repeats preflight and has its own gate; permission to push in one run does not carry over to the next.


## Composition map

| Layer | Skills |
|---|---|
| User-invoked setup | `bc-setup-project` (scaffolds the per-repo workspace) |
| User-invoked orchestrators (loop) | `bc-draft-to-ready`, `bc-ready-to-done` |
| User-invoked intake / exploration | `bc-idea-to-draft`, `bc-prototype`, `bc-improve-codebase-architecture` |
| User-invoked single-step (standalone) | `bc-to-spec`, `bc-to-tickets` |
| Model-invoked disciplines | `bc-grilling`, `bc-domain-modeling`, `bc-prd-drafting`, `bc-plan-slicing`, `bc-research`, `bc-tdd`, `bc-diagnosing-bugs`, `bc-codebase-design`, `bc-optimize-code`, `bc-code-review` |

`bc-to-spec` and `bc-to-tickets` remain for one-phase-at-a-time publication. For a standalone interview and domain capture, use `bc-grilling` + `bc-domain-modeling` directly. The loop orchestrators inline the *disciplines* beneath them so nothing is duplicated and no orchestrator calls another orchestrator.

## Safety posture (execution)
- **Push is authorization-gated.** [Pipeline preflight](../../concepts/bc-ready-to-done/body/SKILL.md#preflight--before-the-loop) uses the overlay's checker or the bundled one. If there is no policy file, the driver asks once for this run's target-branch push when the owner can answer, or commits locally and pushes nothing when they cannot. A yes sets single-driver mode and does not authorize claim-ref writes, issue changes, or a policy change.
- **Trunk-based, not PR-per-slice** — so dependency-ordered slices see prior work, and it matches what `publish.yaml` authorizes.
- **Parallel-safe claiming** — when authorized, drain runners claim through a remote `bc-drain-claims/issue-<n>` or `bc-drain-claims/item-<slug>` branch before working a unit; concurrent runners skip units they fail to claim. Local-only runs use one driver and no remote writes.
- **Bounded outcome handling** — fixable material findings use same-worktree rework/re-review for up to three cycles and then `REWORK_DEFERRED`; `HUMAN_BLOCKED` and `SYSTEMIC_FAILURE` remain distinct classifications.
- **Completion gate reads the project's own validation conventions**, not a hardcoded test command. Builders run focused checks for the affected surface. They hand off the full Test levels block when test-first applies, or a reasoned `Test levels: not applicable: …` line otherwise; either way they report only checks they ran.
- **Tiered review gates landings** — the deterministic gate runs first; tier 1 uses one combined reviewer, while tier 2 uses two independent axes (Spec + Standards), with one-way escalation on gate rejection or a Critical finding.
- **Optional bounded improvement** — after a slice is GREEN, the per-issue agent runs `bc-optimize-code` *only when* the issue targets a measurable metric; a change is kept only if correctness still holds and the metric provably improves, else reverted. No metric ⇒ skipped (never optimize blind).

See [`work/3-done/2026-08/011-bc-grill-to-ship-loop.md`](../../work/3-done/2026-08/011-bc-grill-to-ship-loop.md) for the design rationale and `concepts/<name>/CONCEPT.md` for each skill's decisions.
