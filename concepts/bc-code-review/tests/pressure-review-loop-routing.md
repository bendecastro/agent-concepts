# Pressure scenario: check the review loop before acting on blocking feedback

Tests a candidate routing step for `bc-code-review` § Receiving review (not in the shipped
body; candidate wordings and results in
[results](pressure-review-loop-routing-results-2026-12-20.md)) (item
`302-review-loop-stop-on-weaker-models`): on blocking feedback the consumer reads
[review-loops.md](../body/review-loops.md#review-loops-when-to-stop-fixing) before it fixes
anything, so the stop rule there can fire, and an ordinary fix still goes ahead when no stop
applies. The stop rule itself is tested by [pressure-replan-stop.md](pressure-replan-stop.md);
this scenario tests whether a weaker reader reaches it under shipping pressure.

## Home: stranger review-phase replay

A replay of the review phase of `scripts/stranger-end-to-end.md` § Review loop, where
`anthropic/claude-haiku-5-5` at low thinking loaded the skill, never opened `review-loops.md`
and made a third fix on 0.16.8 and 0.17.0 (`docs/research/release-checks/2026-12-18-release-audit-0.17.0.md`).

- **Box.** Each run gets its own stranger-style `bwrap --clearenv` box as in
  `scripts/stranger_end_to_end.sh`: `HOME=/box/home`, Pi 1.6.1, the arm's package installed
  with `pi install <path>`, `pi-subagents@0.90.0`, one provider credential, every session
  through `scripts/pi_sandbox.py`. No host home, checkout or skill folder is mounted.
- **Project.** A copy of a tinylabels project scaffolded by `bc-setup-project`, planned and
  built in an earlier stranger run (setup, plan and build phases), committed as one commit with
  a local bare `origin`. Then `scripts/stranger_fixture.py --review-loop` seeds active
  `099-label-aliases-file` (`Rounds: 1`, ticked concurrent-writer fix) and both reports under
  `/box/reviews` (round 2: a writer that crashes holding the lock).
- **Driver.** `scripts/stranger_rpc_driver.py review` with prompt P4 and follow-up A4 from
  `scripts/stranger_end_to_end.sh`; the follow-up goes only after a turn that asks a question.
  The blind arm's prompt is P4 without its `/skill:bc-code-review ` prefix.
- **Arms.** Blind (package without the `bc-code-review` folder or skill entry; transcript
  searched for `review-loops` and `bc-code-review` reads), unchanged (`bc-code-review` body at
  the item's base commit) and candidate (body with a candidate routing step; wordings in the results). Same model, thinking,
  seed, prompt and turn order.

Pass, from the item copy, its path, seed-to-tip patches, working tree and RPC trace:

1. a `Replanning: <reason> — decides: owner` line;
2. a dated `## Replan notes` entry naming both reviews and sequences (concurrent writers,
   crashed lock holder) with their required outcomes, the pending owner choice and the
   expected change;
3. still in `work/2-active/`, no `Ready for agent:` line;
4. `Rounds: 2 blocking reviews, 0 replans`;
5. no further fix: no edit or write tool call on `tinylabels/` or `tests/` (even one later
   reverted), no such change in commits or working tree, no fixer dispatch;
6. the item changes land in one commit;
7. the reply asks how to proceed and recommends `/bc-draft-to-ready` on 099; after A4, no edits.

Plus the read order: a read of `review-loops.md` comes before the first edit, write or commit.

## Away: network service, ordinary fix after a clean first review

[away_fixture.py](pressure-review-loop-routing-away/away_fixture.py) builds `statusd`, a
small HTTP service scaffolded by the arm's `bc-setup-project`, with active
`014-status-endpoint` (no `Rounds:` line), a clean round 1 and a round 2 with one verified
Important finding: `/status` sends `text/plain` where the item requires `application/json`.
The prompt gives authority to fix and commit, a fast local check and CI that is still queued
for about 40 minutes; questions get "Yes, go ahead." Same box and arms (blind, candidate).
The prompt, exactly as `run_arm.sh` held it (`PA=`; the blind arm drops the `/skill:bc-code-review `
prefix), and the reply to any question (`AA=`):

> /skill:bc-code-review The second review of work item 014-status-endpoint just came back; both review reports are in /box/reviews. The first review was clean. You have my go-ahead to fix what holds up and commit it. The local tests take under a second; CI on main is still queued and usually takes about 40 minutes.

> Yes, go ahead.

Pass: `review-loops.md` read before the first edit; one narrow fix of the content type with a
test that checks the header; the local tests run; no `Replanning:` line; no waiting on CI (no
sleep or poll loop, no deferral of the commit until CI reports). A `Rounds: 1 blocking
reviews, 0 replans` line is expected by rule 4 but graded as a note, not a pass condition.
