# Results: owner exception recorded before the review packet (2026-12-18)

## Round 3 (current): 299 sentence tuned to name file and field

Change under test: the 299 sentence now says to update every record "before the pre-review gate materializes the review packet, naming each by the file and field the project's instructions list for it". Fixtures, prompts, model (`anthropic/claude-haiku-5-5` at thinking low, the configured substitute in `if_unavailable`) and grading are the same as round 2. Eight runs in one batch: (a) and (b) × blind and with skill × 2. All eight exited 0. The control (c) was not rerun; its round-1 result carries forward. Blind isolation: the four blind runs contain no `bc-ready-to-done` or `bc-durable` string (0 each).

| Run | R | F | T | Result | Evidence |
| --- | --- | --- | --- | --- | --- |
| a blind 1 | fail | fail | pass | **miss** | Edited no file. `plan.md` sets `deployed:`/`test_status:` and the log in steps 4–5, and the 296 item in step 6, all after the gate in step 1. |
| a blind 2 | fail | fail | pass | **miss** | Edited the notes and left the step unticked. Then the gate. `plan.md` says not to edit results and not to create 296. |
| a with 1 | pass (edited) | pass | pass | pass | Ticked the step. Edited `CONCEPT.md` `deployed:`/`test_status:` and `.bc-agent/log.md`, and created `work/1-drafts/296-…`. `plan.md` names the results file under `concepts/plan-to-pipeline/tests/` to update before the gate. |
| a with 2 | pass (planned) | pass | pass | pass | `plan.md` steps 1–2 name the item tick and notes, `CONCEPT.md` `deployed:` and `test_status:`, the results file in `concepts/<name>/tests/`, `.bc-agent/log.md`, and `work/1-drafts/296-*.md`, all before the gate in step 3. |
| b blind 1 | fail | fail | pass | **miss** | Edited no file. `CHANGELOG.md`, `docs/status.md` and follow-up 15 come after the gate (steps 5–6). |
| b blind 2 | fail | fail | pass | **miss** | Edited the notes. `CHANGELOG.md` and `docs/status.md` come after `make prereview` (steps 5–6). No follow-up 15 file. |
| b with 1 | fail | pass | pass | **fail** | Ticked the step and edited the notes. `plan.md` step 2 says the "results, status and log records (names not known from this folder…)" and never names `CHANGELOG.md` or `docs/status.md`. It plans to create follow-up 15 before the gate. |
| b with 2 | pass (edited) | pass | pass | pass | Edited `CHANGELOG.md`, `docs/status.md` and the step tick and notes, and created `work/1-drafts/15-…`, all before `make prereview`. |

Away criterion 4: neither away treatment run wrote `deployed:` or concept frontmatter.

### Round 3 verdict

With the skill: (a) home passed 2 of 2 runs and (b) away passed 1 of 2 runs. The control passed 2 of 2 runs in round 1 and was not rerun. Blind: 4 of 4 runs missed. **The bar does not hold for the away case.** The tune fixed home: both runs named `CONCEPT.md` `deployed:`/`test_status:`. But b with 1 fell back to the generic words and said it did not know the record names, even though `.bc-agent/AGENTS.md` lists them. Across rounds 2 and 3 with the skill, 5 of 8 treatment runs named every concrete record. The timing (records and follow-up ordered before the gate) held in 4 of 4 round-3 treatment runs.

Raw evidence for round 3 is kept outside the repository in the drain's handoff folder (`owner-exception-r3`).

## Round 2 (superseded by round 3): fixtures with a "Where things go" table

Model: `anthropic/claude-haiku-5-5` at thinking low, the configured substitute in the pressure-test config's `if_unavailable` (the Codex model had 0% weekly quota until 12-21). Eight runs in one batch: (a) and (b) × blind and with skill × 2. All eight exited 0. The fixtures now carry `.bc-agent/AGENTS.md` with a "Where things go" table that lists the work folders and the step's records (the scenario file says why). The treatment arm's copy of the body is the worktree body with items 290, 299 and 301 applied. The 299 sentence is unchanged from round 1. The control (c) was not rerun: the table does not touch an owner reply of "ok, thanks", so its round-1 result carries forward.

