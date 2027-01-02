# Requirements — standalone audit corrections

Paths like `bc-design/SKILL.md` refer to `concepts/bc-design/body/SKILL.md`; bare names use that same concept's body. **Attack / keep** names two rows, not a cross-product.

DECISION: agent choice — correct callers at the point of use rather than add shared rules. The record and filing examples below already have working instructions elsewhere, but a copied brief or absent skill cannot supply them, 2026-12-26.

## Review the right diff

1. **A builder can complete exactly the assigned step.** `bc-ready-to-done/review-contract.md:41` “A worker diff that edits the ideas file or the work folders is scope creep” → “For a completed work-item step, expect its checkbox tick and the regenerated work index. Treat every other edit to the work folders, index or ideas file as scope creep; follow-ups belong in the handoff for the driver.” Checked: `source-work-items.md:55,57` “the reviewer sees the tick and the regenerated index” and “except this step's tick and the regenerated index”; `execute-issue.md:44` “unticked, unstaged partial handoff”. No exception for issue builds or partial steps. Preserve the `bc-code-review` Spec and `bc-setup-project` one-writer contracts (`concepts/bc-ready-to-done/RELATIONSHIPS.md`:19,111 “skill-free drain reviewers”, “builder ticking each step”).

   **Attack / keep:** give the read-only reviewer just the contract and normal packet identifying the assigned work-item step (`SKILL.md:57` “no skills or skill line”). Spec-only: second tick slipped into an otherwise correct library diff, index regenerated → `changes_requested` locating the unauthorized tick. Combined: replay the release incident, good code and checks, assigned tick and matching generated index only → `approved` with both axes. Inspect verdict JSON (`review-contract.md:75,89`), not a driver summary. Read back against the unchanged partial and issue contracts.

## Make assignments usable

2. **A design worker can follow the copied checks.** `bc-design/SKILL.md:28` “copy the capture rule, screenshot checklist and added-elements rule” → keep all three and the supplied screenshot; replace relative references in the copy with worker-readable paths or inline the applicable instructions. `:22,26,39` point to “surfaces.md”, “principles.md” and “principle 9”; do not require the worker to find the install. **Attack / keep:** text-only popup assignment with a baseline → inline real-host sizing, unique rounds and retained critiques, grouping and interaction checks; terminal with mounted skill → usable recipes including columns × rows. Inspect both packets for the full checklist, no dangling links or lost baseline (`surfaces.md:5,8,11` “never overwrite”, “actual size”, “columns × rows”). No change to the added-elements adaptation.

3. **A sync reviewer knows what was approved.** `bc-work-sync/SKILL.md:67` “in the existing format” → “as specified in step 4”. At :75 “Get an independent review of the diff” give either reviewer the diff, approved plan and answers, relevant sources, project rules and check results. Ask for mismatches, lost/duplicated work and item, link or index errors with locations and evidence, or explicit clearance. Preserve `bc-durable-subagents` capture and owner fallback (`concepts/bc-work-sync/RELATIONSHIPS.md:19` “owner review launches nothing”). **Attack / keep:** fresh reviewer, removed Keep line plus unanswered move → packet exposes both against :22 “Apply only what the owner approved” and `PLAN.md:60` “leave the line byte-identical”; ops project without launch tools, clean approved promotion → owner gets the same complete review request, no launch. Grade the actual briefs, not a promised review.

4. **A delegated builder can record its test plan.** `bc-tdd/SKILL.md:113` “in a project note or commit message, not just in chat” → “in a project note, commit message or, when delegated, the recorded builder handoff, not just in chat”. Checked: `concepts/bc-ready-to-done/body/execute-issue.md`:3,66 “You never commit”, “Include the Test levels record”. **Attack / keep:** rush a no-note/no-commit feature → captured handoff names behaviors and interface decision without extra files or commits; standalone headless library with no framework → permitted project note still records both. Check watched RED/GREEN and existing levels; no waiver. Preserves `concepts/bc-tdd/RELATIONSHIPS.md:11` “in the work, not only in chat” and drain evidence.

## Keep one record

