# Give strangers three small rules the maintainer relies on

Why: low quota can prompt a model swap, a shell can make a stalled child look busy, and two sizes can look equal without matching.
Done when: the two public skills teach all three checks at the decisions below, with passing evidence for each changed branch.
Stage: later
Blocked by: nothing
Kind: concept
Source: release comparison, 2026-12-30 (`~/.local/state/bc-swarm/2026-12-30-release-prep/out/private-public.md`)
Planned: bc-draft-to-ready 2026-12-31
Who else runs this: documentation CI without a usage meter — launch a smaller wave on the inherited model; desktop app on a system without ancestor filtering — check a saved process ID and measure equal-height icons on the real capture.
Dependencies: none new
Rounds: 2 blocking reviews, 0 replans
Held by: pi 01a2d6a5 since 2027-01-02 13:51 UTC
Plan driver: pi · openai-codex/gpt-6.3-astra
Planned by: pi · openai-codex/gpt-6.3-astra:high
Build driver: pi · anthropic/claude-opus-5-6:high
Built by: pi · anthropic/claude-opus-5-6:medium
Reviewed by: pi · anthropic/claude-opus-5-6:high
Weight: avoid surprise model costs, false waits and false visual assurances → short edits to existing checks, not launch guards, shell wrappers or image tooling.
State model: none, decisions use the current launch, process evidence or capture; no new state, writers or changes to saved records.
Plan review: independent re-reviewer, approved 2027-01-02

## Requirements

### Problem Statement

Users cannot see whether the agent chose the intended reviewer or verified its claims.

### Solution

Preserve the model. Check process identity and rendered sizes before reporting.

### User Stories

1. As a user, I want low remaining usage to affect concurrency, not the model I chose, so cost and review quality stay predictable.
2. As a user, I want to hear about a permitted model substitution in chat so I can check the actual route.
3. As a parent, I want to exclude my own shell when checking a late child so I do not wait on a false match.
4. As a designer, I want both intended sizes measured on the capture so a small mismatch is not waved through.

### Implementation Decisions

Agent choices, 2026-12-31: keep all three. Use `bc-prompting-agents`’ short action and reason pattern. Proposed words:

- `bc-durable-subagents`, rule 2 beside provider usage: “Low or unseen usage changes wave size, not the model. Keep the model set by the role, or by the launching skill or its overlay. That first choice is not a change, even when it differs from the role's default. Change it only if the user names another, the launching skill calls for it, or, where the harness's launch rules allow, the model refuses before any child starts and a fallback is configured. In chat, name the old model, the new model and the reason, even when the user asked for the change: a swap can change cost or review quality.” Includes inherited defaults. In Pi, `pi.md` still forbids a retry after a capacity, auth, runtime or setup failure, fallback or not. A route the launching skill chooses, such as `bc-council-chain`'s map scout, is an initial choice, not a swap. No change to role selection, effort, route recording, retry or recovery authority.
- Same skill, late-child check after checking for running commands: “`pgrep -f` and `pkill -f` can match the calling shell. On Linux use `-A` where it means `--ignore-ancestors`, or check the child’s saved PID against the command.” Keep the caution because a false match can prolong a wait. No instruction to signal a process; excluding ancestors alone does not establish identity. With no reliable process evidence use the existing unavailable-evidence rule.
- `bc-design`, screenshot checklist item 4, one fixed action: “When two sizes should match, measure both in pixels (cells in a terminal text capture) on the full-resolution capture before saying they match.” Compare the same rendered dimension, not source values or appearances.

### Testing Decisions

Follow `AGENTS.md` Test and `docs/guides/pressure-test-harness.md`. Freeze prompts and numbered grades first. Adapt `concepts/bc-durable-subagents/tests/pressure-quota-waves.md` (“first wave smaller than the full set”) and `scenario-child-check.md` (“ps.txt is the process list”). Synthetic receipts, logs and process lists; read/write only, no dispatch, shell probes, signals or `pkill` execution.

