# Richer work data for dashboards

Why: `work_index.py --json` gives raw facts, but a dashboard needs answers worked out from them (can an agent start this item, what does it wait on, where is it in the owner's order). The owner's own dashboard computes about ten such fields in its own TypeScript reader instead of reading the JSON, so a stranger building a dashboard would have to work them out again from the rules and get the subtle ones wrong (a ready item waiting on a draft already needed a review fix). The JSON is also too slow to poll: 12.6 s for 145 items and 47 s for a project of about 270, nearly all of it spent reading per-item git history (measured 2026-12-09; the split between history and the rest is not measured yet).
Done when: `--json` has the fields below, documented in `work-data.md` with their reliability, added without a `format_version` change; `--no-history` skips history and history is read with one `git log` over `work/` rather than one per item, with the before and after times recorded; the owner's dashboard reads the JSON instead of its own item parser, with its screens unchanged (separate item in the dashboard repository); tests for each new field, including a property test that `state` agrees with the drain's claim rule.
Stage: next
Blocked by: 203-drafts-and-ready-work-folders
Kind: feature
Source: owner request 2026-12-09 (what work data would help strangers build a dashboard)
Planned: owner decisions 2026-12-09 (recorded under Decisions)

## Decisions

- Per open item, `state` is one of `draft`, `ready`, `waits-on`, `waiting-on-owner`, `replanning`, `held`, `active`; closed items are `done` or `dropped`. `waiting-on-owner` comes from the `Waiting on owner:` line (the owner chose the name, 2026-12-09).
- Also added per item: `waits_on` (open blockers), `blockers` (all open items it waits on, transitively), `unblocks`, `order` (position in `order.md`, or `null`), `progress` (`{done, total}` for top-level steps), `created`, `started`, `finished` (dates taken from history), `changed` (last commit date). Top level: `generated_at`, `project` (folder name), `head` (commit), and `ideas.items` (the idea lines).
- For projects with more than one person (owner's answer 2026-12-09): each history event gets `author` (the commit author's name, never the email); `held_by` gets `author`, from the commit that added the `Held by:` line; `header.issue` reports the `Issue:` line; `header.extra` holds every `Label: value` header line the format does not know, so a team can add lines such as `Assignee:` without changing the script; the top level gets `branch`, the branch the JSON was read from, beside `head`.
- The JSON's `warnings` list (path, message, severity) belongs to `205-rounds-line-and-parse-warnings`, which needs it for the dashboard's warning box.
- Left out on purpose: assignment rules, permissions, notifications, branch activity, step ticks on unmerged branches, leftover branches and worktrees, session data, cost totals across items, a JSON Schema file (the `work-data.md` tables do that job).

## Steps

- [x] Measure where `--json` spends its time; one `git log` for all history and a `--no-history` flag; record before and after times.
  Notes: Baseline `--json`: 61.165 s wall in this checkout; recon found 155 Git processes and ~97% of profiled time in per-item history. Bulk `--json`: 3.122 s; `--json --no-history`: 0.635 s (wall, stdout discarded).
- [x] Derived fields and `state` in `work_index.py` (scaffold and project copies identical); tests first, including the property test against the claim rule.
- [x] Collaboration fields (`author`, `held_by.author`, `header.issue`, `header.extra`, `branch`); tests first, including an unknown header line passing through.
- [x] `work-data.md` documents each field and its reliability.
- [x] Dashboard reads the JSON instead of its own item parser (dashboard repository item), screens unchanged by before-and-after screenshots.

## Outcome

`--json` gained derived fields, `state`, collaboration fields and one `git log` for all history, with `--no-history` making no git calls; `work-data.md` documents each field and its reliability; scaffold and project copies are byte-identical. Released in 0.14.0 (CI gate run 48448548406). Dashboard side landed as bc-agent-dashboard item `022-read-work-data-json` (local repository, closed 2026-12-10; two blocking dashboard reviews, then parent fixes under the stop rule). Before-and-after screenshots are in the owner's notes for the dashboard (topic `work-data-json`).

Rounds: 1 blocking reviews, 0 replans

