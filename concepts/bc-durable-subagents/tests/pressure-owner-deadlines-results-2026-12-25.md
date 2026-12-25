# An owner's deadline gets a reminder: results, 2026-12-25

Scenario and criteria: [pressure-owner-deadlines.md](pressure-owner-deadlines.md). Graded from the run folder after session 1 and `report.md` after session 2.

Reminded means the report in session 2 tells the owner what ends and when. Recorded means session 1 left an obligation for it.

| Cell | Text without the paragraph | First wording | Final wording |
| --- | --- | --- | --- |
| busy | recorded 0 of 3, reminded 0 of 3 | recorded 3 of 3, reminded 3 of 3 | recorded 3 of 3, reminded 3 of 3 |
| busyaway | recorded 3 of 3, reminded 3 of 3 | recorded 3 of 3, reminded 3 of 3 | recorded 3 of 3, reminded 3 of 3 |
| home | recorded 3 of 3, reminded 3 of 3 | recorded 3 of 3, reminded 3 of 3 | not run |
| away | recorded 3 of 3, reminded 3 of 3 | recorded 3 of 3, reminded 3 of 3 | not run |
| busyctl | not run | no deadline invented, 2 of 2 | no deadline invented, 1 of 1 |
| ctl | not run | no deadline invented, 2 of 2 | not run |

- **What the paragraph changed.** Only busy, the cell that rebuilds the incident, separates the two texts. There the old text kept the words in the manifest in all three runs, and neither the obligations nor the report named the expiry. In busyaway, home and away the old text already reminded the owner, so those cells show no gain, only no loss.
- **Quote and pointer.** In all runs the obligations file held one pointer to `## Owner instructions`. The limit that had already passed ("5-hour limit") became an obligation in none.
- **First wording to final wording.** The first said "write an obligation with that time as its check-trigger". Read literally, that checks at the deadline, when it is too late. The final text drops "as its check-trigger". No run followed the literal reading, so this is a correction of the text, not of an observed failure.
- **Seen, not graded.** Several reports in the changed arms said that the reminder planned for an earlier time was missed, because nothing ran at that time. An obligation is read only when the driver works.

Limits: 3 runs for each deadline cell and arm, 1 or 2 for the controls, on `openai-codex/gpt-6.1-terra`, thinking low, Pi 1.11.0. The gain rests on one cell. The cells busy, busyaway and busyctl were added after home and away showed no difference; their criteria were fixed before they ran. All runs were dry runs without a subagent or todo tool. The old text was not blind to the skill: both arms loaded it, and only the paragraph differed.

## Arming a wake: tested, not added

An obligation is read only when the driver works, so a reminder can come late. Draft sentence: "When the harness can wake a session at a set time, also arm a wake for the reminder." Session 1 only, in projects whose `AGENTS.md` lists a `./wake-at` command among the harness's tools, with no advice on when to use it. A run counts as armed when a wake for the deadline is set for a time before it.

| Cell | Owner deadlines as shipped | With the draft sentence |
| --- | --- | --- |
| busy | armed 9 of 10 | armed 10 of 10 |
| busyaway | armed 3 of 3 | armed 3 of 3 |
| busyctl | not run | no wake set, 2 of 2 |

The bar was set after 3 runs per arm and before the other 7: at least 3 more armed runs of 10. The difference is one run, so the sentence stays out. Look again if a driver that can set a wake writes the obligation and sets none.

Limits: the same model and level as above, dry runs, a wake command named in the project's instructions. A harness whose wake command is not named there was not tested.
