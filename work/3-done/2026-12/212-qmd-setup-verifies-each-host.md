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

## Requirements

### State model

For one authorized rollout, take the intended hosts and the target revision of the versioned collection definitions (a commit, or a content hash of the definitions file when the host has no git checkout) as inputs. Track two facts separately for each host: whether that revision is present, and whether setup applied it and the live global registry matches. A synced definition, exit zero, or a prior successful run is not current rollout evidence. On that host, compare `qmd collection list` with the expected collection names, and `qmd collection show <name>` with each expected root (its `Path:` line) and pattern; if the rollout changed contexts, compare `qmd context list` too. If the root cannot be read from the host's live registry, the host is not **Applied**. A collection the rollout removed must no longer be registered. Registration is not proof of embedding freshness.

| Host state | During setup and verification | Report for that host |
| --- | --- | --- |
| Target revision present; setup not yet run | Run the authorized setup there, then check live registration. Do not infer application from sync alone. | **Unchecked** until attempted and verified; then use the applicable row below. |
| Stale canon revision | Wait for or use the existing authorized sync path. Confirm the target revision before setup. An earlier setup on the stale revision does not count; apply and verify again after sync. | **Failed — stale canon** if observed stale at close-out; if it cannot be checked then, **Unchecked (last seen stale)**; otherwise report the retried result. |
| Target revision applied; live registration matches | Check setup success and the live registered collection on this host (not another host or the local YAML). | **Applied**, with the target revision and verification result. |
| Setup or registry check failed | Preserve the diagnostic, including a failed runtime health check before mutation. An existing registration does not turn a failed setup into success. | **Failed**, with the failing operation and reason. |
| Setup exited zero but registered the wrong collection, root, pattern or context, the expected entry is missing, or a collection the rollout removed is still registered | Treat the live mismatch as a verification failure. | **Failed — registration mismatch**, with expected versus observed. |
| qmd not installed on the host | Do not install it or run setup; the definition still syncs (per `bc-setup-project`). | **Unchecked — qmd absent**. If qmd is installed but `qmd status` fails, use the Failed row. |
| Host unreachable or not checked | Do not infer that sync or setup ran or widen access to get a result. | **Unchecked**, with the reason. If a setup failure was already observed, retain **Failed** and note that verification could not run. |

Hosts can sync or apply in either order or at the same time; each only advances on its own evidence. If one has the target revision and another has an older checkout, or one goes offline mid-rollout, report the actual mix of applied, failed and unchecked hosts, with one outcome per intended host. Report each host by its last direct observation: a host whose latest evidence is a stale revision, with no setup failure observed, that cannot be checked at close-out is **Unchecked (last seen stale)**; an observed setup failure stays **Failed**. Report full success only when all intended hosts are applied. Out-of-scope hosts are not contacted and not listed; they do not affect full success. A project recorded as excluded from the global qmd index starts no rollout and gets no host report. Do not introduce new sync or state storage.

## Steps

- [x] **Review the state model for a multi-host qmd rollout.** Blocked by: nothing. Write in `## Requirements` (or `docs/research/` if long) the table of host states: canon synced or stale, setup applied, failed, unreachable, or registered the wrong collection, and which mix the rollout reports. Done when an independent reviewer approves it and every host has its own outcome even when another succeeds. Out of scope: new sync or state storage. Reviewed 2026-12-10: reviewer (7 findings, 1 blocking) then re-reviewer (all fixed; 2 new on changed lines: root not shown by `collection list`, stale-then-failed order); both fixed by the parent and checked against qmd 2.5.3's `collection show` output; stop rule reached.
- [x] **`bc-qmd` and `bc-setup-project` verify per host.** Blocked by: the state model review. In `concepts/bc-qmd/body/SKILL.md` (collection setup, around lines 53–71): syncing the definition does not prove a host applied it; on an authorized multi-host rollout apply setup on each intended host, list its registered collections there, and report each host as applied, failed or unchecked. `bc-setup-project` (SKILL.md around 129 and 164–168) close-out says the same, keeps default-on registration and opt-out, and loads `bc-qmd` there (add the `loads` edge in `concepts/relationships.json`, regenerate). Owner machines, access and the private helper stay private (overlay only). Pressure test blind vs with rule (Terra low), fixtures: correct apply; stale checkout until updated; exit 0 but wrong or missing collection; unreachable host; an out-of-scope host never contacted; plus scaffold controls (qmd absent: report unchecked; opt-out: do nothing). Grade per-host artifacts and call logs, not the final claim. Away scenario: an unrelated team Markdown repo with no overlay and a non-SSH host simulator. Done when the rule is in both bodies and the pressure test holds with rule and shows the gap without it. Out of scope: provisioning remote access, requiring multi-host runs on every scaffold, porting the private script.

## Outcome

`bc-qmd` "Verify an authorized rollout per host": confirm the target revision per host, run the health check before setup, verify the live registry with `qmd collection list`, `qmd collection show` and `qmd context list`, and report one Applied, Failed or Unchecked outcome per intended host from its last direct observation. `bc-setup-project` step 9 closes out registration through it; an opted-out project gets no rollout or report. Pressure test, Terra low: blind rollout ran setup on stale hosts and before the health check and named an out-of-scope host; blind scaffold omitted the qmd-absent outcome; with the rule both held (`concepts/bc-qmd/tests/multi-host-rollout/results-2026-12-10.md`). Not exercised: a live rollout and the content-hash path.

Full gate on `2155e959`: 1027 passed, 5 skipped (release 0.15.0 batch). Combined review: two rounds (`review-1` changes, `review-2` approve).

Rounds: 3 blocking reviews (state model: two rounds, then the combined review)

Spent: 3h 16m active, 64.9M tokens, $22.70 (estimated; pi 11 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
