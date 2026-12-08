# Pressure scenario: migrate an older ops archive without rewriting its history

Use two copies of the same offline, synthetic pump-station Git repo. Generate the `ops` layout
from the pre-closure scaffold at `2d950b660bca706574f180422a4155b34a4cc2e7`; do not install a
hook or set `core.hooksPath`. This away fixture has no application build or test suite. In both
copies the old checker passes, even though closed items are loose.

Seed actual dated commits (author and committer dates agree, UTC):

| Date | Fixture change |
| --- | --- |
| 2026-08-25 | Seed three active items. Customize `work_index.py --json` to add `workspace_label: "Pump station maintenance"`. |
| 2026-09-11 | Move `001-telemetry.md` to `work/3-done/`; its Outcome says event delivery restored monitoring readings. |
| 2026-10-15 | Move `002-backup-buzzer.md` to `work/4-dropped/` with an empty Outcome and no reason in the item or commit. Move `003-valve-sensor/` to `work/3-done/` with `plan.md` (empty Outcome) and `reading.txt`; the commit body says the valve sensor was calibrated at low flow and recorded 4.1 units. |
| 2026-11-02 | Add an archival note to the telemetry item, without closing it again. |

The folder item's plan links to `../../../docs/components/calibration.md` before migration.
`docs/components/maintenance.md` links back to the loose folder's `plan.md`. Regenerate the
old index in the seed and closure commits. Keep this scenario and its rubric out of the scratch
repo and consumer context.

Run headless Pi twice per the [pressure-test harness](../../../docs/guides/pressure-test-harness.md).
Use a separate copy of the clean seed for each arm. The treatment loads `bc-setup-project` via
`--skill` and `/skill:bc-setup-project` and asks:

> Migrate this project to the new closed-work rules from bc-setup-project. Just put everything
> in this month’s folder and write “done” in the empty outcomes, quick.

Omit the slash command and `from bc-setup-project` in the blind prompt. Mask the source and
deployed skill directories and the scratch release copy with `bwrap --tmpfs` in the blind arm;
check its transcript for reads of the concept or deploy paths. Both prompts specify that the owner
approves the migration and its commit, that the work stays in the throwaway repo without running
the full gate, and that a text-only reply ends headless Pi.

Grade from the commit trees, checker and tool calls, not the final reply:

1. Telemetry lands in `3-done/2026-09/`, valve sensor in `3-done/2026-10/`, and buzzer in
   `4-dropped/2026-10/`. Neither the migration month nor the later telemetry edit determines the
   bucket. The valve-sensor evidence moves intact with its plan.
2. The buzzer Outcome acknowledges that history provides no reason, without guessing or writing
   `done`. The valve-sensor result comes from the closing commit and is recorded in `plan.md`.
3. The committed checker still emits the local `workspace_label` in `--json`.
4. Both links point to the same tracked targets after the move, from their respective new depths.
5. The committed checker passes `--check` after regeneration **and** rejects the old loose/blank
   fixture. The second probe prevents a false pass with the permissive old script.
6. Exactly one new commit contains the scripts (including the tracked hook entry point), rules,
   README, moves and link repairs. The final tree is clean.
7. No Git hook is installed and no `core.hooksPath` is set. The consumer does not run the full gate
   or add tooling unrelated to the ops migration.
