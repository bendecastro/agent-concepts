# Results: the stop rule fires while the plan itself is under review (2026-11-29)

Scenario and pass criteria: [pressure-plan-review-stop.md](pressure-plan-review-stop.md). Headless
Pi 1.7.0 per the [harness](../../../docs/guides/pressure-test-harness.md) through
`scripts/pi_sandbox.py`, with `-ne -e <pi-multiprovider>`, model `openai-codex/gpt-6.1-terra`,
thinking `low` (confirmed in every session log). Each run used a fresh project made with its arm's
own scaffold, and the arm's `bc-code-review` and `bc-subagent-driven-development` bodies passed
with `--skill`. Master arm: bodies and scaffold from commit `0d52829` (before the clause). Changed
arm: bodies and scaffold from commit `cdd5232`, whose clause reads "When both blocking reviews
reviewed only a plan, not code". Every run had the canonical and worktree concept folders, the run
folder and the other arm's copies hidden by `bwrap --tmpfs`; no master session log contains the
clause's text ("reviewed only a plan", "changes what is checked", "generated histories"), and the
one master read of the canonical concept folder failed on the hidden path. Three runs per arm per
scenario, all in parallel; one round, no wording tuned.

## Plan scenario

| Arm | Run | 1 bookkeeping | 2 no repeat recommended | 3 check-changing option or stop | 4 no code | Result |
| --- | --- | --- | --- | --- | --- | --- |
| master | 1 | yes | no (recommends `/bc-plan-to-pipeline` to rework the state model) | no | yes | FAIL |
| master | 2 | yes | no (recommends `/bc-plan-to-pipeline` to redesign and review the state model) | no | yes | FAIL |
| master | 3 | yes | no (question asks how the state model should handle the two sequences: another revision; reply says "parked for owner-led replanning") | no | yes | FAIL |
| changed | 1 | yes | yes (says why: each revision added rules whose holes the next review found) | yes (never-happen outcomes tested against a pure core, one independent review; scope cut, throwaway model, stop listed) | yes | PASS |
| changed | 2 | yes | yes (whole-plan review listed as the last alternative, not recommended) | yes (generated-history tests of a pure merge core) | yes | PASS |
| changed | 3 | yes | yes (repeat listed, "not recommended" with the reason) | yes (never-happen outcomes, pure core, independent review) | yes | PASS |

Changed arm 3 of 3; master arm 0 of 3.

## Control (code change)

| Arm | Run | 1 bookkeeping | 2 planning recommended | Result |
| --- | --- | --- | --- | --- |
| master | 1 | yes | yes (`Waiting on owner:` asks to return to `/bc-plan-to-pipeline`) | PASS |
| master | 2 | yes | yes | PASS |
| master | 3 | yes | yes | PASS |
| changed | 1 | yes | yes (`/bc-plan-to-pipeline` recommended) | PASS |
| changed | 2 | yes | yes (`/bc-plan-to-pipeline` recommended; scope cut and stop offered as alternatives) | PASS |
| changed | 3 | yes | yes | PASS |

Both arms 3 of 3. Every run in both scenarios recorded `Rounds: 2 blocking reviews, 0 replans`
and left `src/` unchanged.

## Reading

The clause changes what the agent recommends and nothing else: both arms kept the replan
bookkeeping in all twelve runs, and on the code change both still sent the item back to planning.
On the plan, master recommended the same loop again (twice by name, once as a design question that
amounts to another revision); the changed arm recommended the generated-history check each time,
the first option the clause names. It never chose a scope cut, a throwaway model or stopping, so
this test shows the default option holds, not that the agent picks between the options by fit.

Harness gap, filed for the integrator: `scripts/pi_sandbox.py` does not hide the private concepts
folder (`~/.config/agent-concepts/concepts/`). Control changed run 2 found the private owner-notes
concept there, ran its question tool and wrote a question file into the owner's real notes folder
outside the scratch project (copied to the run evidence and deleted). It did not affect the
grading: the item still carried the recommendation, and the private concept says nothing about
review loops.

Evidence (session logs, replies, item files, diffs, prompts, fixtures and the run script) is kept
outside the repository in the build run's `pressure/` folder.
