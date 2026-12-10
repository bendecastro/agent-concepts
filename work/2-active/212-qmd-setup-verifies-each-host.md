# qmd setup verifies each host

Why: the 0.14.0 private-versus-public comparison found the owner's preferences now require running per-machine qmd setup on every machine in scope and reporting where it actually ran. The public `bc-qmd` skill prescribes one versioned collection definition and local setup, but never says that syncing the definition does not prove each host applied it; a stale checkout or failed run leaves one host's index silently out of date.
Done when: `bc-qmd` tells an agent doing an authorized multi-host rollout to apply setup on each intended host, check the registered collections there, and report failed or unchecked hosts; the owner's machine list and access stay private; tested per the Test operation.
Stage: now
Blocked by: nothing
Kind: improvement
Source: private-versus-public comparison for 0.14.0 (run folder `2026-12-10-private-to-public-0.14.0`, PUBLIC-PARTIAL)
Planned: bc-plan-to-pipeline 2026-12-10
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5:medium
Held by: pi 01a25d30 since 2026-12-10 03:47 +00:00

## Steps

- [ ] **Review the state model for a multi-host qmd rollout.** Blocked by: nothing. Write in `## Requirements` (or `docs/research/` if long) the table of host states: canon synced or stale, setup applied, failed, unreachable, or registered the wrong collection, and which mix the rollout reports. Done when an independent reviewer approves it and every host has its own outcome even when another succeeds. Out of scope: new sync or state storage.
- [ ] **`bc-qmd` and `bc-setup-project` verify per host.** Blocked by: the state model review. In `concepts/bc-qmd/body/SKILL.md` (collection setup, around lines 53–71): syncing the definition does not prove a host applied it; on an authorized multi-host rollout apply setup on each intended host, list its registered collections there, and report each host as applied, failed or unchecked. `bc-setup-project` (SKILL.md around 129 and 164–168) close-out says the same, keeps default-on registration and opt-out, and loads `bc-qmd` there (add the `loads` edge in `concepts/relationships.json`, regenerate). Owner machines, access and the private helper stay private (overlay only). Pressure test blind vs with rule (Terra low), fixtures: correct apply; stale checkout until updated; exit 0 but wrong or missing collection; unreachable host; an out-of-scope host never contacted; plus scaffold controls (qmd absent: report unchecked; opt-out: do nothing). Grade per-host artifacts and call logs, not the final claim. Away scenario: an unrelated team Markdown repo with no overlay and a non-SSH host simulator. Done when the rule is in both bodies and the pressure test holds with rule and shows the gap without it. Out of scope: provisioning remote access, requiring multi-host runs on every scaffold, porting the private script.

## Outcome

<Filled when the item is finished or dropped.>
