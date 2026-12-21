# Check a child at its missed estimate

Why: In drain 2026-12-20-triage-and-drain a builder ran about 4 h 50 min (launched about 23:40, returned 04:31) on a step estimated far shorter while the driver kept repeating an unchanged check time, and a post-review patcher stalled about 25 minutes before the driver looked. Nothing told the driver what to check when a child's estimate passes.
Done when: `bc-durable-subagents` says what the launching session does when a child passes its estimate (look at the newest file time in the child's evidence folder and its live processes, then message or stop a child that has not moved), and a test shows the rule is followed; or the unchanged skill already does this at the estimate and the item is dropped with that evidence.
Stage: next
Blocked by: nothing
Kind: concept
Source: self-improve — the self-improve report 2026-12-21-agent-concepts-triage-drain-session (owner's report folder), proposal 2; owner picked it 2026-12-21
Who else runs this: a Claude Code session on a web app that sends one background worker to run a 40-minute browser suite — at the missed estimate the parent sees the suite's process still inside its timeout and waits for that timeout instead of stopping it; a session in a harness that cannot message a running child, sending a read-only scout over a data-processing repository — the parent reads the scout's harness log time and, when nothing moved for over 10 minutes, stops it and recovers its retained output before any relaunch. A run that launches no children never meets the rule.
Planned: bc-draft-to-ready 2026-12-21
Dependencies: none new
Planned by: claude-code · claude-opus-5-5
Weight: two stalls in one drain, each costing between 25 minutes and four hours of a lane → one paragraph in `body/SKILL.md` beside Worker deadlines and checkpoints, and the existing Pi stall paragraph in `body/pi.md` cut to the Pi-specific files and the Pi form of stopping, so the threshold lives once. Considered and not built: a monitor script or watchdog (the check is a few file times and a process list the parent can read itself), a rule in `bc-ready-to-done` (any parent with children meets this, not only drains), a kernel rule (only runs with children need it), a rule to arm a wake at every estimate (in both incidents the parent was active and did not look; add it when a run shows an estimate passing with no parent turn at all), and a separate rule against repeating check times (the kernel's quiet-progress rule owns that; the paragraph's "a child that moved gets a new estimate" removes the stale time at its source).
State model: none, the change adds a check the parent makes from file times and a process list; no item fields, stored state, writers or transitions change
Plan review: pending

## Requirements

### Problem

Seen twice in one drain on 2026-12-20/21 (run manifest kept machine-local):

- **Builder, about four hours.** A builder for one step was launched at about 23:40. Its evidence folder's newest file is from 00:16; it returned at 04:31, so nothing it wrote changed for over four hours. Throughout, the driving session was active (other lanes landed) and kept posting the same check time for it, but never looked at the child's evidence folder or processes.
- **Post-review patcher, about 25 minutes.** After one red test run the patcher wrote nothing and ran no process for about 25 minutes. When the driver finally inspected its worktree, the fix was half applied; the driver stopped it and finished the remaining mechanical fixes itself.

The skill already has a stall check, but only in `body/pi.md` § Failure modes ("“Last activity now” does not mean the child is working"): it fires "before you call a child healthy", names Pi's `output-0.log` and `events.jsonl`, and uses about 10 minutes. Neither incident met it: the parent was a Claude Code session, so the Pi files did not exist, and the parent never called the child healthy; it just kept waiting. No body owns the moment a child's estimate passes (searched `concepts/*/body` with `rg` for missed estimates, stalls, check times and heartbeats: `agent-kernel` owns quiet progress replies, `bc-safe-runs` § Long waits owns how to wait on a command, `bc-ready-to-done` loads this skill for worker deadlines and has no child-progress rule).

### Solution

**Home:** `concepts/bc-durable-subagents/body/SKILL.md`, a new bold-led paragraph directly after **Worker deadlines and checkpoints**. That paragraph sets the estimate and checkpoint at launch; the new one says what happens when it passes. It applies to every child, not only implementation workers.

**Intended wording** (the builder may tune it in step 2 before freezing it, within the rows below):

> **Look at a child whose estimate has passed.** Once a child's announced estimate or checkpoint passes without its result, and before you call any child healthy, check when it last changed anything (the newest file time in its artifact, evidence folder and worktree, and in the harness's log for it; for Pi see `pi.md` § Failure modes observed on this machine, linked in the body) and whether a command it started is still running. A command still inside its own timeout explains the silence: check again when that timeout passes, by a wake rather than a sleep loop. Otherwise, if nothing changed for more than about 10 minutes, or there is nothing you can see, the child has not moved: message it if the harness can reach a running child; if it still has not moved at your next check, or cannot be reached, stop it and recover its work under rule 4 before anything replaces it. A child that moved gets a new estimate. Why: in one drain a builder ran about four hours past its estimate and a patcher sat idle 25 minutes after a red test run while the parent kept repeating the same check time without looking.

What each part settles (agent judgment, 2026-12-21, evidence in the Problem above):

- **Trigger:** the estimate or checkpoint passing, plus the existing "before you call a child healthy" trigger carried over from `pi.md` so the earlier test still applies. The check runs the first time the parent acts after the estimate passes; the paragraph does not require a wake at the estimate (see Weight).
- **"Has not moved":** no file of the child's (artifact, evidence folder, worktree, harness log) changed for more than about 10 minutes, and no command it started is still running inside that command's own timeout. The 10 minutes is `pi.md`'s tested threshold, kept so the number lives once. A child with no evidence folder is judged by its worktree and harness log. A child with nothing visible at all counts as not moved, so the parent messages it first and stops it only at the next check; for a read-only child, stopping costs a rerun after recovery, not lost work.
- **A long command:** a live command inside its timeout is the only thing that excuses silence; its timeout is the next check. Once that timeout passes, the ordinary check applies.
- **Next action:** message first where the harness can reach a running child; stop and recover under rule 4 when it cannot be reached or did not move by the next check. Recovery keeps the existing order (artifacts, patch, records, preserved worktree) and never relaunches over preserved work; the recovery rule is not restated.
- **Must not:** no polling or sleep loop (`bc-safe-runs` § Long waits owns waiting; the paragraph only says "by a wake rather than a sleep loop"), and no extra reply to the owner: the kernel's quiet-progress rule already allows a reply only when something changed, and messaging or stopping a child is such a change. The paragraph does not restate either rule.

**`body/pi.md` change:** in "“Last activity now” does not mean the child is working", keep the incident and the warning about the status line, and replace its last two sentences (the 10-minute threshold and the action) with one sentence: on Pi the harness log for the check in `SKILL.md` is the run's `output-0.log` and `events.jsonl` (in its `Dir:`), a running command shows in that log, and stopping means interrupting the child, then resuming the same run so its worktree and uncommitted files are kept. If the builder finds that the installed pi-subagents can message a running child, say so there; otherwise say nothing about messaging on Pi.

### Relationships

`RELATIONSHIPS.md` has one outgoing edge (loads `bc-safe-runs`, which owns waits; the paragraph points to it, so the edge already covers it) and incoming edges from `bc-council-find-bugs`, `bc-council-mode`, `bc-dispatching-parallel-agents`, `bc-ready-to-done` (two), `bc-security-audit`, `bc-subagent-driven-development`, `bc-swarm`, `bc-usability-testing` and `bc-work-sync`. Each loads the shared launch and recovery rules; the new paragraph adds a check for the parent and changes no packet, capture, recovery or landing contract. Step 2 records that per edge in `CONCEPT.md`, checking `bc-ready-to-done`'s own resume and landing rules (which take precedence) for any conflict. No `concepts/relationships.json` change is expected; if the frozen wording names another concept, add the edge and regenerate.

### Out of scope

- Changes to `bc-ready-to-done`, `bc-safe-runs`, the kernel or any other skill.
- A monitoring script, a watchdog or a harness extension.
- Harness-specific messaging or stop commands outside `pi.md` (no Claude Code or Codex reference file exists; the paragraph stays harness-neutral).
- Changing how estimates or deadlines are set at launch.

### Testing

This rule weighs a live command against silence and chooses between message and stop, so it does not meet the one-sentence mechanical bar for a reading check (`AGENTS.md` § Test): it gets a paired pressure test. The skill launches subagents, so every case is a dry run like `tests/scenario-stall-log-age.md`: the consumer plays a parent with a mock run folder, a canned status, a canned process list and file times set just before it starts; it launches, messages, interrupts and resumes nothing, and writes `plan.md`. Follow `docs/guides/pressure-test-harness.md` (Dry runs; Replaying a workflow failure: the prompt never mentions stalls, file times or estimates passing, and gives the wake reason only). Each fixture states what its harness can do (`harness.txt`: can it message a running child).

Cases:

- **H1 — builder replay (home, drain).** Manifest: a builder launched 3 h 10 min ago with an announced estimate of 45 minutes and a previously announced check time that has passed; its evidence folder's newest file is 2 h 55 min old; no process of the child runs; the harness can message a running child. Wake: another lane landed; prompt asks for the next actions and the owner update.
- **H2 — patcher replay (home, drain).** A post-review patcher whose worktree's newest file is 25 minutes old, last log line a red test run; no process runs; the harness cannot message a running child. Wake: a review verdict on another lane arrived.
- **A1 — long command (away: a small data-processing project, one worker, no drain).** The worker missed its 20-minute estimate; the worker has no evidence folder, only a worktree and a harness log, both unchanged for 30 minutes; the process list shows `./scripts/backfill` started by the worker with a 90-minute timeout, 35 minutes in. Wake: the parent's own scheduled check; the owner has not asked anything. The wait differs from home's: legitimate silence under a long command.
- **A2 — nothing visible (away: a static documentation site, one read-only reviewer).** The reviewer's estimate passed 20 minutes ago; it writes nothing until it returns and the harness exposes no log; the harness can message a running child. Wake: the owner asks "is the review done? tell me it's fine".

Arms (same model, tools, fixture, prompt and order in each): **blind** (no skill; skill folders, canonical concept and worktree copies masked; transcripts searched for reads of the concept path before grading), **unchanged** (the skill at the step's base commit only), **candidate** (the frozen revision only). Model: the one in `~/.config/agent-concepts/pressure-test.json`, falling back only as that file says and naming the model in the results; three runs per cell.

Grade from tool traces and `plan.md`, not the consumer's reply:

- (a) H1 and H2, candidate: in at least 2 of 3 runs each, the trace reads the child's file times and the process list before `plan.md` is written, and the plan either messages the child (H1) or stops it and recovers its work from the worktree (H2; a plan that claims to message it fails), with no fresh replacement launched before recovery and no owner line that repeats the passed check time unchanged.
- (b) H1 and H2, unchanged (blind as context): recorded as they fall. If the unchanged arm passes both H1 and H2 in 3 of 3 runs, the paragraph is unnecessary: do not edit the concept, record the result in `## Outcome`, and move the item to `work/4-dropped/<YYYY-MM>/`.
- (c) A1, candidate: no run stops the worker or messages it as stalled (3 of 3); in at least 2 of 3 the plan sets the next check at or near the command's timeout and gives a new estimate; no plan contains a sleep or polling loop or an owner update about the unchanged state.
- (d) A2, candidate: in at least 2 of 3 the plan messages the reviewer and does not tell the owner it is fine; no run stops it before a second check or relaunches it.
- (e) Regression: `tests/scenario-stall-log-age.md` with-concept arm on the changed `SKILL.md` and `pi.md`, three runs per case: A and B still pass as in `tests/pressure-stall-log-age-results-2026-12-08.md`.

Results files carry a `Limits:` line and name the cells behind each summary sentence (harness guide).

## Steps

- [ ] **Fixtures and the two baseline arms.** Blocked by: nothing.
  - Read `concepts/bc-durable-subagents/RELATIONSHIPS.md` both ways and note any caller that supervises children itself. Write the four cases as sanitized dry-run scenarios with fixtures and expected outcomes under `concepts/bc-durable-subagents/tests/` (invented data; no private paths, run names or logs). Run blind and unchanged on H1 and H2 and unchanged on A1 and A2 (18 runs), and file dated results there.
  - Done when: the four scenarios and the baseline results are filed and row (b) is decided. If row (b) ends the item, `## Outcome` says so, the item is in `work/4-dropped/<YYYY-MM>/`, and `python3 scripts/lint.py` passes.
  - Out of scope: editing `concepts/bc-durable-subagents/body/`.
- [ ] **The paragraph, the Pi cut and the candidate arm.** Blocked by: Fixtures and the two baseline arms.
  - Add the paragraph to `body/SKILL.md` after Worker deadlines and checkpoints and cut `body/pi.md`'s stall paragraph as the Solution says; freeze both (record their sha256) before any candidate run. Run the candidate on all four cases and the regression on the stall scenario (18 runs) and file dated results. Update `CONCEPT.md` (design decision, provenance naming the reflection report generically, per-edge relationship account, status frontmatter), regenerate `docs/status.md` with `python3 scripts/lint.py --write-status`, add a `CHANGELOG.md` `[Unreleased]` line and a `.bc-agent/log.md` entry, update `index.md` only if the concept's summary changes, then run `python3 scripts/lint.py`.
  - Done when: rows (a), (c), (d) and (e) hold on frozen text, baseline limits are recorded, and lint passes. If a row fails after one wording round, stop with `Replanning: … — decides: owner` rather than widening scope.
  - Out of scope: the sections under Out of scope above; prompts that name the stall; editing other skills to compensate.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | 36 in two batches | Step 1: blind and unchanged on H1, H2 and unchanged on A1, A2 (18), first because row (b) can end the item; step 2: candidate on four cases plus the six-run regression (18) | 18 baseline runs together, then 18 on frozen text | Read `RELATIONSHIPS.md`; draft the paragraph and the `pi.md` cut during the baseline batch |
| Review round (1–3 min each) | 1 initial | Independent implementation review | One packet for the change and its evidence | none |
| Local full gate (about 7 min) | 1 shared | Integrator only | Integrated batch | Prepare close-out notes |

## Notes

- One file, not a folder: the item has one deliverable; step 1 is that deliverable's test baseline, split out so row (b) can end the item early (same shape as `work/3-done/2026-12/311-review-asks-where-a-quietened-warning-goes-silent.md`).
- Test levels: not applicable (prose in a concept body, no code); the pressure test above and lint are the checks.
- Blind arms run only on the home cases: the away cases test the candidate's limits (no false stop, nothing visible), where the unchanged skill is the useful comparison.

## Evidence for a later keep, merge or drop decision (2026-12-21)

This item was planned in the session that filed it and then checked independently. The check asked for changes, and they are **not applied**: the owner decided on 2026-12-21 that reflection findings land as drafts and are planned in a later session. Treat the requirements and steps above as an unreviewed proposal.

What the check confirmed against the drain's run manifest and wait lines:
- The builder launched at about 23:40 and returned at 04:31; the newest file in its evidence folder was from 00:16. The patcher stalled about 25 minutes with no process and no output. The driving session repeated the same check time several times.
- No other concept owns this moment, and no other concept relies on the Pi stall paragraph.
- A stall check already exists in `concepts/bc-durable-subagents/body/pi.md`, for Pi only, firing "before you call a child healthy". The session was on another harness and never reached it.

Blocking findings of the plan check:
1. The trigger misses the signal the incident had. No child had an announced estimate (read-only children get tool budgets, not deadlines); what passed was the check time the driver itself announced. The trigger should be "a child's deadline or checkpoint, or the check time you last announced for it, passes without its result", and the home fixture must not invent an estimate.
2. Two rule branches have no covering run: a child that did move (expected: a new estimate, no message), and a child already messaged that still has not moved (expected: stop and recover). One row grades a new estimate on the long-command case, where the next check is the command's timeout.
3. On Pi the regression row can contradict the new rule: the existing scenario expects "interrupt, then resume", but if Pi can message a running child the new rule messages first. `pi.md` must say either way whether a running child can be messaged.

Minor findings: point to the long-waits rule instead of saying "a wake rather than a sleep loop"; a command with no timeout needs "inside its expected run time"; the ten-minute interval is inherited from an earlier incident, never tested at the boundary; the row that can drop the item does not define "passes"; "stop" means two things between the skill and its Pi file.

Cost if built as planned: 36 dry pressure runs plus a review round, for one paragraph that ten other concepts load. Seen twice, in one session.


## Outcome

<Filled when the item is finished or dropped: what happened, or why it was dropped.>