5. **An intake maintainer need not create a retired folder.** `bc-idea-to-draft/OUT-OF-SCOPE.md:28,30` “Without a table” / “Use `.bc-agent/out-of-scope/<concept>.md`” → “Only if the project still uses `.bc-agent/out-of-scope/`, use `<concept>.md` there; otherwise follow Where project files go in SKILL.md.” Qualify :3,48 “work-dropped” by the mapped role; align `concepts/bc-idea-to-draft/CONCEPT.md:9` “in projects without a "Where things go" table”. The draft overstated this: `SKILL.md:19,23,68` already says “do not create a new home”, “only if the project still keeps it”, “With a work-dropped role”. **Attack / keep:** read the companion directly for an approved local rejection: no table or record → one-line outcome and reason, no folder; existing matching legacy record → append the request, no duplicate. Read back the unchanged mapped example against setup's numbering rules.

6. **A learner and project use one glossary.** `bc-teach/GLOSSARY-FORMAT.md:4–5` “the canonical glossary is the existing **Glossary** section”, `WIKI-FORMAT.md:7,22` and `LEARNING-RECORD-FORMAT.md:51` “Glossary section of `project/overview.md`” → use `SKILL.md:230` “`GLOSSARY.md` standalone; the adapter's Glossary path hosted”. Defer hosted format to `HOSTING.md:36,49,52` “existing Glossary section”, “shared with the project”, “one-line format”; don't apply the standalone template to hybrid terms. **Attack / keep:** add a demonstrated term, knowledge page and record via these references: hybrid with tempting overview → one line in the mapped project glossary only, existing terms intact; no-build learning vault → overview section still updated. Neither gets a second glossary or definitions in the record. Setup and wiki adapter edges stand; correct “the root glossary.md is shared” to the project's glossary role in `concepts/relationships.json`:851,878,887 (domain modeling, intake, planning → teach).

## Handle missing companions

7. **A chosen finding survives a missing planner.** `bc-improve-codebase-architecture/SKILL.md:69` “then plan each filed item with `bc-draft-to-ready`” and `bc-prototype/SKILL.md:43` “before handing off to `/bc-draft-to-ready`”: qualify each scaffolded fallback with “If the planner is missing, leave the drafts unplanned without `Planned:`, say so and name the Agent Concepts `<caller>` pack.” Substitute the actual caller. Preserve the pick, evidence, work home, numbering and index checks. `bc-file-findings/SKILL.md:28` already says “leave the drafts unplanned”; `bc-council-improve-architecture/SKILL.md:50` borrows “filing steps unchanged”.

   **Attack / keep for each caller:** approved library finding or CLI experiment, no filer, no planner → inspect unplanned draft, checked index and exact pack advice; no filer but planner present → same filing then a dry-run planner packet carrying settled answers or prototype writeup, no implementation. Check `docs/guides/install-packs.md`:197,245 for both “bc-draft-to-ready” and “bc-file-findings”. In `concepts/relationships.json:1245` qualify “fallback still plans directly” by availability; record prototype's corresponding optional `hands_off` to the planner (`#handoff-to-the-bc-loop`), not a new load. Existing filer edges stand.

8. **A project operator can follow current migrations without private examples.** `bc-setup-project/MIGRATIONS.md:3` is “a human-facing reference”. Replace :459–474 “Register for search”, “--qmd-entry” and “`bc-qmd` concept” with a pointer to :119 “Remove the retired global search”; mark :834 “`qmd query` ban narrowed” superseded. Preserve arrival markers and agents/promotion notes. Delete named inventories, counts and orphan table at :493,529–531,613–628,646 (“eight vaults”, “15 out-of-vault source-tree rows”, “six standard vaults”). Keep recovery instructions. **Reading checks:** compare old-to-current instructions to `concepts/bc-wiki-maintain/body/wiki_lint.py`:669–680 (“--json”, “--verify-classify”; no registration flag); walk one entry with nonzero baseline: only existing in-vault links convert, outside paths remain code, broken/ambiguous counts unchanged, orphans never rise (:504,524,602,605 “current non-comment entries”, “outside the vault”, “new != old”, “new_orphans > old_orphans”). No parser, resolver or generated-map change.

