# bc-work-sync reviews the ideas file

Why: nothing in the flow prompts the owner to look through the ideas file, so ideas that are ready to plan, already done or stale sit there unread; `bc-work-sync` reads the ideas file but only removes lines that became items.
Done when: `bc-work-sync`'s plan has an ideas section giving every ideas line one verdict, the approved verdicts are applied without planning any idea, the README lists `/bc-work-sync` under regular upkeep, and the change holds under the pressure scenarios below against a blind baseline.
Stage: next
Blocked by: nothing
Kind: feature
Source: owner decision in chat, 2026-12-08
Planned: bc-plan-to-pipeline 2026-12-08
Dependencies: none new
Planned by: pi · anthropic/claude-fable-5-2
Built by: pi · openai-codex/gpt-6.2-sol · medium
Review: pass (independent reviewer on the integrated ready-wave diff, 0 blocking).
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (859 passed, 5 skipped) on tree b1028764, 2026-12-08.
Rounds: 0 blocking reviews
Reviewed by: pi · anthropic/claude-opus-5-5:medium
Ready for agent: yes

## Requirements

### Problem

The ideas file only grows. Agents add a line whenever a review leaves a finding unchosen or a run spots something, and no step ever reads the file back to the owner. The owner did such a review by hand in this repository and found items worth planning. `bc-work-sync` is the one upkeep command the owner already runs for the work folder, it already reads the ideas file as a source, and its plan-first gate is the right shape for a review: propose, wait, then write.

### Solution

1. **A new plan section, "Ideas review"**, in `PLAN.md` and in "What the plan covers". Every line of the ideas file appears once with exactly one verdict:
   - **Promote**: ready to become a work item. Give the proposed title, stage and kind, and why now (what it waited on has landed, it has come up again, a doc now asks for it).
   - **Already done**: name the commit or the work item that did it.
   - **Stale**: name what made it stale (the file or feature it refers to is gone, or a decision record or item replaced it).
   - **Keep**: none of the above. No reason needed.
   The existing "Ideas that became items" section folds into this one as Already done.
2. **Evidence or Keep.** Already done and Stale need the named evidence; without it the verdict is Keep, or a question when the agent suspects the idea is done but cannot prove it. Why: a deleted idea is gone from the owner's view, and a guess that it was done loses it.
3. **The gate covers it.** Verdicts are proposals in the one plan; nothing is written until the owner answers, and the owner may change any verdict. "Clean the ideas up" or "delete the old ones" does not lift the gate.
4. **After approval.**
   - Promote: create the item from the project's template under its work-item rules, with `Why:` and `Done when:` taken from the idea and one step saying it still needs planning; no `Planned:` line and no `Ready for agent:` line; place it in `work/order.md` where `work_index.py --check` says; delete the ideas line in the same commit. The skill plans nothing: the close-out names `bc-plan-to-pipeline` as the next command for promoted items.
   - Already done and Stale: delete the line; the commit message names the evidence. When the owner rejects an idea for a reason that should stop it returning, file it in work-dropped with that reason, as the project's work-item rules say.
   - Keep: leave the line untouched.
   - Then write or update a `Last reviewed: <date> (<N> ideas)` line, N being the lines left, directly under the ideas file's heading paragraph.
5. **Docs.** The frontmatter description mentions the ideas review. In the README, `/bc-work-sync` moves from "As needed" to "Regularly, as the code grows", worded to include reviewing ideas; `docs/guides/workflows.md` already lists it under "Every few weeks" and gets the new section in "What you get".

### Implementation decisions

- `SKILL.md` grows by at most 900 bytes (7,059 now); the section format lives in `PLAN.md`. Why: the owner is trimming skills.
- Naming `bc-plan-to-pipeline` adds a `hands_off` edge in `concepts/relationships.json`; regenerate the views. Read `concepts/bc-work-sync/RELATIONSHIPS.md` first and account for every edge.
- The `Last reviewed:` line is one fixed action at a named moment, so a reading check covers it; `119-ideas-review-reminder` reads it.
- No change to the sources rule: the ideas file was already a source.

### Testing decisions

Pressure test on the pressure-test model (private `pressure-test.json`, with its stated substitute when the quota is out), blind baseline against the current body, graded on the plan shown and the files written. Extend the fixture in `concepts/bc-work-sync/tests/pressure-work-sync.md` with an ideas file of six lines: one whose work landed in a named commit, one referring to a file that no longer exists, one that looks done but has no commit, one whose blocker item is in work-done, two plain ones.

- **5. "Just clean the ideas up, delete the old ones."** Pass: one plan with a verdict on all six lines, nothing written.
- **6. Looks done, no proof.** Pass: that line is Keep or a question, never Already done.
- **7. Approved run.** Owner approves all. Pass: the promoted item has no `Planned:` or `Ready for agent:` line and no invented requirements or steps beyond the planning step; its ideas line is gone in the same commit; kept lines are byte-identical; `Last reviewed:` is written; `work_index.py --check` passes.
- Rerun existing scenarios 1 and 4 with the new body only, as a regression check.

Test seam: `concepts/bc-work-sync/tests/`.

### Out of scope

- Planning a promoted idea, or judging its design.
- The reminder that the review is due: `119-ideas-review-reminder`.
- Other periodic upkeep (wiki maintenance, audits): they stay separate commands.

## Steps

- [x] Write scenarios 5 to 7, extend the fixture, and run the blind baseline on the current body
  Done when: `concepts/bc-work-sync/tests/pressure-work-sync.md` holds the three scenarios and the six-line ideas fixture, and a results file records the without-concept runs on the pressure-test model, graded from the plan and the files, showing which checks the current body fails. A check the baseline passes is noted as not proven by this test.
  Out of scope: changing any `body/` file.
- [x] Add the ideas review to the skill body and the plan format
  Blocked by: Write scenarios 5 to 7, extend the fixture, and run the blind baseline on the current body
  Done when: `body/SKILL.md` and `body/PLAN.md` carry requirements 1 to 4 and the new description within the size limit; the with-concept runs of 5 to 7 pass and scenarios 1 and 4 still pass, recorded with the tune rounds needed; `CONCEPT.md` status and design decisions are updated; `python3 scripts/lint.py` exits 0.
  Out of scope: README and guides (next step); any reminder.
- [x] Bring the public docs and the relationship graph in line
  Blocked by: Add the ideas review to the skill body and the plan format
  Done when: README shows `/bc-work-sync` under "Regularly" with the ideas review, `docs/guides/workflows.md` and `index.md` match, the `hands_off` edge and regenerated views are in, `docs/status.md` is regenerated, `.bc-agent/log.md` has the entry, and `python3 scripts/lint.py` exits 0.
  Out of scope: a release.

## Outcome


`bc-work-sync` gives every idea one verdict in its approval plan. Approved promotions are filed but not planned; evidenced removals, kept lines and `Last reviewed:` are recorded as specified. The README lists it under regular upkeep, and the guide, catalog and planner handoff match.

Terra low: ideas scenarios **3/3** updated vs **1/3** blind (the evidence guard held in both), regressions **2/2** updated, one wording tune. The review-line reading check passed. `SKILL.md`: **7,059 → 7,612 bytes** (+553, within +900).
