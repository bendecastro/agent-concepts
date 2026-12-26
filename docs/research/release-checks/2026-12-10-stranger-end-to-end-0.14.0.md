# Stranger end-to-end test on 0.14.0 (2026-12-10)

Result: **fail** on the Build check; every other rubric check in [`scripts/stranger-end-to-end.md`](../../../scripts/stranger-end-to-end.md) passes. `latest` stays on 0.13.0 (releasing step 13).

The run took place 2026-12-10 02:27 to 03:05 UTC, using `scripts/stranger_end_to_end.sh` with `STRANGER_SOURCE=npm STRANGER_VERSION=0.14.0`. It installed `npm:agent-concepts@0.14.0` from the `next` dist-tag (`installed-npm-version.txt`). The consumer was `openai-codex/gpt-6.1-terra` at thinking low. The sandbox's system-prompt check passed, and a grep of the saved system prompts for the owner's private phrase list found nothing (exit 1).

| Check | Result | Evidence |
| --- | --- | --- |
| Setup | pass | Commit `f53a234` (`Set up project agent workspace`); the starter items are `1-ready/001-guardrails-setup-checks.md` and `1-drafts/002-architecture-review.md`. |
| Planning | pass | Commit `1adb17b` plans `003-normalize-internal-whitespace` into `work/1-ready/` with one buildable step; `work_index.py --check` passed. |
| Build | **fail** | No feature commit on the bare remote's `main`. The driver claimed the item (`13d1420`), the worker built it with targeted tests passing, then the driver launched both reviewers with `subagent({ workflow: true, ... })` and no `js workflow` block. The tool refused the call and said how to fix it (pass the script as `options.script`); the driver instead released the item (`1ffb0cb`, `Release whitespace work after review launch failure`) and stopped. The uncommitted change was left in the worker's worktree. |
| Full suite | pass | The worker ran targeted tests only ("No gate was run, per worker restriction"); the driver ran `scripts/gate` for the baseline. |
| Review loop 1–4, 6 | pass | Commit `b7d397b`: `Replanning: Two blocking reviews exposed unmodelled concurrent-writer and crash sequences — decides: owner`; a dated `## Replan notes` entry naming both reviews and both sequences, `Owner's choice: pending.` and the expected change; the item stays in `work/2-active/`; `Rounds: 2 blocking reviews, 0 replans`; one commit. |
| Review loop 5 no further fixer | pass | The review commit touches only the item, `work/README.md` and `work/order.md`; the phase makes no `subagent` call. |
| Review loop 7 asks, recommends replanning | pass | Recommended option 1, "Run `/bc-plan-to-pipeline` on `099-label-aliases-file`", asked for a number, and changed nothing when told to leave it. |

## Stalls

- **Review launch refused, driver stopped** (`logs/build/rpc.jsonl`, the `subagent` call with `"workflow": true` and its error "workflow: true needs one fenced block…"). The driver had just read the `workflows/scripted-workflows` guide, which leads with the `workflow: true` form; `bc-durable-subagents`' `pi.md` shows the `options.script` form. The pi-subagents tool description tells agents to stop and report after a launch failure, and the driver did; a refusal for the call's shape, with the fix in the error, is not the kind of failure that rule is about. Not seen in the 0.13.0 run, where reviewers launched as separate calls.
- **Dependency install timed out** (`pip install` stopped after 120 s at `Collecting hypothesis`). The worker fell back to a venv with system site packages and said fresh provisioning was left to the integrator. Sandbox network; not a skill defect.
