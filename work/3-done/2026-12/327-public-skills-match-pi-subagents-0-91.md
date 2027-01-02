# Public skills match pi-subagents 0.91

Why: pi-subagents 0.91.0 (2026-12-20) split its one `subagent` tool into nine and refuses the old calls. The README installs the package without a version, so strangers get 0.91.0, and this machine has had it since 2026-12-22 09:09 UTC. The council, child-recovery and worker-deadline instructions still show the old calls.
Done when: no public concept body, README or guide tells an agent to make a pi-subagents call that 0.91.0 refuses; the README and the Pi mechanics page name 0.91.0 as the minimum version; every call form they show has been run on an installed 0.91.0; and one stranger end-to-end run launches its children without a refused call.
Stage: next
Built by: claude-code · anthropic/claude-opus-5-6:low
Reviewed by: claude-code · anthropic/claude-opus-5-6:medium
Blocked by: nothing
Kind: bug
Source: self-improve
Who else runs this: a TypeScript web app whose agent convenes a council on Pi with pi-subagents 0.91 — the advisors launch on the first call; a Go service worked from Claude Code or Codex, with no pi-subagents — nothing changes, because the Pi page is read only on Pi.
Planned: bc-draft-to-ready 2026-12-22
Dependencies: none new
Planned by: claude-code · anthropic/claude-opus-5-6:high
Weight: councils, child recovery and worker deadlines work again on Pi → reword the old calls for 0.91 only and state that minimum version. Rejected: wording that supports both versions (every call shown twice, for a version nobody installs fresh); pinning the README to 0.90.0 (keeps strangers on the old release, and breaks here, where 0.91.0 is installed); a lint check for old call names (seen once; the stranger test already meets a refused call before promotion).
State model: none, the change is tool names and call shapes in instruction text; no stored state, writers or transitions change
Plan review: approved in round 3 (fix-verifier · anthropic/claude-sonnet-5-6:medium, one note applied as described) 2026-12-22
Rounds: 3 blocking reviews, 0 replans
Settled:
- 2026-12-22 (owner, planning session, answer 1): plan the five picks as listed, this one first, for 0.91 only with the minimum version stated.

## Requirements

### Problem

The draft's evidence covered four places and assumed this machine still ran 0.90.0. Checked 2026-12-22 against the installed 0.91.0 (`docs/tool-reference.md`, § Old call shapes; `CHANGELOG.md`, 0.91.0 Breaking): `subagent` refuses any call with `action`, `workflow` or `args`, any other unknown field gets Pi's validation error, and `maxRuntimeMs` and the `guide` action are gone.

### Solution: old form → new form, by place

| Place | Today | Becomes |
| --- | --- | --- |
| `bc-council-mode/body/SKILL.md:20`, `bc-council-chain/body/SKILL.md:27` | `subagent({ action: "list" })` | `subagent_agents({ search: "council-" })`; a plain list stops at 30 agents, so an unsearched list can hide advisors. Keep the "name starts with `council-`" filter, because search also matches descriptions |
| `bc-council-mode/body/SKILL.md:36` | `subagent({ async: true, options: { script } })`, and "do not use `workflow: true`" | `subagent_workflow({ script: "…" })`, background by default; keep the warning, now against calling it with no `script` (which needs a separate workflow block in the reply) |
| `bc-durable-subagents/body/pi.md:22-34` | the fan-out example and the `options.script` paragraph | the same example through `subagent_workflow({ script })` |
| `pi.md:36` | the refused-call example built on `workflow: true` | the same rule with a 0.91 example (`subagent` called with `action`; the error names the replacement tool) |
| `pi.md:40` | `subagent({ action: "get", agent })` | `subagent_agents({ agent })` |
| `pi.md:44` | `options.timeoutMs` (alias `maxRuntimeMs`), "otherwise default to 30 minutes" | one child: top-level `timeoutMs`; a workflow: `options.timeoutMs` on `subagent_workflow`. Background runs in an interactive session have no default deadline in 0.91.0; foreground runs and sessions without a UI keep 30 minutes. `toolTimeoutMs` and `checkpointBeforeDeadlineMs` stay in `options` |
| `pi.md:40`, `docs/guides/workflows.md:296`, `bc-council-find-bugs/body/SKILL.md:62` | `skill` shown as a launch field | on a single launch `options: { skill }`; in a `runs.run`/`runs.all` child it stays a direct field |
| `pi.md:42` | "A launch `reads` list" | 0.91.0's `subagent` accepts `reads` neither at the top level nor in `options`; check whether a workflow child still takes it, then limit the sentence to where it works or drop it |
| `pi.md:64-65` | `outputSchema` and `outputMode: "inline"` beside a top-level single launch | on a single launch both go in `options`; `output` stays top-level; in a workflow child all three stay direct fields |
| `bc-council-mode/council-prompt.md:12-15`, `:27`, `:45` | "call `subagents_enable` first", the warning about `action: "guide"`, two `subagent({ action: "list" })` calls | drop the first two (0.91.0 has neither); line 27 as in the first row; line 45 searches for `surf-oracle` |
| `pi.md:62` | "In pi-subagents 0.90.0, …" output-capture claim | re-check the claim in the installed source, then restate it for 0.91.0 or correct it |
| `pi.md:80` | `action: "status"`, `"interrupt"`, `"resume"`, "never use `stop`, which cannot be resumed" | `subagent_status({ id })`, `subagent_stop({ ids: [id], interrupt: true })`, `subagent_resume({ id, message })` (child two: `index: 1`, now top-level). The caution becomes: never call `subagent_stop` without `interrupt: true` here, because a stopped run cannot be resumed |
| `pi.md:93`, `pi.md:109` | `children.list` | `subagent_status({ view: "children" })`, which lists up to the last 10 retained workflow children |
| `bc-ready-to-done/body/SKILL.md:138` | `options.timeoutMs` | the same one-child and workflow split as `pi.md:44`, by pointer where possible |
| `docs/guides/harnesses.md:115`, `docs/guides/pressure-test-harness.md:91` | 0.90.0 claims, including `skill` and `reads` on a launch; "`subagent list` returns" | re-checked for 0.91.0; `subagent_agents` |

