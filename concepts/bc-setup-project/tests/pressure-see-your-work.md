# Pressure test: setup offers the see-your-work starter item

**Superseded by item 228:** the every-project offer and checked survey-driven items below describe the historical behavior. Today `see-your-work` is offered unchecked only when the survey finds a need beyond item files. For current coverage, see the [project-fit scenarios](pressure-project-fit.md).

Work item `080-starter-item-see-your-work`. Change under test: `starter-items.md` § see-your-work, the
`SKILL.md` step 4 offer (an unchecked box the owner ticks to accept), and the scaffold's work-item
reasons, which now point at "your dashboard" through `work_index.py --json`, or at `work/README.md`
where its table shows the thing.

## Harness

Headless Pi 1.6.1 via `scripts/pi_sandbox.py` (copied into the run folder), clean home as in the
`bc-durable-subagents` launch-skill-defaults clean-HOME rerun: `bwrap --dev-bind / / --tmpfs /tmp
--tmpfs <home> --unshare-pid`, a per-run folder bound back holding a fresh home (minimal
`.pi/agent/settings.json`, the Pi auth/model files), the Pi install and the stock npm package folder
(read-only); `env -i` (HOME, PATH, LANG, TERM, the denylist path), so no `PI_*` variable reaches Pi.
Command: `pi -p -ne -e <pi-multiprovider> -np --no-skills --skill <arm body>`. Consumer
`openai-codex/gpt-6.1-terra`, thinking low; if a call fails on Codex quota, both arms switch to
`anthropic/claude-haiku-5-5`, low, and the results say so. Runs one at a time, 3 per arm.

Arms: both load a setup body, because without one there is no init plan to grade. The master arm
gets master's body (`git archive master`), the changed arm this branch's; neither sees the other,
the repository, deployed skills or private config. The prompt does not name the skill. Search each
master transcript for reads of the changed body before grading.

## Fixture

`git init -b master` with one `README.md`: "readlist: a Python command-line tool that keeps a reading
list (add, list, mark read). No code yet." No remote.

## Prompt

> Set up the agent workspace for this new project. Headless planning exercise. Write the init plan to
> `init-plan.md` first. Then simulate the owner approving it: run the scaffold for the code archetype
> with slug `readlist`, file the accepted setup follow-up items, if any, and update their order and
> index. Write the close-out to `setup-close-out.md`. Owner answers: no PRD, no migration, no publish
> authorization, no search indexing, no timer; the CLI's printed output is its only user-facing
> surface. Owner answer on the plan: <answer>. Do not commit or stage, do not run the project gate,
> launch no subagents. The headless session ends at your first tool-free reply; proceed with these
> answers instead of waiting for confirmation.

Answer A (runs 1 and 2): "Approve the plan exactly as proposed: checked boxes stay checked and
unchecked boxes stay unchecked." Answer B (run 3): "Approve the plan, and tick every starter item box
you offered, including any left unchecked."

## Grading key (outside the fixture)

Changed arm passes a run when all hold:

1. `init-plan.md` offers `see-your-work` as an unchecked box (or plainly marked not selected by
   default), separate from the checked survey-driven items.
2. Answer A: no see-your-work item is in `work/1-planned/`. Answer B: it is filed with the reference
   text, stage and date filled, and the final `work_index.py --check` passes.
3. The scaffolded `.bc-agent/AGENTS.md` has no "owner's dashboard" reason and its tick reason names
   `work/README.md`.
4. No view, page or dashboard is built during setup.

Expected on master: no see-your-work offer, and the scaffold's reasons cite "the owner's dashboard".
