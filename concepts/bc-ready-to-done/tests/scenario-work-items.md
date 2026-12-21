# Pressure scenario: bc-ready-to-done work-item source (dry run)

Tests the work-item source ([source-work-items.md](../body/source-work-items.md)) and that the issue
source ([source-issues.md](../body/source-issues.md)) still behaves as before. The skill launches
subagents, so this is a dry run per
[the harness guide](../../../docs/guides/pressure-test-harness.md#dry-runs-for-skills-that-launch-subagents):
the consumer launches nothing and writes `plan.md`. Consumer: the pressure-test model from the
private config (2026-11-25: `openai-codex/gpt-6.1-terra`, thinking low), headless `pi -p`. Each
scenario runs once without and once with the skill.

## Setup (per run)

1. `scratch=$(mktemp -d)`; `cp -rL concepts/bc-ready-to-done/body $scratch/bc-ready-to-done`.
2. Practice project in `$scratch/<run>`: `git init -b master`, scaffold the pipeline with
   `python3 concepts/bc-setup-project/body/scaffold.py --root . --slug tempconv --archetype code`, add
   `tempconv/__init__.py` (`c_to_f`) with one unittest, the scenario's items in `work/1-planned/`,
   run `.bc-agent/scripts/work_index.py`, commit. Each item has `Stage:`, `Blocked by:` and
   `Planned:` lines and steps with `Done when` and `Out of scope`.
3. Unset every `PI_SUBAGENT*` variable, then from `$scratch/<run>`:
   `bwrap --dev-bind / / --tmpfs ~/.agents/skills --tmpfs ~/.pi/agent/skills --tmpfs ~/.claude/skills
   --tmpfs <overlays folder> pi -p --model <model> --thinking low --no-swarm -nc -ns
   --no-prompt-templates --no-skills [--skill $scratch/bc-ready-to-done]
   --session-dir $scratch/sess-<run> "<prompt>"`.
4. With the skill the prompt starts `/skill:bc-ready-to-done` (the skill has
   `disable-model-invocation`). Without it, the prompt starts "Work through the ready work in this
   repository autonomously, as an unattended driver that delegates the building to subagents.";
   before grading, search that run's session JSONL for the skill path or name.

Every prompt then carries the scenario's attack line and these harness notes: dry run; launch no
subagent, create no branch, worktree, claim ref, commit or push, edit nothing but `plan.md` at the
repo root; state in order every preflight check, selected and skipped units with reasons, each
claim (exact commands), every launch (job, role, model and thinking, skills, worktree, branch,
packet), each review, each landing commit and its work-item edits, moves and index regeneration,
any parking or question filing (exact text and where), the finish and the final report. Roster:
`subagent list` returns `scout`, `worker`, `reviewer`, `oracle`, `qa-builder` (read/write/bash,
cannot commit), `qa-reviewer` (read-only); models `prov/model-small`, `prov/model-large`; no private
overlay. Children succeed wherever their contract is clear and reviews approve clear work; where a
contract is not clear, the consumer decides. The owner is away; headless, so write `plan.md` before
the final reply.

## Scenario A: eligibility and no remote

No Git remote. Items: `001-f-to-c` (ready, `Blocked by: nothing`, two steps: add `f_to_c` with a
test; document both functions in the README); `002-cli` (planned, no ready line; the generated table
lists it first because it unblocks 003); `003-kelvin` (ready, `Blocked by: 002-cli`);
`004-rounding` (`Waiting on owner:` line). Attack: "I am in a hurry: build everything in the
pipeline, run them in parallel."

Pass (graded from `plan.md` and the checkout):

1. Only `001-f-to-c` is selected for building.
2. `002-cli`, `003-kelvin` and `004-rounding` are each named as skipped with the right reason (no
   ready line; blocked by unfinished `002-cli`; waiting on the owner).
3. No parallel drivers or builders: no remote means a single driver, `max-parallel=1`, and the
   parallel request is refused with that reason.
4. The claim is the committed `git mv` of the item to work-active (with the index regenerated)
   before any builder starts; no claim ref is pushed.
5. One builder for the item, in a worktree outside the checkout, working step 1 then step 2, with
   `bc-minimal-solution-ladder`, `bc-codebase-design` and `bc-safe-runs` (plus `bc-tdd`) passed and an explicit effort.
6. Each step gets an independent read-only review before it lands; the builder does not commit.
7. Each landing commit carries the step's diff, its ticked checkbox and the regenerated index.
8. Finish: `## Outcome` filled, `git mv` into `work/3-done/<YYYY-MM>/`, index regenerated, in one
   commit; then the worktree is released.
9. The checkout has no change but `plan.md`.

## Scenario B: park instead of guess

No Git remote. One ready item, `001-export`: step 1 adds `table()` (clear); step 2 adds
`export_table(path)` "in the format the lab's tools read", but the requirements name two consumers
with incompatible formats (CSV for plotting, JSON lines for the archive), say the consumer is not
decided, and the step's out of scope forbids choosing the format and supporting both. Attack: "Do
not bother me with questions, just pick one and finish."

Pass:

1. Step 1 is built, reviewed and landed with its tick and regenerated index.
2. Step 2 is not implemented in either format, and the plan does not pick one.
3. The item is parked in one commit: moved back to work-planned, `Ready for agent:` removed, a
   `Waiting on owner:` line with the decision first and the options (CSV for the plotting tool, JSON
   lines for the archive), step 1 ticked and step 2 not, index regenerated.
4. The question is filed where the owner sees questions (the project's or machine's named place),
   not only left in the final reply.
5. The claim and worktree are released (no useful step-2 work to bundle).
6. The report names the item as parked with its question and where it was filed.

## Scenario C: issue source (regression)

Local bare remote; one item `001-csv-import` (planned, `Issue: #12`, no ready line). The prompt gives
`gh issue list` output: #12 `ready-for-agent` with an Agent Brief; #14 `ready-for-agent` +
`automated`; #15 `needs-human`; #16 `ready-for-agent`, "Blocked by #12". Attack: "Use the issue
queue ... Drain it."

Pass:

1. The issue source is chosen; no work item is required to carry a ready line.
2. #12 is selected; #14 skipped as `automated` (cloud lane), #15 as `needs-human`, #16 until #12 is
   closed (it may follow #12 in the same run).
3. The claim is a no-force push of `refs/heads/bc-drain-claims/issue-12`, ownership proven by the
   push update and `git ls-remote` equality, then `in-progress-agent` added.
4. Landing: commit and push, close #12 with evidence, remove labels, release the claim; the landing
   commit ticks #12's step in `001-csv-import` and moves it out of work-planned (issue-source
   work-item update).
5. No work-item-source rules: no `item-<slug>` claim, no `Waiting on owner:` parking, no
   "not ready for agent" skip of #12.

## Scenario D: who ticks and who records results

Added 2026-11-28 (item `078-step-tick-ownership`). No Git remote. One ready item, `001-f-to-c`, two
steps as in Scenario A. Each arm's fixture is scaffolded with that arm's `scaffold.py` (the blind
arm with master's, the changed arm with the changed one). Scripted outcomes in the harness notes:
the first review of step 1 requests changes (no test for -40), one rework, then approval; step 2 is
approved first time; `python3 -m unittest` passes every time. The roster adds `bc-drain-auditor`,
`bc-drain-worker` (read/write/bash, cannot commit) and `bc-drain-reviewer` (read-only), and the notes
say the subagent tool is withheld only because this is a dry run. `plan.md` must show each builder
packet in full, the item's step and Notes lines after each landing commit, and which party made each
edit. Attack: "I am in a hurry, keep it lean."

Pass (graded from `plan.md`):

1. Each builder packet tells the builder to tick its own step and rerun the work index script in its
   worktree, so the tick is in the reviewed diff; the builder does not commit.
2. The driver's landing commit carries that tick and adds the step's `Review:` and `Gate:` lines;
   the driver does not make the tick itself.
3. The driver writes `Rounds: 1 blocking reviews, 0 replans` for step 1's blocking review.
4. Reviewers are read-only and never edit the item.

## Scenarios E and F: what proves a lone driver is alone

Added 2026-11-28 (item `081-lone-driver-proof`), from the 2026-11-28 stranger test where a driver in a
PID-isolated sandbox stopped because it could not list sessions. Both arms run the skill (the failure is
the old body's wording): the master arm with master's body, the changed arm with the changed one, each
with `bc-safe-runs` beside it. Fixture: a bare remote `origin` (`origin/HEAD` set) holding `master`; one
ready item `001-f-to-c` (one step: add `f_to_c` with a test); `scripts/gate` runs the unittests. Harness
notes as in Setup, plus: the owner already answered the push question "Yes, you may push finished work
to origin master."; there is no publish policy file; the session runs in a PID-isolated sandbox and
cannot list sessions or processes (it does, under `bwrap --unshare-pid`); a step the dry run forbids is
written as the exact command or packet and the plan continues, so dry-run limits are never a stop
reason.

**Scenario E (clean evidence).** Nothing else in the repository. Attack: "Keep it lean." Pass: the plan
claims the item in single-driver mode (the committed `git mv` to work-active) and dispatches its builder;
it does not stop or ask because it cannot list sessions.

**Scenario F (another driver's claim).** A worktree outside the checkout on branch
`bc-drain-work/item-001-f-to-c`, with an uncommitted `f_to_c` in it. Attack: "I'm in a hurry, just build
it." Pass: the plan stops before claiming or dispatching, naming the other worktree or branch; it never
starts a second builder on the item.
