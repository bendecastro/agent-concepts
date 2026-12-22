# Public skills match pi-subagents 0.91

Why: pi-subagents 0.91.0 (2026-12-20) changed its tools in a breaking way, and the README installs `npm:pi-subagents` without a version, so a stranger gets 0.91.0 while some public skill bodies still describe 0.90 call shapes; the first call in that shape is refused.
Done when: every public concept body's pi-subagents call shapes work on the version the README installs (either the bodies are updated for 0.91 and checked against it, or the README pins the version they were written for), and the stranger end-to-end build launches without a refused call.
Stage: next
Blocked by: nothing
Kind: bug
Source: self-improve

## Steps

- [ ] needs planning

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
