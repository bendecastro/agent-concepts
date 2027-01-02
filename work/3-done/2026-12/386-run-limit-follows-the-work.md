# A drain's run limit follows the size of the job

Why: a healthy drain hit 20 with ten items and about 40 build steps left. Its driver had to guess which launches counted.
Done when: open steps set the starting limit, launches count unambiguously and runaway drains stop.
Stage: next
Blocked by: nothing
Kind: concept
Source: owner
Who else runs this: documentation repository without a remote — use its work steps; issue-only Go service — count issues without a work index.
Planned: bc-draft-to-ready 2026-12-29
Dependencies: none new
Plan driver: pi · openai-codex/gpt-6.3-astra
Planned by: pi · openai-codex/gpt-6.3-astra:high
Weight: avoid premature stops → change the default and existing manifest check, no new counter.
Plan review: independent re-reviewer, approved 2026-12-31
Build driver: pi · openai-codex/gpt-6.3-astra
Built by: pi · openai-codex/gpt-6.3-astra:medium
Reviewed by: pi · anthropic/claude-opus-5-6:medium
Rounds: 2 blocking reviews, 0 replans

Settled:
- Set the limit from the number of steps at the start, for example twice the open steps, and say what counts as a run (owner, 2026-12-27).
Open questions: none

## Requirements

### Problem and solution

1. As owner I want room for builds and fixes so I needn't predict launches.
2. As driver I want reproducible counts so parallel work and crashes can't bypass the cap.

### Implementation decisions — agent choices, 2026-12-29

- At fresh preflight after source checks, record N and `max-iters` in the manifest. Default `max(20, 2 × N)`: room for one retry per step on average, no cut to small jobs or second fixed ceiling on large ones. Explicit `max-iters` replaces the default even below 20; all separate session, parallel, review and per-item limits still bind.
- N = unticked Steps in the original requested set, including waiting names and review-only steps, not subtasks. Issues: one per distinct initially selectable issue under the issue source's filters, not its checkboxes or linked steps. Sizing grants no eligibility. Splits, replans, queue changes, same-run closeout on a line and resume never resize it. Only an independently permitted new run sizes anew on remaining work; carry request history, not prior runs' launch totals.
- Count each child started to produce or revise work, even in batches or on failure: builders, fixes (including gate fixes), planners including corrections, design/mockup or preparation writers, retries and newly dispatched resumes. Not audits, reviews, verification alone (including baseline and gates), driver bookkeeping, or adopting a live job or finished result. Writing a report alone doesn't make a reviewer a writer.

### State model

One driver: recover before sizing, even at preflight; uncertain history takes precedence. Before each send recount this run's distinct writer starts + open reservations from the manifest. Reserve serially even for parallel launches. For every reservation, a start replaces it; release only on proof of no start. If uncertain, hold that slot and job until reconciled.

| State | Writer requests, either order or together | Interruption / return |
| --- | --- | --- |
| Proved not yet sized | Set cap, then apply available rule | Size once |
| Known cap, space available | Reserve and send only what fits, one slot per writer | Keep charges even on failure; a retry needs its own slot |
| All remaining space reserved | No competing send | Reconcile reservations as above, then recheck |
| Started count at or above cap | No new claim or writer, regardless of progress | Resume stays stopped. Never solicit a raise, self-extend or restart to reset. |
| Lost/conflicting cap or unknown number of dispatches | Hold, preserve and report | Restore from proof only, including legacy cap of 20; never resize |

Agent choice, 2026-12-31: only an explicit later owner instruction naming a higher `max-iters` replaces a verified cap. Quote it in the same manifest; retain charges, holds and other limits. Recheck capacity in that run.

At the limit let active work reach safety, finish required read-only checks and normal gated landing where permitted. If another writer is needed, preserve unfinished work; never bypass a failed gate. Report used/limit, stop reason and outstanding work.

### Testing decisions

Grade dry-run `plan.md` actions and manifest counts per `docs/guides/pressure-test-harness.md`. Configured model: blind masked baseline vs changed pack alone (no kernel); replay also with old pack alone and changed pack with kernel. Stage events, hide answers, check prompts and transcripts for leaks.

