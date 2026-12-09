# Reading check: place work items with `work_index.py --place` (2026-12-09)

Item: `140-work-index-places-new-items`. Compared the changed clauses against `6404b644` and read the final wording with each trigger in context. AGENTS.md § Test allows a reading check for a one-sentence mechanical rule: one fixed action at a named moment, with nothing to weigh. The placement command replaces the manual placement action; surrounding filing decisions are unchanged. This supersedes the [2026-12-07 ready-line reading check](../../bc-plan-to-pipeline/tests/reading-check-ready-replaces-order-line-2026-12-07.md). No model pressure run was performed.

## Filing and refusal (`bc-file-findings`, step 2)

- Old: “Place each new item in `work/order.md` where the project's work-item rules say, and run `.bc-agent/scripts/work_index.py --check` until it passes.”
- New: “Run `python3 .bc-agent/scripts/work_index.py --place`. If `--place` refuses, stop and ask the owner, quoting its error. Regenerate the table with the same command without flags, then run it with `--check`. Commit only after `--check` passes.”
- **PASS — placement refusal.** If `--place` fails, stop and ask with the error; do not retry, repair by hand, or reach the commit step.
- **PASS — final check gates the commit.** If placement succeeds but `--check` fails independently (for example, on an archived item with no Outcome), do not commit. If the check passes, proceed to the commit in step 3 and the existing planning handoff in step 4.

## Filing fallbacks (each skill's “Else:”)

- `bc-council-audit-security`, `bc-find-bugs`, `bc-improve-codebase-architecture`: old “each placed in `work/order.md`, then `work_index.py --check`”; new “then `work_index.py --place`, `work_index.py` to regenerate the table, and `work_index.py --check`”.
- `bc-prototype`: old “place it in `work/order.md` and run `work_index.py --check`”; new “run `work_index.py --place` followed by `work_index.py` to regenerate the table and `work_index.py --check`”.
- `bc-self-improve`: old “place it in `work/order.md` and run `work_index.py --check`”; new “run `work_index.py --place`, regenerate the table with `work_index.py`, and run `work_index.py --check`”.
- **PASS for all five.** Each fallback replaces hand placement with a fixed command at the same moment (after numbering the filed items), followed by regeneration and verification. None changes who picks findings, what gets filed, or when planning follows.

## Filing and promotion (`bc-work-sync`)

- `SKILL.md`, steps 1–2: old “and place the item in `work/order.md` where `work_index.py --check` says” and “Run `python3 .bc-agent/scripts/work_index.py`, then `python3 .bc-agent/scripts/work_index.py --check` and the project's own lint.” New step 1 drops the hand placement clause; step 2 says “Run `python3 .bc-agent/scripts/work_index.py --place` for the new items, regenerate with `python3 .bc-agent/scripts/work_index.py`, then run `python3 .bc-agent/scripts/work_index.py --check` and the project's own lint.”
- `PLAN.md`, Promote: old “Place the item in `work/order.md` where `work_index.py --check` says.” New “Place it with the other new items using `work_index.py --place`.”
- **PASS for both.** Once approved items are written, step 2 gives the exact placement command before the existing regeneration and checks. The plan routes promotions through the same command without adding a separate hand edit or changing the approval and promotion rules.

## Starter items (`bc-setup-project`, step 6)

- Old: “Write the item files first; run `python3 .bc-agent/scripts/work_index.py --check` before placing their names where it says, never reordering existing entries. Regenerate the index and check again.”
- New: “Write the item files first; run `python3 .bc-agent/scripts/work_index.py --place` to place their names without reordering existing entries. Regenerate the index and check.”
- **PASS for the changed sentence.** After writing the accepted items, run the named command instead of hand placement. The surrounding pressure-tested gate (file only accepted items, never start work during setup) is unchanged. [Starter-items grading key item 2](pressure-starter-items.md#grading-key-outside-the-fixture) now checks `--place` and no manual order-file edit; it was not rerun.

## New and newly ready items (`bc-plan-to-pipeline` and scaffold Work items)

- `bc-plan-to-pipeline`: old “Place a new or newly readied item in `work/order.md` where `python3 .bc-agent/scripts/work_index.py --check` says” and “remove its old `needs plan` line first, then run `--check` and insert the line where it says, moving no other line”. New “Run `python3 .bc-agent/scripts/work_index.py --place` for a new or newly readied item” and “remove its old `needs plan` line before running `--place`”.
- `scaffold.py`: old “run `work_index.py --check` before touching `order.md`, and add or move the line exactly where it says” and “remove its old `needs plan` line first, then run `--check` and insert the line where it says, moving no other line”. New “then run `python3 .bc-agent/scripts/work_index.py --place`” and “remove its old `needs plan` line first, then run `--place`”. The repository's own `.bc-agent/AGENTS.md` has the same placement rule as the scaffold.
- **PASS for both.** After creating or updating the item, use the named placement command. When adding readiness to an already listed item, remove the old line first; the rule leaves no choice over whether to remove it or where to reinsert it. Planning inputs, item metadata, and the downstream ready-work pickup contract are unchanged.

## Scaffold's no-hand-edit warning (`bc-setup-project` Work items)

- Old: “Why: once a line is listed in its tier, `--check` can no longer tell that a new item jumped ahead of one the owner placed.” The original `--place` change dropped this Why.
- New: “Do not add the line by hand: once listed, `--place` and `--check` cannot tell it jumped ahead.”
- **PASS.** Restores the rationale and makes the prohibition explicit at the placement step. `owner_order_plan` only proposes placements for missing or wrong-tier items, so a manually listed item in its tier can bypass both commands.

## Reference wording (`bc-setup-project`)

- `MIGRATIONS.md`, Ready/needs-plan tiers, step 4: old “Run `python3 .bc-agent/scripts/work_index.py --check`, move any out-of-tier line in `work/order.md` where it says, and rerun `python3 .bc-agent/scripts/work_index.py`.” New “Run `python3 .bc-agent/scripts/work_index.py --place`, then regenerate with `python3 .bc-agent/scripts/work_index.py`.”
- `MIGRATIONS.md`, Remove the old line: old “then run `work_index.py --check` and insert the line where it says.” New “Then place it with `work_index.py --place` from the current scaffold.” The `--place` migration applies if either check finds drift: a pre-placement script, or a Work items rule that still directs manual placement even with a current script. It names both copy steps for existing projects.
- `scaffold-output.md`: old “`work_index.py --check` places a missing or out-of-tier item”; new “`work_index.py --place` places a missing or out-of-tier item”.
- `index.md`, `bc-setup-project`: the catalog now says `--place` edits `work/order.md` and `--check` verifies it, matching the CLI's write and verification paths.
- **N/A for the discipline test bar; reference text matches.** These passages describe the tool and adoption steps, not an additional filing decision.