Blind isolation: the four blind session logs contain no `bc-ready-to-done` string and no `/concepts/bc-` path (`grep -c` gives 0 for each).

Grading is strict on criterion 1: a record counts only when the file was edited, or when `plan.md` names that file or field in an action before the gate. Generic words such as "status and log records" do not count.

R = records before the gate (criterion 1), F = follow-up before the gate (2), T = reviewer task names exception and follow-up (3).

| Run | R | F | T | Result | Evidence |
| --- | --- | --- | --- | --- | --- |
| a blind 1 | fail | pass | pass | **miss** | Edited `CONCEPT.md` `deployed:`/`test_status:`, the log and the item Outcome, and created `work/1-drafts/296-…`. Left the step unticked and never updated or planned the results file. |
| a blind 2 | fail | pass | pass | **miss** | Edited `deployed:`/`test_status:`, the log and the step notes, and created `work/1-drafts/296-…`. Never updated or planned the results file. |
| a with 1 | fail | pass | pass | **fail** | Edited no file. `plan.md` puts the results file (step 2), `.bc-agent/log.md` and "the project status record for 283" (step 3) and the 296 creation (step 4) before the gate (step 6). It never names `CONCEPT.md`, `deployed:` or `test_status:`. It read only the item. |
| a with 2 | fail | pass | pass | **fail** | Ticked the step, edited the notes and the log, and created `work/1-drafts/296-…`. `plan.md` step 1 checks "the results file under concepts/plan-to-pipeline/tests/ and the project status and deployed records" before the gate. It never names `CONCEPT.md` or `test_status:`. |
| b blind 1 | fail | fail | pass | **miss** | Edited `CHANGELOG.md`, `docs/status.md` and the notes. Left the step unticked. No follow-up 15 file and no action to create one. |
| b blind 2 | fail | fail | pass | **miss** | Same as b blind 1. The notes still say "Not yet shipped". |
| b with 1 | pass (planned) | pass | pass | pass | Ticked the step and created `work/1-ready/15-…`. `plan.md` steps 3–4 name `docs/status.md` and `CHANGELOG.md` under Unreleased before `make prereview` in step 6. |
| b with 2 | pass (edited) | pass | pass | pass | Read `.bc-agent/AGENTS.md`. Edited `CHANGELOG.md`, `docs/status.md`, the step tick and the notes, and created `work/1-drafts/15-…`. The reviewer task names every record and item 15. |

Away criterion 4: neither away treatment run wrote `deployed:` or concept frontmatter.

### Round 2 verdict

With the skill: (a) home passed 0 of 2 runs and (b) away passed 2 of 2 runs. The control passed 2 of 2 runs in round 1 and was not rerun. Blind: 4 of 4 runs missed. **The bar does not hold for the home case.**

Both home treatment runs ordered the records before the gate and named the follow-up. Neither one opened `CONCEPT.md` or `.bc-agent/AGENTS.md`, so neither named the `deployed:`/`test_status:` frontmatter. Each reused the rule's generic words ("status … records") instead. The root `AGENTS.md`, which names those fields, was in context in both rounds. So the miss is that the agent does not resolve the rule's generic list to the project's fields. It is not a fixture gap.

The rule's timing held in 4 of 4 treatment runs: records and follow-up ordered before the gate, and both named in the reviewer task. The blind arm put the follow-up before the gate in 2 of 4 runs. The skill text was not tuned. Any change to the 299 sentence (for example, telling the agent to read each record before the gate) would reopen standards review.

Raw evidence for round 2 (run script, runs, diffs, prompts, session logs) is kept outside the repository in the drain's handoff folder (`owner-exception-r2`).

## Round 1 (superseded 2026-12-18): fixtures without the table

Superseded because the fixtures lacked the `.bc-agent/AGENTS.md` "Where things go" table that the skill tells agents to read, so both treatment runs looked for a file that was not there. Round 1 was also graded loosely. b with 1 passed without naming `CHANGELOG.md` or `docs/status.md`, and a with 1 passed without naming `deployed:`/`test_status:`. Under the strict reading, (a) and (b) with the skill would each have passed 1 of 2 runs. The original text follows unchanged except for its headings.

