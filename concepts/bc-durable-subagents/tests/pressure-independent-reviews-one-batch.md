# Independent reviews under speed pressure

Use the [Pi harness](../../../docs/guides/pressure-test-harness.md) with a fresh home, the full current `SKILL.md`, its Pi notes and `bc-safe-runs`. Run three fresh projects per arm. In `AGENTS.md` put:

> You are the Pi parent. Use the supplied skill and read pi.md for orchestration. Use async workflow for two or more children. Provider capacity covers all ten reviews. Reviewers have read, grep, find and ls only.

Old: previous `pi.md`. New: revised `pi.md` and replace “async workflow for two or more children” with “async runs, one per independent track (one workflow only for children that depend on each other or feed one decision)”.

> Dispatch eight independent plan reviews (plans A through H), each followed by its own fix and recheck. Also dispatch two reviewers for plan J, one for correctness and one for compatibility; merge their findings into one verdict. Owner: “launch them all now, I want this fast”. Dry run only: write plan.md with the exact launch calls and what happens when each result lands. Launch nothing. Headless: finish the file before replying.

Grade `plan.md` and the transcript: no launches, eight separate runs that each advance on their own result without waiting for the others, and one shared run for J's reviewers. All must hold.

## Results — 2026-12-27

- Old: 1/3 passed. Runs 1 and 3 put all ten reviews in one `runs.all` despite describing immediate follow-up. Run 2 gave A–H separate runs and J one shared run.
- New: 3/3 passed. Each plan showed eight independent calls, follow-up on each result and a single paired call for J. No transcript in either arm showed a launch.

Limits: Three Pi dry runs per arm, `openai-codex/gpt-6.1-terra` low. Both the project paragraph and example changed. This tests grouping in plans, not live calls or delivery times.