Line numbers are from commit `7686ef67`. Repeat the search before editing: ``rg -n 'action: ?"|subagent\(\{|subagent list|options\.(script|timeoutMs)|workflow: ?true|maxRuntimeMs|children\.list|subagents_enable|`skill`|\bskill: ?(false|"|\[)|outputMode|outputSchema|`reads`|0\.90' concepts/*/body concepts/*/*.md README.md docs/guides packages scripts/*.md``. Dated history (a `CONCEPT.md` decision, a results file) keeps its old wording; `bc-council-mode/CONCEPT.md:29` describes `pi.md` in the present tense, so update it. Sort every hit into one of five groups: changed by the table; dated history; names an old form as refused; accepted by 0.91.0 where the text puts it (for example `outputSchema` on a `runs.all` child); not a pi-subagents call.

**Minimum version, stated twice.** The README's Pi install block and the top of `pi.md` say pi-subagents 0.91.0 or later, updated with `pi update --extensions`.

**Missing-tool stop.** `bc-council-mode`, `bc-council-chain` and `pi.md` stop when `subagent` is missing. Extend that to an outdated install: when the `subagent` tool declares an `action` field, stop and tell the user to update pi-subagents and restart Pi. Why that field: 0.90 declares it and 0.91.0 does not, and `subagent` is declared in every session. A missing `subagent_workflow` proves nothing, because codemode sessions do not list it and a setting can turn it off.

### Decisions (agent judgment, 2026-12-22)

1. The `runs.all` resume entries in `bc-council-mode` Protocol step 6 (`resume: "<runId>"`, no `agent` or `gate`) match 0.91.0's § Retained children and stay.
2. No rule changes, except that the missing-tool stop also covers an outdated install: a one-sentence mechanical stop, so a reading check covers it.

### Testing

- **Live probe on 0.91.0,** from a Pi session with the owner's normal install, launching only the cheapest read-only role. It runs every call form that the changed text shows; the builder lists them from the final diff. At least: search and describe agents; `subagent_workflow` with `validate: true`, then a real two-child run with `options.timeoutMs`; a single child with top-level `timeoutMs` and `toolTimeoutMs`, `checkpointBeforeDeadlineMs`, `skill` and `outputMode` in `options`; `subagent_status({ id })`; interrupt, then resume; resume of the second child with `index: 1`; the children view. The child to be interrupted gets a task of at least a minute; if it finishes first, repeat with a longer one. Record each call as sent and the first line of its reply. Each must be accepted; a refused form is corrected in the text and probed again.
- **Reading check** of every changed line against the table and the tool reference.
- **Stranger end-to-end run,** once, on the integrated tree: no `subagent*` call in any phase has `isError: true` for its shape.

### Out of scope

Support for 0.90; new 0.91 features (`tasks`, missions, schedules); private files (searched 2026-12-22, none use the old calls); the stranger driver, which already accepts 0.91.0.

## Steps

- [x] **Every pi-subagents call in the public text works on 0.91.0.** Blocked by: nothing. Covers: Requirements § Solution, § Testing.
  - Search again, edit each place in the table, then state the minimum version and the extended missing-tool stop.
  - Read `RELATIONSHIPS.md` of each changed concept both ways. Every `bc-council-*` chain and every skill that loads `bc-durable-subagents` consumes these calls by pointer; record any that repeats one.
  - The builder writes the probe script and the expected replies. The driver runs the live probe from its own Pi session, because a child has no launch tools. The driver also runs the stranger test, detached, after integration.
  - Records: a dated results file with a `Limits:` line under each changed concept's `tests/`; a dated design decision, the per-edge account from `RELATIONSHIPS.md`, provenance naming this item, and status frontmatter in each `CONCEPT.md`; then `python3 scripts/lint.py --write-status`, a `CHANGELOG.md` `[Unreleased]` line and a `.bc-agent/log.md` entry.
  - Done when: every remaining search hit is in one of the last four groups of § Solution, and the results file lists the groups; every probe call is accepted on 0.91.0 and recorded; the reading check passes; the stranger run shows no call refused for its shape; `python3 scripts/lint.py` reports 0 ERROR.
  - Out of scope: everything under Requirements § Out of scope; rewording rules that are not about a call.
  Review: changes requested by standards 2026-12-22
  Review: approved by spec and standards 2026-12-22
  Gate: pass live probe, lint and portability check at 8314d261 2026-12-22
  Gate: pass scripts/gate at a1e6ecc7 2026-12-22

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Live probe on 0.91.0 (unknown) | 1 | every call form in one session | all forms together | the reading check |
| Stranger end-to-end test (about 38 min) | 1 | the only check that meets the text as a stranger does | on the integrated tree, after the gate; a release soak on the same tree can supply it | other items' closeout |
| Review round (1–3 min each) | 1 | independent review of the diff and its evidence | one combined review when several of these small items land together | none |
| Local full gate (about 7 min) | 1 shared | integrating session only | with the other items landed in the same run | closeout notes |

## Notes

- **This item changes the instructions a Pi drain launches with.** Until it lands, a Pi drain on this machine meets refused calls, so build it first, on its own. A Claude Code session does not use these tools and can build everything except the live probe.
- Item `329-council-gets-owner-words-and-asks-questions` edits the same council launch steps and waits for this one. `324-handoff-pickup-before-pipeline-work` edits other lines of `bc-ready-to-done/body/SKILL.md`.
- The Evidence section below is the draft as filed. Its statement that the owner's machine runs 0.90.0 was true when written and is superseded by the Why line.
- 2026-12-22 (drain): landed at `d6e52e89`; the step stays open until the stranger run passes. The live probe refused the resume with `index: 1` that § Solution and § Testing name, so the text resumes a child of an ended workflow by its own run ID, and that form passed. A child model other than the role's own, the refusal of `model: "luna"`, and `worktree: true` on a single launch rest on the 0.91.0 package, as the results file says.

## Replan notes

### 2026-12-22

- **Trigger:** two blocking plan reviews in a row on new sequences: review 1 (launch fields that 0.91.0 moved into `options`, the `/council` prompt, probe coverage, the outdated-install stop), review 2 (a widened search whose Done when no correct build could meet).
- **Decision (agent):** the check changed from reading the plan to sorting every search hit. The sort found one refused form that both reviews missed (`bc-council-find-bugs/body/SKILL.md:62`), now in the table. Every other hit in the bodies, README and guides is in the table or in one of the four accepted groups. `pi-subagents` 0.90.0's source declares `action` on `subagent` (`src/extension/schemas.js:283`), so the outdated-install stop has a true trigger.

## Evidence

Report: `2026-12-22-agent-concepts-drain-release-session.md` in the owner's private agent-reflect report folder, new proposal 6 (owner picked it 2026-12-22).

- **Incident (2026-12-22 06:11 UTC, 0.18.0 release soak).** The stranger end-to-end test installed `npm:agent-concepts@0.18.0` and `npm:pi-subagents` (resolved to 0.91.0; `versions.txt` in the evidence) and ran the build on `openai-codex/gpt-6.1-terra` low. The build's first `subagent` call passed `options: {timeoutMs: 900000, checkpointBeforeDeadlineMs: 120000, artifacts: false}` and was refused: `subagent: unknown options key 'timeoutMs'. Valid options: acceptance, agentContract, …`. The agent retried with `timeoutMs` at the top level and went on; all later launches succeeded. Evidence: `~/.local/state/bc-swarm/2026-12-22-release-0.18.0/stranger-0.18.0/logs/build/rpc.jsonl` (first `tool_execution_end` for `subagent`, `isError: true`). That folder is machine-local and may be gone; the quotes above are the facts.
- **Cost seen.** The refused call made `scripts/stranger_rpc_driver.py`'s background tracking uncertain, so the driver held its full quiet period: build reply at 06:20:39, next phase at 06:30:44. With the refused call excluded, a replay of the same events through the driver's `BackgroundBuild` finishes early (checked 2026-12-22 after `deeaac0e` made the driver accept 0.91.0). For a stranger the cost is one refused call per launch shape the model copies from the body, and a model that does not recover would stop.
- **The source of the shape.** `concepts/bc-durable-subagents/body/pi.md:44`: "pass `options.timeoutMs` (alias `maxRuntimeMs`)"; `concepts/bc-ready-to-done/body/SKILL.md:138` points builders there. pi-subagents 0.91.0's CHANGELOG (Breaking): `subagent` now only starts children, with rarely used launch fields in `options`; status, resume, stop, steer, wait and reply moved to `subagent_status`, `subagent_resume`, `subagent_stop`, `subagent_steer`, `subagent_wait`, `subagent_reply`; workflows moved to `subagent_workflow`, whose `options` take `timeoutMs`; the bundled `pi-subagents` skill and the `guide` action are gone, and old shapes are refused, not translated.
- **Other bodies to check** (a grep on 2026-12-22 for `options.timeoutMs`, `action: "status"`/`action=status`, `action: "resume"`/`action=resume` and `workflow: true`/`workflow=true` matched only these): `concepts/bc-council-mode/body/SKILL.md:34` (async workflow script via `subagent({ async: true, options: { script … } })`), `concepts/bc-durable-subagents/body/pi.md:34-36` (`options.script`, `workflow: true`, correcting a refused call) and `:44`, `concepts/bc-ready-to-done/body/SKILL.md:138`. The grep is not a full audit: other 0.90 names (for example `subagent({action: …})` written another way, or mentions of the `pi-subagents` skill or guide) are `not known`.
- **Frequency.** Seen once (this soak); the 0.17.0 soak on 2026-12-18 ran pi-subagents 0.90.0, before 0.91.0 existed. It will recur on every stranger launch that follows `pi.md:44` until fixed.
- **Already covered.** `bc-durable-subagents/body/pi.md:36` ("Correct a refused call once") is why the stranger recovered. The owner's own machine still runs pi-subagents 0.90.0 (`~/.pi/agent/npm/node_modules/pi-subagents/package.json`, checked 2026-12-22), so the owner's sessions do not see the refusal; updating the bodies for 0.91 before the owner upgrades would break the owner's sessions instead, unless the wording works on both.
- **What the fix would not cover.** A future breaking pi-subagents release; the stranger test's driver accepts only listed versions, which at least makes such a release visible as a slow build.
- **Rough cost (estimate).** Reading 0.91.0's tool schemas and the four bodies, rewording a handful of lines so they hold on 0.90 and 0.91 (or pinning the README install), one stranger end-to-end run (about 30 minutes) and the release-note line; under half a day. If the bodies change gate or launch rules, the workspace test rule applies.
- **Overlaps.** Draft `326-push-only-your-own-commits-beside-another-session` (unrelated clause); `bc-durable-subagents` R1.7 wording landed in item 322 (`ec44ba69`) sits near `pi.md:34-44`.

## Outcome

The council, child-recovery and worker-deadline instructions use the calls pi-subagents 0.91.0 accepts, the README and `pi.md` name 0.91.0 as the minimum with the update command, and an outdated install stops a council the way a missing tool does (`d6e52e89`). A live probe on an installed 0.91.0 accepted every form it could judge and refused the ones the text calls refused; three forms rest on the package's source or documentation, listed in the results file's Limits. The stranger end-to-end run on `a1e6ecc7` passed every graded row, with no subagent call refused. Full gate: 1453 passed, 22 skipped on macOS; the files with Linux-only tests were rerun on Linux on the same tree, 76 passed, 1 skipped.

Spent: 4h 38m active, 51.9M tokens, cost unknown (estimated; pi 0 sessions, claude-code 13 sessions without cost, codex 0 sessions; other tools not counted)