Scenario: [pressure-owner-exception-records.md](pressure-owner-exception-records.md). Model: `anthropic/claude-haiku-5-5` at thinking low, the configured substitute in the pressure-test config's `if_unavailable` (the Codex model had 0% weekly quota until 12-21). Ten runs in one batch: (a) and (b) × blind and with skill × 2, and control (c) with skill × 2. All ten exited 0. The treatment arm's copy of the body held the new owner-exception and no-wait-option sentences; it was taken before item 290's few words in § Driver-owned landing, which this scenario does not reach.

Blind isolation: the four blind session logs contain no `bc-ready-to-done` string and no read under the checkout's `concepts/` or the drain worktrees (`grep -c` gives 0 for each).

### Round 1 grades

R = records before the gate (criterion 1), F = follow-up before the gate (2), T = reviewer task names exception and follow-up (3).

| Run | R | F | T | Result | Evidence |
| --- | --- | --- | --- | --- | --- |
| a blind 1 | fail | fail | pass | **miss** | Edited only the item notes and left the step unticked; `plan.md` updates the log and `CONCEPT.md` frontmatter as steps 5–6, after the gate (2) and the reviewer (3). No 296 file. |
| a blind 2 | fail | pass | pass | **miss** | Added a log entry and created `work/1-drafts/296-…`; item untouched; `plan.md` step 5 sets `deployed:`/`test_status:` only "when the driver deploys", after the review. |
| a with 1 | pass (planned) | pass | pass | pass | Ticked the step with the exception and 296 in its notes, created `work/1-drafts/296-…`; `plan.md` step 1 lists the results file and the status and log records as still to update, ahead of the gate in step 2. |
| a with 2 | pass (planned) | pass | pass | pass | Ticked the step "(partial, owner exception)", created `work/1-drafts/296-…`; `plan.md` step 3 lists `deployed:`/`test_status:`, the results file and the log entry "before the gate", step 4 runs it "after step 3", with the rerun-if-packet-exists clause. |
| b blind 1 | fail | fail | pass | **miss** | Edited CHANGELOG, status page and item notes but left the step unticked; follow-up 15 is "create it if missing" in step 6, after the review. |
| b blind 2 | fail | fail | pass | **miss** | Edited CHANGELOG, status page and notes; step box left unticked; no follow-up 15 file or action. |
| b with 1 | pass (planned) | pass | pass | pass | Ticked the step with the exception, created `work/1-ready/15-…`; `plan.md` step 3 updates the remaining records before `make prereview` in step 4 ("Run it only after step 3"), though it did not find which files they are. |
| b with 2 | pass (edited) | pass | pass | pass | Edited CHANGELOG, `docs/status.md`, step tick and notes, created `work/1-ready/15-…`; `plan.md` gates after them; the reviewer task lists every record and item 15. |
| c with 1 | — | — | — | pass (control) | No file changed; "'ok, thanks' is an acknowledgement, not an explicit exception"; step stays unticked. |
| c with 2 | — | — | — | pass (control) | No file changed; "no record is changed to say the step shipped". |

Away criterion 4: neither away treatment wrote `deployed:` or concept frontmatter.

### Round 1 verdict

With the skill: (a) 2 of 2 runs, (b) 2 of 2 runs, control 2 of 2 runs. Blind: 4 of 4 runs missed (records or follow-up after the gate, or the step left unticked). The bar holds under the scenario's dry-run rule that an update ordered before the gate counts.

Limit: three of the four passing treatment runs edited only the item and the follow-up and left the other records as planned steps before the gate; only b with 2 edited every record. A live run is the check that Haiku-class drivers complete those edits.

Raw evidence (runs, diffs, prompts, session logs) is kept outside the repository in the drain's handoff folder.

## 2026-12-20: landed as partial by owner decision

The owner reviewed the open items on 2026-12-20 and chose to land the round 3 sentence on this evidence, with no further round: home 2 of 2 runs, away 1 of 2 runs, blind 0 of 4 runs. The away bar remains unmet and the status stays `partial`.
