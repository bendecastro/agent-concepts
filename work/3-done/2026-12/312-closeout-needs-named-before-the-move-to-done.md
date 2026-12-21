# Name every closeout record before an item moves to done

Why: In a session in another project on 2026-12-20 a finished map was moved to done and reported closed; `work_index.py --check` then asked, one run at a time, for a `Base:` record, a `Review:`, a `Gate:` and finally an approving review. The item bounced between active and done twice and closed about 110 minutes late.
Done when: One `--check` run names every closeout record an item lacks and where each goes (an indented line in a step's Notes), including that the latest `Review:` must be an approval; and the map procedure tells the agent to run the closeout check, and start any review or gate it needs, before the map's move to done is committed.
Stage: next
Blocked by: nothing
Rounds: 3 blocking reviews, 0 replans
Kind: concept
Source: self-improve, private reflection report of 2026-12-20 (simplicity-map session) (proposal 1; the owner's pick, 2026-12-20)
Who else runs this: a project with no closeout policy file (the messages never show, the map clause is a no-op check); a docs-only project with `Base:` closeouts (the message must say where `Base:` goes).
Planned: bc-draft-to-ready 2026-12-20
Dependencies: none new
Planned by: claude-code · claude-opus-5-5
Built by: claude-code · claude-opus-5-5
Reviewed by: claude-code · claude-opus-5-5:high
Weight: one `--check` run that names every missing closeout record (prevents the repeated fix-and-rerun loop seen once, about 110 minutes lost) → change the message assembly inside the existing `closeout_errors` plus one sentence in `map-mode.md`; no new check, flag, script or pressure test
State model: none, the change alters only which messages `closeout_errors` returns for a given set of records in one read-only `--check` run; it adds no stored state, writer or file
Plan review: reviewer subagent (Claude Opus 5.5), approved 2026-12-20 (round 3, targeted fix check) after two rounds of changes
Settled:
- Owner, 2026-12-20: picked proposal 1 of the report.
- Owner triage, 2026-12-20: keep, at the size of a code fix plus one sentence.

## Evidence

- `concepts/bc-setup-project/body/work_index.py`: the "has no Review: range or Base: record" message names the line format but not its place; a header `Base:` line was tried twice before the parser (`step_records`, Notes only) was read. The "changes code paths … but has no Review: line" and "latest Review: line is not an approval" messages appear only after the earlier ones are fixed.
- `bc-draft-to-ready` `map-mode.md`, Slice procedure: ends at "move the map to work-done" with no closeout check before it.
- Tests (owner triage, 2026-12-20): the `--check` messages are code, covered by unit tests watched failing first. The map clause is one fixed action at a named moment (run the closeout check before the map moves to done), so it gets a reading check, not a pressure test.

## Requirements

Where the code stops early today (`concepts/bc-setup-project/body/work_index.py`, `closeout_errors`, about lines 2495–2587):

- Malformed records: `if malformed: return malformed` (line 2524).
- A `Review:` without a range: `return [f"{label}: \`Review: {review['text']}\` has no <base>..<commit> range; …"]` (line 2526).
- No range and no `Base:`: `return [f"{label} has no Review: range or Base: record to find its changes; write \`{review_form}\`, " f"or \`Base: <commit>\` for a docs-only item"]` (lines 2529–2530).

Only after a base resolves does it append `"… but has no Review: line; write \`{review_form}\`"` and `"… but has no Gate: line; {gate_hint}"` together (lines 2549–2552), and `"latest Review: line is not an approval"` only when a `Review:` exists (lines 2553–2556). `review_form` is `"Review: <approved | changes requested> by <reviewer> at <base>..<commit> <YYYY-MM-DD>"` (line 143), so the missing-`Review:` message never says the latest must be `approved`; only `gate_hint` says where the line goes ("on an indented line in the step's Notes", line 2519). Records are read only from step Notes (`step_records`, line 916, called from `parse_steps` with the Notes text, line 912), so a header `Base:` line is ignored.

The system SHALL:

1. In one `--check` run, name every closeout record an item lacks, including on each early-return path above: with no `Review:` range and no `Base:`, with a `Review:` that has no range, and with malformed records (naming records of other kinds that are missing outright, beside the malformed ones). On each of the three early-return paths, where changed paths are not computed, state a missing `Review:` or `Gate:` as required when the item changes code paths, and name `Base: <commit>` only as the docs-only alternative to a ranged `Review:`, never as a separate missing record.
2. Ask for a `Review:` in its approving form (`Review: approved by <reviewer> at <base>..<commit> <YYYY-MM-DD>`) and say the latest `Review:` must be an approval, both when the line is missing and when the record set is still incomplete.
3. Say in every missing-record message that the line goes on an indented line in a step's Notes, not the header, for `Review:`, `Gate:` and `Base:` alike.
4. Not ask again for a record the item already has in valid form (an item with a passing `Gate:` but no `Review:` gets no `Gate:` demand).
5. Leave unchanged: which items pass; the order of checks after a base resolves; the malformed-record message (`test_malformed_review_is_named_not_reported_missing` asserts a malformed `Review:` is not also reported as missing, `tests/test_work_index_closeout.py` line 840); `--json` output (closeout errors are raised only under `--check`, `work_index.py` lines 2715–2731).

And `concepts/bc-draft-to-ready/body/map-mode.md` § Slice, in the paragraph ending "Move a map item to work-done; for a change-folder map, the Outcome stays in `map.md`." (line 52), SHALL say, in one sentence at that move: stage the move with `git mv` and refresh the index, run the project's work-index check (`python3 .bc-agent/scripts/work_index.py --check`, where the project has it), add every closeout record it names to a step's Notes and start any review or gate it asks for, and commit the move only once the check passes.

Why the check runs with the move made, not before it: `closeouts()` (`work_index.py` lines 2348–2385) collects only items under `3-done/`, either in the working tree but not in `HEAD` ("Pending closeouts have neither a closeout commit nor a committed evidence blob", line 2351; `found = {name: Closeout(path, None, None) for name, path in now.items() if name not in committed}`, line 2366) or moved there in committed history. A map still in drafts or active is not checked, so a check run before the move names nothing, which is the incident's sequence. A pending closeout's steps are read from the working-tree file (`text = pending[path] = read_text(path)`, line 2633) and checked against `HEAD` (`closeout_errors(..., commit or head, ...)`, line 2638). Making the move does not trigger the uncommitted-changes error: that error lists only `code(...)` paths (lines 2510–2511), and `code` drops paths under the work prefix and other `.md` files outside the tested-markdown lists (`not (p.startswith(prefix) or p.endswith(".md"))`, line 2504), so the moved item and `work/README.md` never count.

Agent judgment (2026-12-20, owner away):

- **Fix every early return, not only the no-base one.** Evidence: the Done when line says "names every closeout record an item lacks"; the three early returns above each hide later demands. Keeping the existing message prefixes ("has no Review: range or Base: record", "has no <base>..<commit> range", "malformed") is required so the current regex assertions (`assertRejects(r"…has no Review: range")`, test file lines 950 and 805–840) still match without edits.
- **Conditional wording instead of a fallback base.** With no base, `git.changed(base, final)` (line 2539) cannot run, so the check cannot know whether code changed. Guessing a base (for example the item's activation commit) would change which items pass, which the owner's triage ("a code fix") did not ask for. The message states the demands conditionally instead.
- **Level 2 by an exhaustive table, no new dependency.** The rule ("one run names every missing record") has a small finite domain, so an exhaustive table over record combinations is adequate Level 2 evidence (bc-tdd § Test levels). Hypothesis is already imported by the test file (line 17), so nothing new is needed either way.
- **Copy refresh.** `.bc-agent/scripts/work_index.py` is a byte-identical copy of the canonical file today (`cmp` reports no difference); `concepts/bc-setup-project/CONCEPT.md` line 70 names the refresh: `cp "$AGENT_CONCEPTS/concepts/bc-setup-project/body/work_index.py" .bc-agent/scripts/`.
- **The map sentence names the script path, not a skill.** `work_index.py` is the project's script under the existing `bc-draft-to-ready` → `bc-setup-project` `depends_on_contract` edge, so no new `loads` edge is needed; only that edge's reason gains the map closeout check.

Test seams: the public entry point `main(["--check", <work>])` through the existing `TestCloseoutEvidence` fixture (`concepts/bc-setup-project/tests/test_work_index_closeout.py`: `open_item`, `code`, `close`, `assertRejects`, `assertPasses`), with a real temporary Git history; no internal patching.

## Steps

- [x] **Name every missing closeout record in one run.** Blocked by: nothing. Edit `closeout_errors` in `concepts/bc-setup-project/body/work_index.py` to meet requirements 1–5, test first in `concepts/bc-setup-project/tests/test_work_index_closeout.py`:
  - L1: one test per early-return path (no range and no `Base:`; `Review:` without a range and no `Gate:`; malformed `Review:` and no `Gate:`) asserting that one run names every missing record and the step's Notes as its place; one test with `Base:` only in the item header, the header copied from a real item in this repository's `work/` with a `Base: <commit>` line added (bc-tdd: a sample copied from a real project file), asserting the message says the record belongs in a step's Notes; one test with a docs-only item (no code paths changed) that has `Base:` in its Notes, a malformed `Gate:` line and no `Review:`, asserting the run names the malformed `Gate:` and gives only a conditional `Review:` demand (required when the item changes code paths), never an unconditional one.
  - L2: an exhaustive table (subTests) over an item that changes code paths: `Review:` ∈ {absent, approved with range, changes requested with range, approved without range} × `Gate:` ∈ {absent, passing} × `Base:` ∈ {absent, in Notes}. Invariant: a single `--check` run names each of {ranged `Review:`, approval, passing `Gate:`} the case lacks and no record the case has; on the early-return rows (no range and no `Base:`, `Review:` without a range) a conditional demand ("required when the item changes code paths") counts as naming the record; the fully recorded case passes.
  - Watch every new test fail on the unchanged code for the reason it names (missing demands not named), with `confirm-red.py` or by running before the edit; record both runs in the step's Notes or the change report with the Test levels block (L3: no risk class touched).
  - Refresh the project copy: `cp concepts/bc-setup-project/body/work_index.py .bc-agent/scripts/` and confirm `cmp` reports no difference.
  - Records: a design-decision bullet in `concepts/bc-setup-project/CONCEPT.md` naming item 312, the private reflection report of 2026-12-20 as provenance, and the incoming-edge disposition (consumers that run `--check` read its exit status and human messages; `--json` consumers are unaffected); a dated note in its `test_status` comment and `tested:` date for the unit tests; `python3 scripts/lint.py --write-status`; one `CHANGELOG.md` `[Unreleased]` `### Changed` line.
  Done when the new tests fail on the old code and pass on the new, the whole of `test_work_index_closeout.py` passes, the project copy matches, and `python3 scripts/lint.py` passes.
  Out of scope: changing which items pass or the order of checks after a base resolves; a fallback base; new flags or `--json` fields; `MIGRATIONS.md` (the documented record formats are unchanged); other messages of `work_index.py`.
  Notes:
  Red then green: `pytest -q concepts/bc-setup-project/tests/test_work_index_closeout.py -k <new tests>` through `concepts/bc-tdd/body/scripts/confirm-red.py` on the unchanged code at 4a29b42b failed 5 of 5 Level 1 tests (`test_one_run_names_every_record_without_a_base`, `test_one_run_names_every_record_when_review_has_no_range`, `test_one_run_names_a_missing_gate_beside_a_malformed_review`, `test_header_base_is_sent_to_a_steps_notes`, `test_docs_only_item_with_a_malformed_gate_gets_only_a_conditional_review_demand`) and 8 of the 16 Level 2 table cases (the 8 the old messages already covered passed); with the change the whole file passes (88 passed, 103 subtests). Review round 1 added `assertNotIn("has no Review: line", …)` to two malformed-`Review:` tests, watched failing against a one-line mutation that reports a malformed review as missing.
  Review: changes requested by reviewer at 4a29b42b..18186c72 2026-12-20
  Review: approved by re-reviewer at 4a29b42b..18186c72 2026-12-21
- [x] **Run the closeout check before a map moves to done.** Blocked by: Name every missing closeout record in one run. Add the one sentence of the requirements, with its why (a map moved to done before its records were complete bounced between active and done twice), to `concepts/bc-draft-to-ready/body/map-mode.md` § Slice, at "Move a map item to work-done". Update the reason of the `bc-draft-to-ready` → `bc-setup-project` `depends_on_contract` edge in `concepts/relationships.json` to name the map closeout check, then `python3 scripts/lint.py --write-relationships`. Account for the other edges in `concepts/bc-draft-to-ready/RELATIONSHIPS.md`: of its 18 incoming edges (from `bc-audit-performance`, `bc-audit-tests-and-ci`, `bc-code-review` ×2, `bc-continue-work-sequence`, `bc-council-challenge-plan`, `bc-file-findings`, `bc-find-bugs`, `bc-grilling`, `bc-improve-codebase-architecture`, `bc-ready-to-done` ×5, `bc-setup-project`, `bc-tdd`, `bc-work-sync`), only two touch map mode, `bc-audit-tests-and-ci` (hands linked decisions to map mode) and `bc-setup-project` (sends `Kind: map` items to map mode); neither consumes the map's move to work-done, and the rest concern ordinary plans, plan checks, `Dependencies:` lines or handoffs into planning. Recheck that boundary against the regenerated view and record it in the CONCEPT.md bullet. Records: a design-decision bullet in `concepts/bc-draft-to-ready/CONCEPT.md` naming item 312 and its provenance; a dated reading-check note in its `test_status` comment (one fixed action at a named moment, the owner's triage choice of 2026-12-20) and `tested:` date; `python3 scripts/lint.py --write-status`; one `.bc-agent/log.md` entry (`## [<date>] implement | …`) for the item, written with whichever step lands last.
  Done when the sentence is in § Slice at the move, a reading check is recorded against three cases (no closeout policy: the check passes and the move is committed; docs-only `Base:` closeout: the sentence sends the agent to the check's message, which tells where `Base:` goes; run before the move, the check names nothing for the map, which is why the sentence runs it with the move made), and `python3 scripts/lint.py` passes.
  Out of scope: a pressure test; closeout guidance for non-map items (the Finish an item row of `.bc-agent/AGENTS.md` and `bc-ready-to-done` own that); change-folder maps, which do not move to work-done.
  Notes:
  Review: changes requested by reviewer at 4a29b42b..18186c72 2026-12-20
  Review: approved by re-reviewer at 4a29b42b..18186c72 2026-12-21
  Gate: pass scripts/gate at cfb66bf0 2026-12-21
  The landed sentence starts the review or gate before adding records (a record can only be written once it exists); requirement wording above lists them in the other order.

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Local full gate (about 7 min) | 1 | One run on the integrated tree, run by the integrating session | Shared with `313-land-each-worktree-branch-on-its-own` | The independent review of the combined diff |

## Notes

- May land in one batch with `313-land-each-worktree-branch-on-its-own` (owner triage, 2026-12-20): one full gate and one review of the combined diff; each item keeps its own steps and checks.
- Targeted checks while building: `python3 -m pytest -q concepts/bc-setup-project/tests/test_work_index_closeout.py` (or the machine's guarded pytest runner), `python3 scripts/lint.py`, and `python3 .bc-agent/scripts/work_index.py --check`. Searched for the message texts across the repository: only `work_index.py`, its project copy and `test_work_index_closeout.py` assert them.
- Residual, not in this item: a docs-only closeout's `Base:` covers every later commit's code (`changed = code(git.changed(base, final))`, line 2539), so a long-lived map can be asked to review and gate other items' code. Filed as a line in `work/0-ideas.md` for the owner to decide how a map should pick its `Base:`.
- Rounds (2026-12-21): the three blocking reviews are two plan checks (2026-12-20, both corrected in place) and one review of the built change (one missing test assertion).

## Outcome

The work index check now names every missing closeout record in one pass (review and gate together, and for a step's Notes rather than the item header), and `bc-draft-to-ready` map mode tells the agent to run the check before the move to done and add each record it names. Six new tests cover the combined messages.

Remaining: two minor review notes not applied (the reading-check quote lacks ", not the item header"; the requirement text lists record and review order the other way).

Spent: 4h 21m active, 76.5M tokens, cost unknown (estimated; pi 0 sessions, claude-code 18 sessions without cost, codex 0 sessions; other tools not counted)