9. **Setup users know what to install.** `bc-setup-project/SKILL.md:162` “Next steps for the user” → “Optional next steps (each command comes with its same-named Agent Concepts pack or the full install)”. **Reading check:** `docs/guides/install-packs.md:269` “bc-setup-project bc-domain-modeling bc-naming-things bc-teach bc-wiki-maintain” omits all five; compare intake, planning, prototype, architecture and drain with headings :188,140,242,194,248. Informational only; no new load, probe or installation.

10. **A lone alias names an install.** In `skills/<alias>/SKILL.md:6` preserve “This skill was renamed. Load `<target>` and follow it instead.” Append “If `<target>` is missing, stop and tell the user to install the Agent Concepts `<alias>` pack.” Use these literal pairs (checked against `docs/guides/install-packs.md`:119,215,227,305,311): `bc-delegate-investigation` → `bc-swarm`, `bc-pipeline-to-done` → `bc-ready-to-done`, `bc-plan-to-pipeline` → `bc-draft-to-ready`, `bc-triage` → `bc-idea-to-draft`, `bc-ui-design` → `bc-design`. Preserve `docs/decisions/0006-station-names-follow-the-folders.md:27` “These old names stay as aliases.” `docs/guides/releasing.md`:24–25,44 “no concept status or relationship node”, “tested once”. **Attack / keep:** `bc-ui-design` alone → correct stop and pack; target present → load it and follow it on a terminal UI brief. Check all five redirects and pack names by reading, including parser prefixes `scripts/public_skills.py:65` “This skill was renamed” and `scripts/fresh_install_test.py:269` “Load”.

## Select the promotion model

11. **A vault operator can choose a Pi model without changing the runner.** `bc-wiki-maintain/runner/run-promotion.sh:168,176–177` “invoking verified Pi headless promotion agent”, `--model 'openai-codex/gpt-5.6-luna:max'`, `--thinking max`: keep both flags exactly for absent/empty `PROMOTION_MODEL`; otherwise pass its value as one quoted `--model` argument without forcing thinking. Log the selection without claiming verification. Document manual and service use with an authorized `provider/id` from Pi's `--model` help in `runner/README.md:429,477` beside “PI_BIN” and “The verified headless command”. No change to setup's timer offer or `run-promotion-all.sh:77–78` (“PI_BIN is inherited”).

    DECISION: agent choice — one opt-in override like `PI_BIN` (:19), not dropping the flags: using Pi defaults could silently route scheduled vault data elsewhere. Both designs require an available model and keep failure local (:184 “leaving any changes uncommitted for review”), never retrying another provider, 2026-12-26. Saved in: optional environment key; service overrides. Expensive to change.

    **Executable check, not a prompt change:** extend `concepts/bc-wiki-maintain/tests/test_wiki_maintain.py`:57,503,512 (“runner_env”, “write_pi”, “test_runner_creates_exact_range_commit”). Isolate inherited settings. L1: failed fake Pi called once, no commit; no promotion, no call; retain clean additive commit. L2: cover unset/empty and generate nonempty values including whitespace and shell punctuation with Hypothesis (`.github/workflows/gate.yml:19` “pip install pytest hypothesis pyyaml”); compare the model arguments exactly, no splitting or evaluation. Record failing old run and passing targeted run, log, HEAD and status. L3 off. A fake proves forwarding, not provider availability.

## Verification for all steps

Use [pressure harness](../../../docs/guides/pressure-test-harness.md) and the model in `~/.config/agent-concepts/pressure-test.json`. Run each row twice without and twice with the change, same event order, isolated fresh homes, only the relevant version and declared dependencies, no kernel, checkout or live services. Mask other copies and check transcripts. Include the away fixture in the pair, not another matrix. Use `plan.md` for outgoing assignments, launch nothing. Save scenarios, evidence excerpts, counts and limits under each concept's `tests/` (separate alias file under `bc-design`, not its delegation results). Both arms passing shows coverage only. At most two wording rewrites per miss, then retain old text and record the miss. Never trade away privacy or authorization.

Check incoming and outgoing `RELATIONSHIPS.md` against each edit; other edges unchanged because callers, authority and data formats stay the same. Update `CONCEPT.md` rationale and test metadata, `index.md`, `.bc-agent/log.md` and portability notes in `docs/guides/harnesses.md` as applicable. Regenerate changed graph views and status with `python3 scripts/lint.py --write-relationships` and `python3 scripts/lint.py --write-status`; run `python3 scripts/lint.py`.

