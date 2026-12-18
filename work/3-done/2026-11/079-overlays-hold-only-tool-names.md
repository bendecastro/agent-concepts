# Private overlays hold only tool names

Why: overlays are meant to name only the owner's tools. The `bc-pipeline-to-done` overlay states behaviour and overrides a public default, and the `bc-tdd` overlay states prohibitions and timing rules, so the owner's agents follow rules strangers never see. Evidence: the run folder `2026-11-28-private-to-public` (rules, pi-ext and concepts reports).
Stage: next
Blocked by: nothing
Kind: feature
Source: private-to-public audit 2026-11-28 (owner rec)
Dependencies: none new
Planned: bc-plan-to-pipeline 2026-11-28
Ready for agent: yes

## Requirements

- Audit every private overlay (`~/.config/agent-concepts/overlays/*.md`; seven today) line by line. Each line is a tool name or invocation form (stays), a generic rule (moves into the public body in generic form), a personal rule (moves to the owner's private preferences), or obsolete (dropped). Known cases (`concepts.md` "PRIVATE-RIGHT / overlay audit" and item 4 in the run folder `2026-11-28-private-to-public`): the `bc-pipeline-to-done` overlay's builder-effort override of the public default (public default at `concepts/bc-pipeline-to-done/body/SKILL.md` (line 57)) is personal; the `bc-tdd` overlay's "never pass `--basetemp`" and when-to-run-storage-health lines are rules to compare with `bc-safe-runs` before moving.
- Public-body moves are skill text changes and need a pressure test of each changed body. Private edits (overlays, preferences) happen outside the worktree and are done by the parent session; the worker writes the audit table and the public changes only.
- Out of scope: a lint warning for rule language in overlays (planner's call 2026-11-28: overlays are private, so the check would help only the owner; file it as an ideas line if wanted); renaming overlays.

## Steps

- [x] Audit the overlays. Blocked by: nothing. Stories: the owner sees every overlay line classed. Done when a table (overlay, line, class, destination, reason) is in this item's step notes, with no personal paths or terms (lint passes), covering every line of every overlay. Out of scope: moving anything.

  Audit (2026-11-28, eight overlays; line numbers are the overlay's own). Classes: tool = tool name or invocation form (stays); generic = moves to a public body; personal = moves to the owner's preferences; obsolete = dropped (already said by the public body, or a restatement).

  | Overlay | Line | Class | Destination | Reason |
  | --- | --- | --- | --- | --- |
  | bc-council-chain | 3 roster (all `council-` profiles but one) | tool | stays | `bc-council-chain` body line 27 delegates the roster to the overlay; it is configuration, not a rule |
  | bc-council-chain | 4 map-scout model | tool | stays (model only) | body line 39 delegates the model to the overlay |
  | bc-council-chain | 4 "if unavailable, relaunch from" the fallbacks file | obsolete as wording | reword to a bare tool line naming the fallbacks file | body line 39 already says what to do when the model is unavailable |
  | bc-council-chain | 5 sandboxed advisor kind and the extension that cleans up after them | tool | stays | names machine tools; body line 10 asks the overlay for it |
  | bc-design | 3 header, 5 worked-example test file | tool | stays | points at a file on this machine |
  | bc-durable-subagents | 3 header, 5 full-gate command | tool | stays | invocation form |
  | bc-pipeline-to-done | 3-7 job roles, models, caps from `agentOverrides` | tool | stays | body line 37 lets the overlay name roles and models |
  | bc-pipeline-to-done | 8 builder effort medium for every packet | personal | owner's preferences (agent-workflow topic) | overrides the public preflight step 7 default; a choice for the owner's quota, not a rule strangers need |
  | bc-pipeline-to-done | 9 file owner questions with the owner's question tool | tool | stays (tool only) | `source-work-items.md` line 62 lets the overlay name the tool |
  | bc-pipeline-to-done | 9 "put the question name in the `Waiting on owner:` line" | obsolete | drop | `source-work-items.md` lines 56-62 already own the `Waiting on owner:` line |
  | bc-pipeline-to-done | 10 publish-check command and checkout location | tool | stays | body line 60 asks for the overlay's checker |
  | bc-pipeline-to-done | 10 "Use `--branch master` in preflight" | obsolete | drop | body line 60 already says to pass the recorded target branch |
  | bc-self-improve | 3 header; 5 report directory; 6-8 time-report tool and its forms | tool | stays | paths and invocation forms |
  | bc-self-improve | 1 title names the skill's old name | obsolete | reword title to `bc-self-improve` | stale name |
  | bc-tdd | 3 guarded pytest command and its uv/venv forms | tool | stays | invocation form |
  | bc-tdd | 3 "Never pass `--basetemp`" | obsolete | drop | `bc-safe-runs` (loaded by `bc-tdd` line 8) owns it, plus the fallback line in `bc-tdd`; `rg` finds the rule there |
  | bc-tdd | 4 storage check "before a full suite or a confirm-red run on a large repo" | tool (name) + obsolete (timing) | keep only the tool name | timing is owned by `bc-safe-runs` (full suites) and `bc-tdd` line 140 (confirm-red on a large repo) |
  | bc-tdd | 5 offload command for full suites and browser tests | tool | stays (invocation form only) | when to offload is already an owner preference (Heavy runs) |
  | bc-work-sync | 3 publish-check command and checkout location | tool | stays | body step 5 asks the overlay for it |
  | bc-work-sync | 3 "Use `--branch` with the current branch" | obsolete | drop | body step 5 already says the current branch |
  | releasing | 1-6 where the private layer lives; run-folder location | tool | stays | `docs/guides/releasing.md` line 64 asks the overlay for exactly these paths |
- [x] Move generic rules into the public bodies. Blocked by: Audit the overlays. Stories: strangers get the rules the owner's agents follow. Done when each line classed generic is in its public body in generic wording (checked against `bc-safe-runs` for duplicates; `rg` finds one home), CONCEPT provenance updated, lint 0 ERROR; if no line is generic, the step notes say so and the step ticks. Out of scope: private files.

  No line is generic: every rule an overlay states is already owned by a public body (`bc-safe-runs`, `bc-tdd`, `bc-pipeline-to-done`, `bc-work-sync`, `bc-council-chain`) or is the owner's own choice. No public body changed.
- [x] Pressure-test each changed body. Blocked by: Move generic rules into the public bodies. Stories: same. Done when each body changed in the previous step has a scenario attacking the moved rule run per AGENTS.md § Test: the consuming agent on Terra low (`openai-codex/gpt-6.1-terra:low`; Haiku low when the Codex quota is out, said in the results file), a blind arm on master (concept and skill directories hidden, prompt without the concept's name, transcript searched for reads of the concept path) and an arm on the changed body, 3 runs each, graded on the artifacts; results filed in that concept's `tests/` with the date; changed arm 3/3; status refreshed; skipped with a note when no body changed. Out of scope: deploying.

  Skipped: no body changed in the previous step, so there is nothing to pressure-test.
- [x] Parent trims the overlays and moves personal rules. Blocked by: Audit the overlays. Stories: overlays hold only tool names. Done when the parent session has moved each personal line to the owner's preferences (or topic file), removed moved and dropped lines from the overlays, and noted each change in this step; every remaining overlay line is a tool name or invocation form. Out of scope: public files. Done 2026-11-28 by the parent: overlays trimmed per the audit table; builder effort moved to the owner's preferences (private config commit 9089606).

## Outcome

Audit only (parent step open): the audit table under the first step classes every line of the eight overlays. No overlay line held a generic rule missing from the public bodies, so no body, test or CONCEPT changed. Rule owners checked: [bc-safe-runs](../../../concepts/bc-safe-runs/body/SKILL.md), [bc-tdd](../../../concepts/bc-tdd/body/SKILL.md), [bc-pipeline-to-done](../../../concepts/bc-pipeline-to-done/body/SKILL.md), [bc-work-sync](../../../concepts/bc-work-sync/body/SKILL.md), [bc-council-chain](../../../concepts/bc-council-chain/body/SKILL.md). The parent trims the overlays and moves the one personal line (builder effort) to the owner's preferences.
