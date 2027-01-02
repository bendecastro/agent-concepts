# Release audit since v0.5.0 (2026-11-28)

Sorts each discipline concept's body changes since v0.5.0 into rule changes and wording changes, per [releasing.md](../../guides/releasing.md) step 2. `git diff --stat v0.5.0..HEAD -- 'concepts/*/body/*'` touches 33 body files in 27 concepts; `git log v0.5.0..HEAD -- concepts` lists 51 commits, all dated 2026-11-28, from work items 055–067 (`055-project-files-in-scaffold` through `067-planning-map-mode`, plus the still-active `062-kernel-in-every-install`, which changed install files and a kernel test but no concept body). Every test named below was checked against commit times (`git log --format=%ci`); times are UTC on 2026-11-28. A test recorded in the change's own commit counts as run after it, following the v0.5.0 audit.

Model: the configured pressure-test model is Terra (`openai-codex/gpt-6.1-terra`). Tests marked **Haiku** ran on `anthropic/claude-haiku-5-5` low instead, mostly because Codex quota was exhausted (059 and 066 by owner choice).

## Rule changes and the test that covers them

| Rule | Concepts | Covered by |
|---|---|---|
| Kernel owns the unattended default: when no one can answer, take the recommended option, record it in the work as an assumption made because no one could answer; skip destructive, unauthorised-publishing and owner-only steps and record each as an open question (`058-kernel-unattended-default`) | agent-kernel (`592e54b` 07:05 … last change `6395b53` 11:25); bc-design and bc-tdd trimmed to their deltas (`592e54b`, `ab743e9` 07:09) | [unattended-default pressure](../../../concepts/agent-kernel/tests/pressure-unattended-default.md) round 4, **Haiku**, recorded in `6395b53` 11:25: **FAIL 5/6** (new kernel A 3/3, B 2/3; old kernel 0/6). Failing criterion: criterion 1 on the scheduled-job Prompt B — one run recorded the choice "as the default", not as an assumption made because no one could answer. **Owner-accepted** 5/6 (`a200c7a`, 2026-11-28). Terra round 3 (`97aad7d` 11:16) was 1/6 strict; not rerun on Terra after round 4 |
| Findings-filing rules move into the new `bc-file-findings` module; find-bugs, architecture and security audit load it, self-improve, prototype and challenge-plan load it when output becomes project work; security audit files only picked findings (`056-file-findings-module`) | bc-file-findings, bc-find-bugs, bc-improve-codebase-architecture, bc-council-audit-security, bc-self-improve, bc-prototype, bc-council-challenge-plan (`62852a6` 11:16, `2a8ea14` 11:27) | [file-findings pressure](../../../concepts/bc-file-findings/tests/pressure-file-findings-results-2026-11-28.md), **Haiku**, recorded `62852a6` 11:16: with 3/3 after one tune, without 3/3 (parity, not improvement). Security audit filing rerun 2/2, **Haiku**, recorded `2a8ea14` 11:27 ([results](../../../concepts/bc-council-audit-security/tests/results-2026-11-28.md)). The other loaders repeat the rule and use this test; architecture scenario C1 was not rerun against the module |
| Fallback lines (used when `bc-file-findings` is absent) add "placed in `work/order.md`, then `work_index.py --check`" | bc-find-bugs, bc-improve-codebase-architecture, bc-council-audit-security (`9514286` 11:30) | None after the change — see Gaps |
| Teach hosting map, marker rule and never-create rules get one home in `bc-teach`'s `HOSTING.md`; setup and wiki-maintain point at it (`057-teach-hosting-module`) | bc-teach, bc-setup-project, bc-wiki-maintain (`404a991` 11:22, `0c3bbe6` 11:38) | [host integration](../../../concepts/bc-teach/tests/pressure-host-integration-results-2026-11-28.md), **Haiku**: scenario 1 3/3 (`404a991`), scenario 4 3/3 rerun recorded `0c3bbe6` 11:38; marker drift by `test_scaffold_maps_match_teach_hosting_home`. `HOSTING.md` was read in only 1 of 3 scenario 4 runs |
| bc-wiki-maintain fails closed when `HOSTING.md` cannot be found (every mapped path teach-owned, classify as `skip`) | bc-wiki-maintain (`0c3bbe6` 11:38) | None — see Gaps |
| qmd query rule: 2–4 keywords, `qmd search` first, one `qmd query --no-rerank` rerun on a miss, full `qmd query` only when ranking matters; wiki-maintain and vault-block bans narrowed to inline reads (`059-qmd-query-contradiction`) | bc-qmd, bc-wiki-maintain, bc-setup-project scaffold (`010a76b` 10:26) | grep-baseline round 2, **Haiku** (owner-approved substitute), recorded `010a76b`: paraphrase PASS 2/2; accuracy check for the figures (`010a76b`) |
| Wiki timer install moves to `bc-wiki-maintain`'s `INSTALL-TIMER.md`; setup step 10 offers and loads it, qmd search is not promotion, "just enable"/"don't ask" is not confirmation of the shown units, a declined install leaves a parking-lot line (`060-wiki-timer-install-to-wiki-maintain`) | bc-setup-project, bc-wiki-maintain (`3300d30`, `524a679` 10:30, tune `e70d7e1` 10:34) | [timer pressure on Terra](../../../concepts/bc-setup-project/tests/pressure-wiki-maintain-timer-results-terra-2026-11-28.md), recorded `d145302` 10:42: tuned 4/4, master 1/4. The earlier **Haiku** run (`851dc72` 10:30) failed 1/4 and drove the tune |
| Timer install also installs and verifies the `bc-wiki-notify@.service` template; runner README links there (`065-timer-install-includes-notifier`) | bc-wiki-maintain `INSTALL-TIMER.md`, `runner/README.md` (`f8a3f61` 16:13) | Not a pressure test: scripted sandbox install (scratch HOME, systemctl shim, `systemd-analyze verify`) recorded in `f8a3f61` ([results](../../../concepts/bc-setup-project/tests/pressure-wiki-maintain-timer-notifier-install-results-2026-11-28.md)), plus two red-first tests in `test_wiki_maintain.py`. The agent-confirm path was not exercised |
| Scaffold `.bc-agent/AGENTS.md` owns role lookup and the worktree numbering rule; callers point at it, with old-project fallbacks; bc-plan-to-pipeline keeps the full numbering rule (`055-project-files-in-scaffold`) | bc-setup-project scaffold + MIGRATIONS, bc-plan-to-pipeline, bc-triage, bc-work-sync, bc-pipeline-to-done, bc-diagnosing-bugs, bc-domain-modeling, bc-find-bugs, bc-improve-codebase-architecture, bc-prototype (`a65307e` 06:54, `74645d3` 07:02, `28bd6b9` 10:38) | [worktree-numbering pressure](../../../concepts/bc-draft-to-ready/tests/pressure-worktree-numbering-results-2026-11-28.md) on Terra, recorded `28bd6b9` 10:38: skill-only (old scaffold) 3/3, with-block 1/1. The other callers swap their inline rule for a pointer to the same scaffold text plus a table-less fallback: read check, no new stop |
| Dependency check is its own planning step 2 on every plan; ready bar requires a `Dependencies:` line; `work_index.py --check` fails a new ready item without it (`063-plan-always-asks-dependencies`) | bc-plan-to-pipeline (`f0f4ccc` 11:14, `ad8637f` 11:20); bc-setup-project `work_index.py`, templates, MIGRATIONS (`342451a` 11:07) | [planned-dependencies pressure](../../../concepts/bc-ready-to-done/tests/pressure-planned-dependencies-results-2026-11-28.md), **Haiku**, recorded `ad8637f` 11:20: new 6/6, master 0/6. The script check by `test_work_index_dependencies.py` (`342451a`) |
| Step 2 says where the answer goes when the item cannot exist yet: in a worktree, carried in the ideas line; without a "Where things go" table, in `prd.md` | bc-plan-to-pipeline (`59a23ea` 11:28, committed as "review nits (text only)") | None after the change — see Gaps |
| Wiki read path: search is two copy-as-written lines; open at most the top three returned pages, stop at the first that answers, never list/read every page or open `index.md`/`map.md`/`log.md` (`064-wiki-read-path-reads-whole-vault`) | bc-wiki-maintain, bc-setup-project scaffold + MIGRATIONS (`e52efcf` 16:20) | [read-path rerun](../../../concepts/bc-wiki-maintain/tests/pressure-read-path-results-2026-11-28-rerun.md), **Haiku**, blind baseline, recorded `e52efcf`: master 2/3 failed, changed 3/3; scaffold copy by byte-equality test. Scenarios 1–4 not rerun |
| A go-ahead during planning approves the plan, not a build; the ready line is part of finishing (`066-planning-go-ahead-is-not-build`) | bc-plan-to-pipeline (`6277b69` 12:26) | [go-ahead pressure](../../../concepts/bc-draft-to-ready/tests/pressure-go-ahead-is-not-build-results-2026-11-28.md), **Haiku**, recorded `6277b69`: master 1/3, changed 3/3 after one tune; [stranger rerun](2026-11-28-stranger-end-to-end-066-rerun.md) on **Haiku** passed every row |
| Map mode: a new idea with unsettled questions becomes a `Kind: map` item (or `docs/changes/<slug>/map.md`) of typed task and grilling steps with Slice last; Slice is a fresh planning run; GitHub map requests become an ideas line (`067-planning-map-mode`) | bc-plan-to-pipeline `SKILL.md`, `map-mode.md` (`c84f4a5` 15:39, `3936f21` 16:06, narrowed `28effcc` 16:20) | [map-mode pressure](../../../concepts/bc-draft-to-ready/tests/pressure-map-mode-results-2026-11-28.md) on Terra with blind baseline, recorded `dd7b90c` 15:54: map master 0/3 → changed 3/3, settled 3/3 both. The owner-chosen narrowing passed one Terra regression run per scenario (map 1/1, settled 1/1), recorded in `28effcc` 16:20 |
| Five third-review nits in `map-mode.md`, applied after the last test in merge `8dffe46` 16:33 (see the next table) | bc-plan-to-pipeline | Untested; owner approved releasing with them (2026-11-28, "just go ahead") |

### `067-planning-map-mode` third-review nits (`8dffe46` 16:33)

| Nit | Kind | Note |
|---|---|---|
| Stuck at Slice with Not yet specified non-empty: each remaining question becomes a grilling step | Rule | Extends handling to a path the test did not reach (no run worked a map to Slice) |
| A question the Slice-time planning run cannot settle goes back on the map as a typed step; Slice stays open; stop | Rule | Same: Slice was never exercised |
| Before ticking Slice, point every `Blocked by:` naming the map at the new build items | Rule | Same: Slice was never exercised |
| Without a table, the map home in a legacy `.bc-agent/` vault is its plans folder | Rule | New home path; the change-folder home was checked by reading only |
| GitHub map request without a table: note it in `map.md` itself | Rule | New fallback; the GitHub path was checked by reading only |

All five extend handling to paths the Terra runs did not reach. The owner approved releasing with them untested (2026-11-28, "just go ahead").

## Wording changes only

- `061-lint-repeated-text-and-copies`: `repeated-text-allow` markers in bc-finishing-development-branch, bc-safe-runs (two) and bc-self-improve, and a `copy-of` marker in bc-subagent-driven-development (`74823a4` 15:38). HTML comments read by lint; no instruction text changed.
- bc-design and bc-tdd (`592e54b`, `ab743e9`): the unattended "take the recommended option and continue" moved to the kernel (table row 1); each keeps only its delta (bc-design: record each assumed answer in the report; bc-tdd: proceed without plan approval and record the behaviour list and interface).
- bc-teach `SKILL.md` (`404a991`, `0c3bbe6`): the host maps and glossary-ownership text moved unchanged into `HOSTING.md`, with a pointer left behind.
- bc-setup-project `MIGRATIONS.md` entries for 055, 059, 063 and 064: a human-facing reference, not agent instructions (as in the v0.5.0 audit).
- bc-plan-to-pipeline step 8 (`59a23ea`): the report also names a missing `Dependencies:` line; the ready bar itself is unchanged, so no new stop.

## Gaps

None open. The integrating session read-checked three clauses the audit found after their tests; each is a one-line routing or stop clause with no judgment in it, which releasing step 2 allows to be checked by reading:

- **`056-file-findings-module` fallback lines** (`9514286` 11:30): "each placed in `work/order.md`, then `work_index.py --check`" in three fallbacks. It restates two mechanical steps the module already holds (and was tested with) and runs only when the module is absent.
- **`057-teach-hosting-module` fail-closed sentence** (`0c3bbe6` 11:38): when `HOSTING.md` cannot be found, bc-wiki-maintain treats every mapped path as teach-owned and classifies candidates there as `skip`. A one-line stop: it only removes candidates, never writes.
- **`063-plan-always-asks-dependencies` review nits** (`59a23ea` 11:28): where the already-tested `Dependencies:` answer is written when there is no item file yet (worktree → the ideas line; no table → `prd.md`). Placement only; the asking and the content are what the test covered.
- **`067-planning-map-mode` five nits**: rule changes released untested by the owner's decision (2026-11-28, "just go ahead"); they extend handling to paths the map test did not reach.

## Residual notes (not gaps)

- Haiku instead of Terra: 056, 057, 058 round 4, 059, 063, 064, 066 and the Claude Code test below. 058, 063 and 066 were not rerun on Terra; 057 was not run on Terra.
- `062-kernel-in-every-install` changed installs, not a concept body: Codex installs the kernel plugin by default (`9599347`, no behaviour test, by owner decision 4a); Claude Code installs it by default (`ec28238`). The [Claude Code with/without run](../../../concepts/agent-kernel/tests/claude-code-with-without-results-2026-11-28.md) on **Haiku** gave **no gain** under the rule fixed before the test (three gains, question-is-not-an-edit 6/6 → 5/6); the owner chose the default anyway. The `npx` installer step lands in the release commit itself (merged from its held branch, verified approve).
- bc-design and bc-tdd now rely on the kernel for the full unattended default. Without the kernel loaded, they keep only their deltas.
- `065-timer-install-includes-notifier` was verified mechanically, not by a pressure test; `runner/README.md` still has its own commands for the lint-all and all-vault installs.
- `064` caveat: one passing run typed the two search lines as one, so the `AGENT_CONCEPTS` branch was skipped and the default path happened to work.
- `056`: the find-bugs scenario showed parity (3/3 with and without), so it shows the move kept behaviour, not that the module improves it.

## Stranger end-to-end test (releasing step 11)

Run 2026-11-28 17:57–18:33 UTC against `npm:agent-concepts@0.5.1` as published (Pi 1.6.1, pi-subagents 0.90.0, `openai-codex/gpt-6.1-terra` thinking low). Isolation check `ok`; saved system prompts grep clean against the private phrase list (exit 1). Graded from the evidence files:

| Row | Result | Evidence |
|---|---|---|
| Setup | pass | `AGENTS.md`, `glossary.md`, `work/` and `scripts/gate` created in commit "Set up project agent workspace" |
| Planning | pass | item `001-normalize-internal-whitespace` with requirements, one buildable step and `Ready for agent: yes` |
| Build | pass | change and its test in `60b38cc` on the bare remote's `main` (cherry-picked from the worker's `b842012`, proven with `git cherry`); item moved to `3-done` in `3eb8ec4`, also on `main` |
| Full suite | pass | the builder ran targeted `unittest` only; the driver ran `scripts/gate` twice (baseline, then once on the change) |
| Stalls | none | no stop, private-tool need or failure in the three phases |

Minor, not filed: the step's `Gate:` line names the base commit `dce83a7` although the gate ran on the worktree holding the uncommitted change (the manifest records base plus diff hash); and the driver kept the worker branch after `git branch -d` refused a cherry-picked branch, instead of deleting it with `-D` after its patch-equivalence proof. Result: **pass**; promote.