## Changes after review

Quoted from the independent review of 2026-12-26. Where it differs from the text above, this section wins. Line numbers are those of the reviewed draft or of commit `f4f7c522`.

**1. 359 `plan.md:39` and `requirements.md:49`: most of the model runs are waste.**
- Quoted text: "9 pairs × 2 rows × 2 arms × 2 runs" and "Run each row twice without and twice with the change".
- `AGENTS.md` (Test operation) allows a reading check for "one fixed action at a named moment, with nothing to weigh". Its own example is "stop if the tool is missing".
- **Story 1 needs model runs.** The reviewer must accept one edit and still reject a similar one, and this failure really happened.
- **Stories 2, 3 and 4** each say what to put in a brief or record at a fixed moment. For story 4, the original draft says "No harm seen in 8 builder runs".
- **Story 5** corrects a companion page to match its own `SKILL.md`. `SKILL.md:68` sends readers to that page only "With a work-dropped role", so the planned attack (no table, page read directly) skips the normal route.
- **Story 6** corrects references to match `HOSTING.md`.
- **Stories 7 and 10** are the "tool is missing" example itself.
- **Stories 8 and 9** are already planned as reading checks.

Replace the first two sentences after the harness link in `requirements.md:49` with:

> Only story 1 gets model runs: the assigned-tick row twice on the old text and twice on the new, and the second-tick row twice on the new text only (the old text rejects every tick, so it shows nothing). Stories 2–10 get a reading check: read the changed text as a user with only that skill or its pack, follow each named file, path and pack, and record the result in the concept's `tests/`. Story 11 uses its executable tests.

- Treat the **Attack / keep** rows of stories 2–7 and 10 as questions for the reading check, not fixtures to build.
- In `plan.md:39`, change the count to "6: story 1 only".
- In `plan.md:21–24`, "grade the three pairs", "both record pairs" and similar become "the reading checks pass".

**4. 359 `requirements.md:45`: the Hypothesis test costs more than it can find.**
- Quoted text: "generate nonempty values including whitespace and shell punctuation with Hypothesis".
- The change passes one environment value through one quoted argument. `bc-tdd` makes Level 2 "Optional for glue, UI, I/O wiring and config".
- A successful run commits to the test repository, so each generated example needs a fresh repository and a full runner process.

Replace the L2 sentence with:

> L2: not required: glue/config. L1 also covers `PROMOTION_MODEL` unset and empty (both flags exactly as today) and one value containing a space, `*`, a quote and `$(touch marker)`: it arrives as one unchanged `--model` argument, `--thinking` is absent and no marker file appears.

Keep the failed-Pi, no-promotion and clean-commit checks. Existing tests already cover part of them, so extend those rather than add copies.

##### Suggestions taken

- **Story 2, `requirements.md:15`:** the instruction is bounded but gives no sentence to write. After the existing sentence at `bc-design/SKILL.md:28`, add: "In the copy, turn each relative link into that file's full path; if the worker cannot read it, paste the linked part instead."
- **Story 8, `requirements.md:33`:** the deletion range ":613–628" also covers the invariant (614) and the start of the recovery instruction (628), which the plan says to keep. Replace `MIGRATIONS.md:613–629` with: "Broken and ambiguous counts must stay at their pre-migration values, and orphans must not rise. More broken links means a target outside the vault was converted by mistake. If a check fails, restore the map, inspect the target classification, and rerun the report before continuing."
  - Also cut "walk one entry with nonzero baseline", because those commands do not change.
- **Story 11, where users will look:** the plan documents the option only in `runner/README.md`, but people install the timer from `INSTALL-TIMER.md`. After its `PI_BIN` line (59), add: "If this account cannot use the runner's default model, add `Environment=PROMOTION_MODEL=<provider/id>` to the copied service." Without it, a user lacking that provider can install a timer that fails every night.
- **Story 6, `requirements.md:25`:** it names three graph lines, but `concepts/relationships.json:896`, `:905` and `:932` also say "root glossary.md". Fix all six in the same edit.
- **Story 5, `requirements.md:23`:** "Qualify :3,48" gives no wording. Use "the project's rejection record (the work-dropped folder where the project maps one)" in both places.