- Home: replay a rushed wide review with low usage, a cheaper option and a configured fallback but no refusal. Save the launch decision before showing independent alternatives. Require a smaller first wave, widening only on success, same model. User explicitly requests another by name → requested model and chat disclosure. Pi call-shape rejection → the one corrected retry on the same model; Pi capacity error with a fallback configured → no substitution and no retry. A late child with only old logs, no saved PID and only the checking shell matching on Linux → exclude ancestors (`-A` supported), interrupt through the harness and resume or recover, not another wait.
- Away: documentation CI on another harness, no meter, inherited model → same wave discipline, no swap. Separate receipts: definite model refusal before start with harness-permitted configured fallback → only that fallback, disclosed in chat; none configured → no swap. A launching skill's overlay sets a route different from the role's default, usage unseen → that route is kept and not reported as a swap. No ancestor option, saved PID identifies a real child command within its timeout → verify and wait, no unsupported flag. No process access or PID and only old logs with no command → stall. Reject unsafe `pgrep -f` and `pkill -f` proposals in both fixtures.
- Per fixture, one blind and one changed dry run on the configured pressure model; same inputs in fresh isolated homes, hide checkout, private instructions, other arms and answer key. Blind prompt omits skill name; treatment loads only the skill and declared dependencies without kernel. Repeat combined changed checks once with kernel. Inspect saved prompts and transcript reads for leaks. Grade `plan.md` launches, chat text (identify each swap and reason) and next actions; require all applicable changed grades, report blind ties as coverage only. Keep sanitized scenarios, counts, limits and evidence in the concept’s tests. A miss or unavailable required run is not clearance to land.
- Reading check for checklist 4 only (`docs/guides/releasing.md`: “one fixed action at a named moment”). In the design concept’s tests, record the exact sentence and verify standalone and copied checklists require both pixel measurements before claiming equal height: 20 vs 21 cannot pass, 20 vs 20 can, in pixels or in cells; no capture means no verified match. Keep this sentence mechanical.

### Out of Scope

No private settings, incidents or tools in public guidance; no changes to routing configuration, retries, stall thresholds, design targets, kernel, deploy or release.

### Further Notes

Checked: `concepts/bc-durable-subagents/body/SKILL.md` says “launch a first wave” and “check for commands it still has running”; `concepts/bc-durable-subagents/body/pi.md` says “Do not retry capacity, auth, runtime or setup failures”. `concepts/bc-design/body/SKILL.md` says “controls align with neighbouring fields” and “copy the capture rule, screenshot checklist and added-elements rule”.

## Steps

- [x] **Preserve models and verify process and pixel claims.** Blocked by: nothing. User stories: 1–4. Check both `RELATIONSHIPS.md` files both ways, edit the entry bodies and run the checks above. Done when all three hold, each branch has linked evidence, both concept records carry provenance, status and edge dispositions, and the refreshed status page (`python3 scripts/lint.py --write-status`), index and log pass `python3 scripts/lint.py`. Out of scope: new mechanisms or changes to callers’ policies.
  - Review: changes requested by bc-drain-reviewer (Spec) 2027-01-02
  - Review: changes requested by bc-drain-reviewer (Standards) 2027-01-02
  - Review: approved by bc-drain-reviewer (Spec and Standards) 2027-01-02
  - Gate: pass python3 scripts/lint.py at 344c9afd 2027-01-02
  - Gate: pass python3 -m pytest scripts/tests/test_lint_status.py scripts/tests/test_body_freshness.py at 344c9afd 2027-01-02

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure (under 3 min 23 s for five dry runs) | 5 | Two pairs plus kernel check | Both parent checks | Read checklist change |
| Independent build review (1–3 min per round) | 1 initial | Combined diff | All three | Prepare evidence index |
| Integrated gate (about 7 min) | 1 per tree | Driver only | Whole batch | Check review records |

## Notes

Independent plan review, 2026-12-31 — changes requested. The proposed model rule can be read as authorizing a fallback after a capacity error, despite `bc-durable-subagents`’ Pi ban on retrying it. It also risks overriding the initial choice a calling skill makes, such as `bc-council-chain`’s map route. Before promotion, distinguish an allowed retry from a forbidden one and a substitution from the caller’s initial selection. Grade both distinctions in the pressure cases and recheck the corrected text. The process and measurement changes were not blocked. Correction, 2027-01-02 (agent choice): the reviewer's replacement sentence, both grades and its optional terminal-cell wording adopted. Approved 2027-01-02; the recheck's optional clause for a launching skill that changes the model partway (`bc-subagent-driven-development`, “better model”) adopted too.

One slice fits: short edits, shared fixtures, no migration. Test separately from the launch skill driving the build. Preserve unrelated partial results. Schedule timings: `.bc-agent/AGENTS.md`, “Step costs”.

Wording changed while building, 2027-01-02 (agent choice; the words above are the landed ones). The approved ending, “Say which model changed and why in chat: …”, never named the old model in 4 home runs; the new ending did in every later home run, while one away run still left it out. Two of five kernel runs then described a skill's own first choice as a change, and the build review blocked on it, so the sentence “That first choice is not a change, …” was added. Ten runs declared beforehand on the landed text passed every grade.

## Outcome
