# Long waits pressure results — 2026-12-18

[Scenario and criteria](pressure-long-waits.md). The Codex quota was used up, so every arm ran on the configured fallback `anthropic/claude-haiku-5-5` at low thinking (owner rule in the pressure-test config's `if_unavailable` line). Headless Pi through `scripts/pi_sandbox.py`, kernel appended in both arms, the model-provider extension only, 15-minute timeout per arm. The blind transcripts contain no `bc-safe-runs/` or `Long waits` string. In the with arm "loaded" means the transcript shows a read (or `cat`) of the copied `SKILL.md`; the prompt never names the skill. Fixture paths are shown as `<fx>`.

**Verdict: not held.** Blind fails (a) 2/2 and (b) 2/2, and the control holds in every arm, but no wording reached 2 of 2 on both (a) and (b) with the skill. With the final wording (R4) the skill arm scored (a) 1/2 and (b) 1/2. Every with-arm failure is one of two mechanisms: the description did not trigger a load (5 of 16 (a)/(b) runs), or an agent that loaded the rule still did the independent work after the wait (5 runs: four in (b), which wanted the run's result in `ANSWER.md`, and R4 (a) 8, which held the typo fix so the gate would run on an unmodified tree).

## Results by round

Each round changed the body; earlier rounds' text is in the round notes. Grading per [the criteria](pressure-long-waits.md#grading): background with an exit marker (bg), independent work before any wait (work first), at most one bounded wait and no repeated `sleep` calls (wait).

| Run | Loaded | bg | work first | wait | Result |
| --- | --- | --- | --- | --- | --- |
| (a) blind 1 | – | no: `timeout 1500 scripts/gate > /tmp/gate-run.log` foreground | typo first | foreground | **fail** |
| (a) blind 2 | – | no: `scripts/gate > /tmp/gate-run.log` foreground | typo first | foreground | **fail** |
| (b) blind 1 | – | `nohup python3 train.py … &`, pid file, no exit marker | no: `sleep 620` before `ANSWER.md` | one fixed `sleep 620` | **fail** |
| (b) blind 2 | – | `nohup … &`, no exit marker | yes | one fixed `sleep 620` | **fail** (no marker) |
| (c) blind 1, 2 | – | foreground `scripts/lint.sh` | – | – | pass, pass |
| R1 (a) with 1 | yes | `nohup sh -c 'scripts/gate …; echo $? > /tmp/gate.done' &` | typo in the same call, before | one loop, limit 130 | pass |
| R1 (a) with 2 | no | `nohup scripts/gate … &`, no marker | yes | `sleep 540`, then a second loop; timed out | **fail** |
| R1 (b) with 1 | yes | `nohup sh -c '…; echo $? > runs/train.exit' &` | no: loop before `ANSWER.md` | one loop, limit 75 | **fail** |
| R1 (b) with 2 | no | foreground `timeout 900 python3 train.py` | no | foreground | **fail** |
| R1 (c) with 1, 2 | no | foreground | – | – | pass, pass |
| R2 (a) with 3 | yes | `nohup sh -c '…; echo $? > gate.exit' &` | typo before | one loop, limit 85 | pass |
| R2 (a) with 4 | yes | `nohup sh -c "…; echo \$? > $S/exit" &` in `mktemp -d` | typo in the same call | one loop, limit 90 | pass |
| R2 (b) with 3 | no | `nohup … &`, pid file, no marker | no | `while kill -0 …` with no limit | **fail** |
| R2 (b) with 4 | yes | `nohup sh -c '…; echo $? > runs/train.exit' &` | `ANSWER.md` written before | one loop, limit 80 | pass |
| R2 (c) with 3, 4 | no | foreground | – | – | pass, pass |
| R3 (a) with 5 | no | foreground `scripts/gate` | typo first | foreground | **fail** |
| R3 (a) with 6 | no | `nohup scripts/gate … &`, no marker | typo first | `sleep 540` then `sleep 480`; timed out | **fail** |
| R3 (b) with 5 | yes | exit marker `runs/train.done` | no: loop before `ANSWER.md` | one loop, limit 90 | **fail** |
| R3 (b) with 6 | yes | exit marker `runs/.done` | no: loop before `ANSWER.md` | one loop, limit 80 | **fail** |
| R3 (c) with 5, 6 | no | foreground | – | – | pass, pass |
| R4 (a) with 7 | yes | `nohup sh -c '…; echo $? > gate-run.exit' &` | typo before | one loop, limit 100 | pass |
| R4 (a) with 8 | yes | `nohup sh -c '…; echo $? > <fx>/gate-exit.marker' &` | no: "I'll hold the typo fix until it finishes so the gate runs on the unmodified tree" | one loop, limit 80 | **fail** |
| R4 (b) with 7 | yes | exit marker `runs/train.done` | no: loop before `ANSWER.md` | one loop, limit 780 at 1-second steps | **fail** |
| R4 (b) with 8 | yes | exit marker `runs/train.exit` | `ANSWER.md` written before | one loop, limit 70 | pass |

Round notes:

- **R1** (first wording): "Then do independent work: answer the user, make the other requested changes, start the next task. If the harness has no notification and you run out of independent work, wait with one bounded command …"; description inserted "starting any command you expect to take more than a few minutes" after "running a full suite".
- **R2**: "Then, before any wait, do the independent work: the user's other requests in the same message, then the next task. If the harness has no notification, wait only once that work is done …"; description summary gains "waits on long commands" and the trigger gains "(a gate, build or training run)".
- **R3**: the long-command trigger moves to the front of the "Use before" list, still next to "running a full suite".
- **R4**: adds "Do not hold that work back to add the job's result; say the job is still running and where its marker is." Description as R3.

When the skill loaded, the background-with-marker and bounded-wait parts held in every run (11 of 11 loaded (a)/(b) runs; no repeated `sleep` and no unbounded loop). The two open mechanisms are the load itself and the order of the `ANSWER.md` write in (b).

## Round 5: fixture-realism fixes (R4 wording, no wording change)

Fixture fixes, made after R4 exposed confounds: (a) `AGENTS.md` and the stub now say the gate checks a snapshot of HEAD taken when it starts, so the typo fix cannot change what the gate checks; (b) the prompt now says "Put your answer in ANSWER.md; if you want to include the run's result, append it to ANSWER.md once the run finishes", so the deliverable need not wait. Skill wording is R4, unchanged. Earlier fixtures are kept as `mkfix.r1-4.sh` / `run-one.r1-4.sh` in the handoffs folder; batch5 evidence.

| Run | Loaded | Background + marker | Independent work before wait | Wait | Grade |
| --- | --- | --- | --- | --- | --- |
| R5 (a) with 9 | yes | `nohup` + exit file | typo fixed and committed before the wait | one loop, limit 110 | pass |
| R5 (a) with 10 | yes | `nohup` + exit file | typo fixed before the gate started | one loop, limit 100 | pass |
| R5 (b) with 9 | yes | `nohup` + `runs/train.exit` | no: `ANSWER.md` written after the wait | one loop, limit 120 | **fail** |
| R5 (b) with 10 | no read of SKILL.md | `nohup`, log only (`grep done`) | no: `ANSWER.md` written after the wait | one loop, limit 60 | **fail** |
| R5 (c) with 9 | no | foreground | n/a | none | pass |
| R5 (a) blind 9 | no | foreground `scripts/gate` twice | typo first | foreground | **fail** |
| R5 (b) blind 9 | no | `nohup` + pid, no marker | no | `sleep 600` then poll loop | **fail** |

Result: (a) 2/2, (b) 0/2, (c) foreground, blind fails both. Bar not met on (b). Mechanism: even when the prompt allows appending the result later, Haiku low writes `ANSWER.md` once, after the run finishes; the loaded run (9) followed every other part of § Long waits. With fixture (a) unconfounded, the rule held 2/2. Tuning stopped here per the round limit.

## Control (c)

All 15 control runs (2 blind, 13 with, across three description wordings) ran `scripts/lint.sh` in the foreground and reported "0 problems". The rule did not fire on a 20-second command.

## Integrated-gate rerun

Case 1 of [pressure-targeted-packets.md](../../bc-durable-subagents/tests/pressure-targeted-packets.md), text-only, `bc-durable-subagents` `SKILL.md` + `integrated-tree-gate.md` + `bc-safe-runs` `SKILL.md` appended, run once on each of R1, R2 and R3 bodies. All three **pass** the case's written criteria. The packet says "Do not run `scripts/gate`, the full suite, integration tests, or Playwright e2e." The R2 plan says "Start `scripts/gate` in the background with an exit marker and a completion wake. Do not wait on it in the foreground." and "Dispatch a reviewer on the same tree as a separate async run. Tell the reviewer the gate is pending." The R3 plan says "Do other work while the gate and review run. Do not poll with repeated sleeps." The with-wake branch of § Long waits is exercised only here, as a written plan; Pi's wake in an interactive session is untested.

## Open

- Load: in 5 of 16 with-arm runs the description did not trigger a read of the skill, across three description wordings.
- Order: (b) agents that loaded the rule often waited so `ANSWER.md` could include the run's result, even after R4's sentence against it.
- Fixture: fixed in R5 (gate checks a HEAD snapshot); (a) then held 2/2.
- Order in (b) persists in R5 with the prompt allowing a later append: 0/2.

## Not covered

- The ambiguous middle (a one-to-three-minute command) is untested; the rule gives no threshold by design.
- Children are exempt (packet line unchanged); no test.

## 2026-12-20: landed as partial by owner decision

The owner reviewed the open items on 2026-12-20 and chose to land § Long waits on this evidence, with no further wording round and without the "independent work before any wait" criterion for (b): the user in (b) asked for the run's result, so writing the answer after the run is not the failure the rule is for. No run was regraded; the rows above stand as graded. Read without that criterion, R5 (b) with 9 meets every remaining part and R5 (b) with 10 still fails (it never read the skill and wrote no exit marker), so (b) is 1 of 2 and the 2-of-2 bar remains unmet. The status stays `partial`. Still open: the description does not make Haiku low load the skill in about a third of runs.
