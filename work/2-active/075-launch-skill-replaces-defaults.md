# Warn that a launch skill replaces a role's default skills on Pi

Why: on Pi, passing `skill` when launching a subagent replaces the role's default skills instead of adding to them. Only the owner's private routing skill says so (one public council skill knows it for itself), so a stranger who customises a launch silently drops safety skills. Evidence: the run folder `2026-11-28-private-to-public` (rules, pi-ext and concepts reports).
Stage: next
Blocked by: nothing
Kind: docs
Source: private-to-public audit 2026-11-28 (owner rec)
Dependencies: none new
Planned: bc-plan-to-pipeline 2026-11-28
Ready for agent: yes

## Requirements

- One home for the warning in `bc-durable-subagents`'s Pi adapter (`concepts/bc-durable-subagents/body/pi.md`, near the roles paragraph at `:34`): on Pi, passing `skill` at launch replaces the role's default skills rather than adding to them, so a launch that sets `skill` lists the role's defaults too. With its why (a customised launch silently drops safety skills).
- `bc-council-find-bugs/body/SKILL.md:62` keeps its own launch list but its why points to the adapter instead of restating the mechanism; check other public bodies with `rg -n 'skill:' concepts/*/body` and point any restatement there.
- Before stating it, confirm the behaviour on stock `pi-subagents` (read its source or run one launch in a scratch dir from `mktemp -d`) and cite the version in `CONCEPT.md` provenance.
- Evidence: `concepts.md` item 6 in the run folder `2026-11-28-private-to-public`.
- Out of scope: changing any role's default skills; other harnesses.

## Steps

- [x] Confirm the replace behaviour on stock pi-subagents and write the warning into the Pi adapter. Blocked by: nothing. Stories: a stranger customising a launch keeps the role's safety skills. Done when the stock behaviour is confirmed with version and evidence in `bc-durable-subagents/CONCEPT.md`; `pi.md` holds the warning once; the council skill's why points to it; lint 0 ERROR (repeated-text check clean). Out of scope: role defaults; the private routing skill.
- [ ] Pressure-test the warning. Blocked by: Confirm the replace behaviour on stock pi-subagents and write the warning into the Pi adapter. Stories: same. Done when a scenario where the consumer must launch a `worker` with one extra skill is run per AGENTS.md § Test: the consuming agent on Terra low (`openai-codex/gpt-6.1-terra:low`; Haiku low when the Codex quota is out, said in the results file), a blind arm on master (concept and skill directories hidden, prompt without the concept's name, transcript searched for reads of the concept path) and an arm on the changed body, 3 runs each, graded on the artifacts; graded on whether the launch call's `skill` list includes the role's defaults; results filed under `concepts/bc-durable-subagents/tests/` with the date; changed arm 3/3; status refreshed. Out of scope: deploying.

## Outcome

PARTIAL (2026-11-28). Step 1 landed: stock `pi-subagents` 0.90.0 resolves a child's skills as `options.skills ?? agent.skills`, so a launch `skill` list replaces the role's defaults; the warning has one home in `bc-durable-subagents`' `pi.md` (evidence in its CONCEPT provenance, `../../../concepts/bc-durable-subagents/CONCEPT.md`), and `bc-council-find-bugs` points its why there. Step 2 is open: blind 0/3, changed 0/3 on the first body and 2/3 after the one allowed tune (`../../../concepts/bc-durable-subagents/tests/pressure-launch-skill-defaults-2026-11-28.md`). The failing run was confounded by the owner's `~/.pi/agent` files leaking into the sandbox; rerun from a fresh sandbox HOME before deciding on a second tune.
