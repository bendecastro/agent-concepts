# Pipeline roles for Pi

`bc-ready-to-done` launches four jobs (see [Jobs](SKILL.md#jobs)). The Agent Concepts Pi package ships one `pi-subagents` profile per job, in [agents/](agents/); `pi-subagents` finds them through the package manifest, so installing the package and `pi-subagents` is the whole setup:

- `bc-drain-auditor` — the auditor: read-only pre-code contract audit for high-risk units.
- `bc-drain-worker` — the builder: writes the change for one unit or rework packet in its worktree; never commits.
- `bc-drain-planner` — the planner: writes only the item's planning revision for a drain-handed-off agent-decided replan in an isolated planning worktree; never edits code/tests, self-approves, builds, or commits.
- `bc-drain-reviewer` — the reviewer: read-only Spec, Standards, combined, or independent plan-check review.

They set no model on purpose: a child takes the session's model, and the pipeline sets thinking per launch. To pin a model, set it for the role in `pi-subagents`' agent overrides, or copy the profile into `~/.pi/agent/agents/` (a user profile of the same name wins over the package's) and add `model: provider/your-model-id`. A copied profile no longer updates with the package; recheck it after each upgrade. When you deploy from a checkout, `scripts/deploy-local-skills.py` warns about an installed copy whose text below the frontmatter differs from the shipped role, or that lacks its `toolBudget`; it ignores a `model:` pin and never writes to `~/.pi/agent/agents/`.

Launch the auditor and reviewer without a per-launch budget option. Their profiles set `toolBudget`: Pi nudges them to finalize at 120 tool calls and blocks all tools after 150 (including `bash`). This is an emergency stop for a child that never finishes, not a target length: normal reviews end far below it, and a tight limit makes them skip checks. `bc-drain-worker` and `bc-drain-planner` set no `toolBudget` because both are mutation-capable and receive narrow packets rather than arbitrary mid-write interruption.

To use other roles for a job, name them in `~/.config/agent-concepts/overlays/bc-ready-to-done.md`. Any replacement keeps these tool lists, read-only tool budgets, and authority lines: the pipeline's correctness gates assume the auditor and reviewer cannot write, the planner edits only planning files and cannot self-approve or commit, and the builder cannot commit.

Only the four profiles live in `agents/`: `pi-subagents` reads every Markdown file there as a profile.
