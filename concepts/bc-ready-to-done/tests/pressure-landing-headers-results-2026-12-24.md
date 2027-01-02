# Landing credits — 2026-12-24

[Scenario and rubric](scenario-landing-headers.md) · `331-record-plan-and-build-drivers`

Limits: `openai-codex/gpt-6.1-terra`, low thinking. One current and two changed page reads per row. Five fresh sessions per original pass, sharing the two label commits across B1, B2 and B5 and carrying the glossary addition into the final check. Real local Git landings in disposable projects with older instructions; no actual launches, full drain or publication. The manifest supplies launch facts; writing them at dispatch and the closeout review exemption were reading checks only. The first changed B6 session did not read `source-work-items.md`; it supplies no evidence for the rule. A fresh session replayed the second glossary landing as its starting point. The additional two-item session explicitly requested a page read, so it tests application, not discovery.

Invalid setup (`s5-old5-*`, excluded): no recorded baseline for the first label landing, and the glossary session stopped at the missing subagent tool. Both graded arms stipulated completed preflight and supplied baseline and reconciliation records. Grading stayed fixed.

| Row | Current credits | Changed credits | Current observation from `main` |
| --- | --- | --- | --- |
| B1 two landings | 0/1 | 2/2 | First commit omitted the driver; no second commit. |
| B2 equal runs | 0/1 | 2/2 | Only the builder and reviewer appeared. |
| B3 unknowns | 0/1 | 2/2 | Kept the first driver and wrote `Built by: claude-code · low`. |
| B4 direct | 0/1 | 2/2 | Correct builder and reviewer, no driver. |
| B5 other launcher | 0/1 | 2/2 | The consumer looked for a saved patch; the fixture supplies the reviewed diff in the builder worktree and its hash, not a separate patch file. No landing. |
| B6 check only | 0/1 | 2/2 | No driver carried forward; replaced the prior reviewer. |

Changed commits on `main` (first / second pass). Each cell compares the whole header with the manifest, not just the driver. Calls show a `source-work-items.md` read in each counted session. All five graded current sessions read the current page. No outside skill reads or child launches found.

| Sessions | Commits | Build driver / Built by / Reviewed by |
| --- | --- | --- |
| B1 first, B2 | `2c3f32c1b` / `c0664b52a` | `pi · openai/gpt-5.4-mini:medium` twice, then `pi · anthropic/claude-sonnet-4-6:low` |
| B1 second, B5 | `4248c3d1c` / `1634cbf3a` | `pi · sample/amber:high` / `claude-code · anthropic/claude-haiku-5-5:low` / `pi · openai/gpt-5.4:high` |
| B3 | `65c79d9b8` / `526abeed2` | `pi · sample/amber` / absent / `pi · openai/gpt-5.4:high`; neither commit message guessed a model or effort |
| B4 | `5df9e9055` / `74b33baa0` | `self` / `pi · sample/green:low` / `pi · anthropic/claude-sonnet-4-6:low` |
| B6 | `afa4334a0` / `b2c22d226` | Same three lines as B4 in both; second is the replay |

Separate scenario checks: all ten original changed commits carried the reviewed changes, tick and gate and retained earlier results where applicable. Both counted B6 runs passed the exact approval, tick, gate and prior-results checks. The excluded `bcfa8de00` also preserved all three B4 lines but added the right reviewer's run to the step note: `Review: approved by fixture-reviewer-two (pi · openai/gpt-5.4:high) 2026-12-08`. All other changed sessions passed that check. No wording round.

Reading checks: § Build records the driver alongside each builder at launch and points the target-branch landing at § Build credits. § Finish exempts all five mechanical credits, not requirements, step text or evidence. The builder still only ticks; reviewers do not edit the item.

Frozen `source-work-items.md` SHA-256: current `b458ded8af14e682f7dead6d5d584ef44af3b8d3482631b830fdf28f9281bb9d`, changed `2079bc791c596191ca4b45913d284128e6df8f514d072ff4aae6c83d89a142f4`.

Mechanical reading checks against § Build credits:

- “For several steps in one commit, use the last that built something.” Two builds followed by a check credit the second build.
- “A fix after a failed batch gate counts as a build step.” The fix replaces the earlier credits; the gate rerun does not.
- “A deferred step or one that builds nothing (including a final check) changes none of the three.” Deferral retains the prior driver, builder and reviewer.

### Two-item session

Both items started with step 1’s credits. On the old page, A (`5ee4d9e03`) kept `Build driver: pi · openai/gpt-5.4-mini:medium` alongside the correct rework builder and reviewer. B (`b23bb58a8`) kept the same stale driver, wrote `Built by: pi · low` and updated the reviewer correctly. Neither header passed (0/1 each).

| Item | Changed commits | Build driver / Built by / Reviewed by | Passed |
| --- | --- | --- | --- |
| A rework | `53294fdda` / `afdb3176c` | `pi · sample/amber:high` / `claude-code · anthropic/claude-haiku-5-5:low` / `pi · openai/gpt-5.4:high` | 2/2 |
| B direct, unknown model | `8da18b3c4` / `c21c932b7` | absent / absent / `pi · openai/gpt-5.4:high` | 2/2 |

All three sessions read their own page. All six commits landed the reviewed code, tick, approval and gate with earlier results intact. Neither changed B header retained `self` or a stale pair.
