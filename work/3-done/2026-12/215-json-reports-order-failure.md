# Report an ordering failure in the work data JSON

Why: when `work_index.py` cannot order the open items (an unknown or repeated name in `order.md`, a dependency cycle), `--json` gives every item `rank: null` and says nothing about why. The owner's dashboard now reads this JSON (dashboard item `022-read-work-data-json`) and can only guess that ordering failed; with no warning it cannot tell the owner what to fix, and a drag-reorder from that state would overwrite the owner's ranks.
Done when: `--json` adds a top-level `warnings` entry (path, message, severity) naming the ordering failure whenever open items get no rank, in the scaffold and project copies (byte-identical); tests cover a stale `order.md` name and a dependency cycle.
Stage: now
Blocked by: nothing
Kind: bug
Source: review of dashboard item 022, 2026-12-10
Planned: bc-plan-to-pipeline 2026-12-10
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5:medium

## Steps

- [x] **Say why ranks are null in the work data JSON.** Blocked by: nothing. In `concepts/bc-setup-project/body/work_index.py` (`open_work_data`, around lines 1312–1365) the ranking call catches `WorkIndexError` and read errors and silently leaves every open rank null. Capture that reason and add one top-level `warnings` entry (path such as `work/order.md` or the item at fault, message naming the cause, severity error) whenever open items exist but get no rank, in both history modes; JSON still prints and exits 0, `--check` behaviour is unchanged, no `format_version` change. Copy canon over `.bc-agent/scripts/work_index.py` (byte-identical tests already pin it). Document the entry in `concepts/bc-setup-project/body/work-data.md` and add a MIGRATIONS.md note for 0.15.0 (copy the script again). Tests in `concepts/bc-setup-project/tests/test_work_index_json.py`, watched failing first: unknown name in `order.md`, repeated name, a clean dependency cycle, missing ideas file; controls: valid ranks, no `order.md`, no open items, a check-only error with valid ranks. Extend the existing Hypothesis property: the warning appears exactly when open items exist and all ranks are null. Reading check of the doc, not a pressure test (deterministic output). Done when those tests pass and `cmp` shows the two copies identical. Out of scope: the ranking algorithm, `order.md` edits, dashboard display (dashboard item filed separately).

## Outcome

`work_index.py --json` (both copies byte-identical) adds one `severity: error` diagnostic when open work gets no ranks, naming the cause and the work-relative file, also with `--no-history`; ranking, `--check` and `format_version` unchanged. Unit tests in `test_work_index_json.py` (red before, green after). Dashboard display is dashboard item 026.

Full gate on `2155e959`: 1027 passed, 5 skipped (release 0.15.0 batch). Combined review: two rounds (`review-1` changes, `review-2` approve).

Rounds: 0 blocking reviews

Spent: 3h 46m active, 71.4M tokens, $24.59 (estimated; pi 13 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