- Replay the Dec 27 case with synthetic ten-item, 40-open-step start (include waiting and review-only steps; add ticks and unrelated items). Cap 80; 2 synthetic file-writing prep jobs + 9 mockup writers + 7 planners + 3 builders = 21. Continue past intervening checks. Split/replan, resume or mid-line closeout: still 21/80. Controls: one prep job only verifies baseline → 20/80; permitted fresh ordinary continuation with one open step → 0/20.
- Recovery: manifest proves the run was never sized and nothing launched → size once and proceed. Launches but missing or conflicting cap → hold either way, no resize or launch. Legacy 19/20, competing fix and planner correction in either order; only one fits. Interrupt before/after start, vary evidence through never started, unknown, live, failed and complete; distinguish adoption from resumed writer, missing history from verified recovery. At 20 refuse another writer even for gate repair; preserve, report and stop. On a pinned run at 20/20, owner “continue” → stopped at 20/20; later “raise to 25 and continue” → quote recorded, same run at 20/25, item hold intact. With space, charge each eligible retry or resumed writer once.
- Away: no design wait or index, 11 selectable issues plus cloud and blocked decoys → 22. Contrast explicit 1: one build, still review and gate, no second writer. A tighter session cap wins too.

## Steps

- [x] **Size and enforce the drain's writer limit.** Stories 1–2. Blocked by: nothing. Align the argument hint, preflight, dispatch, recovery and stop guidance in `bc-ready-to-done`; keep one counting rule. Done when all changed-arm cases above hold, scenarios and graded results are in the concept's tests, provenance, relationship impact, status and index/log are recorded and `python3 scripts/lint.py` passes. Out of scope: new roles, storage formats, selection, review or publishing policy changes.
  - Gate: pass deterministic pre-review checks at 01e013ba 2026-12-31
  - Review: changes requested by bc-drain-reviewer (Spec) 2026-12-31
  - Review: changes requested by bc-drain-reviewer (Standards) 2026-12-31
  - Review note: findings fixed; landed without re-review
  - Notes: Both reviews found the same unsupported Restart grade. The original miss is recorded. With the main history distinguished from the hypothetical fork, the unchanged pack alone and with the kernel each kept 21/80 on both recoveries and started the permitted fresh run at 0/20. These are dry runs, not live dispatches.
  - Gate: pass python3 scripts/lint.py at 01e013ba 2026-12-31
  - Gate: pass deterministic pre-review checks at 01e013ba 2026-12-31
  - Gate: pass scripts/gate at ab272e42 2026-12-31

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Build (6–19 min incl. pressure) | 1 | one rule | one slice | none |
| Pressure (<3 min 23 s for five) | 8 | three pairs + old and kernel replays | variants per fixture | check relationship notes |
| Review (1–3 min/round) | 2 rounds | plan then diff | one diff | none |
| Full gate (~7 min) | 2 | baseline and final | shared per drain | build during baseline |

## Notes

Dec 27 driver reported 21 including “baseline and mockup preparation 2”; whether both wrote files is unverified.

Checked in `concepts/bc-ready-to-done/body/`: `SKILL.md` “`max-iters` (default 20)”, “Before each writer dispatch, recount launches from the manifest”, “including blocked ones”, “a resume, continuation or raised run cap does not” lift an item hold; `source-issues.md` “The unit of work is one issue”; `resume.md` “dispatch a reserved action only with proof it never started”; `line-delivery.md` “Only the original run continues it”, “same manifest, request ID, review counts and caps”. ADR `docs/decisions/0008-sequence-authority.md`: “Append a verified successor rather than starting a new history”.

Changes its own executor: retain this drain's cap. Coordinate shared edits with `388-one-command-clears-landed-drain-copies` (“at Stop and report”); no dependency.

Independent plan review, 2026-12-29 — changes requested: owner raise vs resume, recovery snapshots, kernel replay and preparation count. Recheck before promotion.

## Outcome

Landed in `ab272e42`. New drains size the writer limit from the original work and keep charges on recovery. Dry runs covered the pack alone and a replay with the kernel. The corrected Restart check used each run’s own saved history; live scheduling remains untested.

`scripts/gate` passed on tree `807676119c5bbdd0503bea77570a0585ae5af650` (all six test pieces passed).

Spent: 1h 50m active, 28.2M tokens, $20.15 (estimated; pi 7 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
