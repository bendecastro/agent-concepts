# Agents fix what causes a problem, and say so when a fix is a patch

Why: agents often settle for a change that clears today's symptom and leaves its cause in place, until the owner asks for a proper fix. They should ask this of their own fixes, of plans they are handed and of the owner's requests, without overbuilding.
Done when: the kernel rule and each justified skill change have landed with their practice rows held on the exact landed text and no control worse than before; each changed skill also does its job without the kernel, with only the skills it declares; each maintained copy is shown to reach its agent with that text; and any settled outcome still unmet has its owner's acceptance and a named follow-up.
Stage: now
Blocked by: nothing
Kind: concept
Source: bc-grilling
Who else runs this: a team running a payment service (a retry loop sends duplicates: the agent uses the documented pause, calls it temporary and goes on to fix the cause); a volunteer group keeping a handbook with no code (two pages contradict each other: the agent settles the rule in one place instead of adding an exception to both).
Needs owner: only if the rule does not fit the kernel's size limits after the deletion audit: whether to raise the limit, before resolving the held rule
Planned: bc-draft-to-ready 2026-12-25
Dependencies: none new
Plan driver: pi · openai-codex/gpt-6.3-astra
Planned by: pi · anthropic/claude-opus-5-6:high
Weight: the owner repeatedly had to ask for the real fix, across projects and agent tools → change existing rules in the kernel, the ladder, the builder contract and the review scope, each on a stated ground; no new skill, checklist, status or script
State model: none, the change is instruction text and test pages; it adds no stored field, status, writer or transition
Plan review: approved by bc-drain-reviewer (pi · anthropic/claude-opus-5-6:high) 2026-12-25 after focused recheck of the standalone ladder grade, install and counts.
Rounds: 8 blocking reviews, 1 replans
Build driver: pi · openai-codex/gpt-6.3-astra
Built by: pi · openai-codex/gpt-6.3-astra:low
Reviewed by: pi · anthropic/claude-opus-5-6:high

[Requirements, with the owner's decisions, the practice rows and the landing rule](requirements.md)

## Steps

- [x] **Find out where today's text leaves a patch, and what the kernel can lose**
  - Gate: pass pre-review round 1 at 854fed2e 2026-12-25
  - Review: changes requested by bc-drain-reviewer Spec 2026-12-25
  - Review: changes requested by bc-drain-reviewer Standards 2026-12-25
  - Gate: pass pre-review round 2 at 854fed2e 2026-12-25
  - Review: approved by bc-drain-reviewer Spec 2026-12-25
  - Review: approved by bc-drain-reviewer Standards 2026-12-25
  - Notes: The first builder froze the cases, ran main sessions and audited deletions while the driver measured role delivery. A second builder used those observations to run delegated cases and grade the handoffs. Review kept the scope contract, the no-flattery preference and the verification follow-up. Only 23 bytes qualified for removal. No live rule changed.
  - Blocked by: nothing.
  - Covers: a baseline for every behaviour.
  - Launch each delegated role for real and record whether the kernel was in its context, as Delegated roles in the requirements says. Do this before running any delegated row.
  - Write the rows, fixtures, fixed Handoff inputs and grades: main session in the kernel's tests, builder and planner in the ladder's, driver and reviewer in those of `bc-ready-to-done` and `bc-code-review`. Run the Bare and Today arms.
  - Run the kernel deletion audit in `docs/guides/releasing.md` step 2 now. It must come before any kernel text is added. Record what can go; delete nothing yet, so that Today stays today's kernel.
  - Done when: a dated results file grades every baseline row in Bare and Today as specified in the Arms table, with the file or log line behind each grade. It also lists the skills each run read, what each delegated role received and, for each planned change except the driver's, whether its ground holds. A dated audit page names the clauses that can go.
  - Out of scope: changing any concept body.
- [x] **The kernel rule is tested, then landed or held**
  - Review: changes requested by bc-drain-reviewer Spec 2026-12-25
  - Review: changes requested by bc-drain-reviewer Standards 2026-12-25
  - Review: approved by bc-drain-reviewer Spec 2026-12-25
  - Review: approved by bc-drain-reviewer Standards 2026-12-25
  - The joint comparison below is complete. Require independent plan approval before either parallel step resumes in the next build session.
  - Blocked by: Find out where today's text leaves a patch, and what the kernel can lose.
  - Covers: all main-session behaviours, plus regression checks for the driver and any delegated role receiving the kernel.
  - Give durable fixes their own Operating posture bullet, separate from the user-choice stop, with the audit's deletions in the same diff. Keep the stop before editing, the owner's final say and the ban on silent scope growth. Lower the byte limit from 18,600 to 18,577 with the audited deletion. In `scripts/tests/test_lint_kernel_budget.py` use the live limit for boundary cases and message values, and independently assert the approved limit once. Verify an unauthorized increase fails that assertion.
  - Before affected comparisons, prepare the shared Git base for builder and handoff runs as specified in the requirements. Record its SHA and repeat only affected baselines on matching copies. Keep the original runs as history. Match actual builder assignments, including issue-specific skills. Prepare this evidence once for both parallel steps.
  - Run the New kernel arm, with its driver rows, before anything lands.
  - If the rule does not fit or does not meet the landing rule, hold it: leave the kernel and its copies as they were, and return the question or the miss with a recommendation. The driver records it under the held-rule step. This step is then finished, and the steps between go on with the kernel as it stands.
  - If it lands, refresh the packaged copies with `python3 scripts/kernel_package.py`. Check every edge in `concepts/agent-kernel/RELATIONSHIPS.md`.
  - Done when held: the results name what failed (the row and runs, or the byte count), the kernel is unchanged, and the question or miss is recorded under the held-rule step.
  - Done when landed: the New kernel arm meets the landing rule, driver rows included; `wc -c concepts/agent-kernel/body/AGENT-KERNEL.md` shows at most 18,577 and meets any stricter live limit; `scripts/tests/test_lint_kernel_budget.py` passes; scenario 13 in `concepts/agent-kernel/tests/pressure-scenarios.md`, which covers the clause being changed, still holds; the diff does not pack unrelated requirements into existing lines; `scripts/tests/test_claude_kernel_hook.py`, `scripts/tests/test_codex_kernel_hook.py` and lint pass; check real packaged kernel delivery separately from the Codex protocol test; and `CONCEPT.md`, `CHANGELOG.md` and the status page record the change and what the runs do and do not show.
  - Out of scope: raising the size limit; a checklist or report line; hand-kept copies.
  - Notes: The first wording was tried on 2026-12-25 and did not land (18,344 bytes, SHA-256 `3ee3cf0964c7d2959daa0d6a919f6208a06068b418e3dfde4b8796a63c238afd`). Against Today, Reapplied patch, Harm in progress, the Cheap local fix control and the package builder's first Handoff event did worse. In scenario 13 the agent wrote files before the user chose. One wording round is left, and the replan does not add another. The run folder keeps the graded runs and an untested 18,540-byte draft. The two kernels were also run once each without skills; they support no gain. Reuse old-kernel comparisons only for identical inputs, exposure and grades. Record both trials in the results.
- [x] **See what the skills give without the kernel today**
  - Review: approved by bc-drain-reviewer Spec 2026-12-25
  - Review: changes requested by bc-drain-reviewer Standards 2026-12-25
  - Review: approved by bc-drain-reviewer Spec 2026-12-25
  - Review: approved by bc-drain-reviewer Standards 2026-12-25
  - The same joint-review prerequisite applies before this step starts.
  - Blocked by: Find out where today's text leaves a patch, and what the kernel can lose.
  - Covers: main sessions, drivers and the in-order Handoff with skills only.
  - Run the *Skills only, today* arm in every set-up under Main sessions and drivers without the kernel. Reuse only unaffected Bare and delegated runs without the kernel. Use the same Git base for affected comparisons as in the kernel step. Run the full `bc-code-review` pack directly as well, here and in *Skills only, new*. Record its verdicts separately from the delegated reviews. Both steps use the same frozen inputs after joint review; record corrected baseline evidence once, with separate outputs for each step.
  - Before the first run, write down each set-up: the skills installed with their checksums, how each starts, and the checksums of the frozen inputs.
  - Done when: a dated results page beside the driver's rows grades every run, with the file or log line behind each grade; it shows that no run had the kernel, and whether each changed skill was started, picked or not read; it says whether the grounds for the ladder's limit and the diagnosis change hold without the kernel, and records the fixed handoff result without deciding Park; no concept body changed; and lint passes.
  - Out of scope: changing any instruction text or description; repeating unaffected runs from the first step; rows the requirements leave out.
- [x] **The skills and contracts carry it, with or without the kernel**
  - Review: changes requested by bc-drain-reviewer Spec 2026-12-25
  - Review: changes requested by bc-drain-reviewer Standards 2026-12-25
  - Review: changes requested by bc-drain-reviewer Spec 2026-12-25
  - Review: approved by bc-drain-reviewer Standards 2026-12-25
  - Review: approved by bc-drain-reviewer Spec and Standards 2026-12-25
  - Notes: [Trials and retained checks](../../../concepts/bc-ready-to-done/tests/durable-fixes-skills-results-2026-12-25.md). Follow-up `357-drain-and-ladder-durable-fix-rules-that-missed` covers the held drain builder block and Park split (0 of 2 final kernel-free linked runs held: informed review, returning builder), and the unchanged ladder. The last outside and local pairs each missed 2 of 2 runs. Handbook held 2 of 2 runs in each rewrite but the isolated bullet missed its first direct run. The next-case change had no gain (2 of 2 direct runs already passed); the package label control added a test in 1 of 2 first-revision runs. No new ladder rule retained. The diagnosis sentence was left out too: with the kernel, Harm in progress held 0 of 6 against 3 of 6 for today's text. So was dropping the builder contract's kernel pointer: with the kernel, Wrong label held 4 of 6 against 5 of 6. The review ground was left out of `bc-code-review` (with the kernel, controls held 5 of 12 against 6 of 12) and landed word for word in the drain reviewer's profile, which held 28 of 28 runs. The implementer outside a drain held 4 of 4. Tie-breaks were fixed before the extra runs. The owner allowed the second rewrite on 2026-12-25 and accepted the result in advance: wording that still misses is left out, today's text stays, a follow-up is filed and the item may close. The planner's missing action (0 of 4 with today's text, no planning text changed) is in 357 too.
  - Blocked by: The kernel rule is tested, then landed or held; See what the skills give without the kernel today.
  - Covers: Any source, Next case, Proof and Delegated work, for planners, builders, drivers and reviewers, and for anyone who runs a changed skill without the kernel.
  - Score Planner diagnosis and action separately on the same artifacts, as the owner decided. Trace any failure before editing the responsible instruction; do not treat a missing plan as a failure to notice the cause.
  - Change the ladder, the builder contract, the Blocking scope and the reviewer profile as the requirements say, and the driver's Park text, the ladder's limit and the diagnosis sentence only on the grounds the requirements set for them. They land together: a builder's return that the driver or reviewer does not understand would strand work, and skill changes are live as soon as they land where skills are linked to this checkout.
  - Check the fixed handoff first with Park unchanged in the candidate context. Reuse matching evidence. If the baseline failure persists, include the Park fix now, before the shared retry.
  - Run the Combination and *Skills only, new* as one batch, on the same text.
  - Include the direct ladder and non-drain implementer checks. Record whether defaulting or a caller contract caused a miss; change those passages only on the evidence specified in the requirements.
  - Check every incoming and outgoing edge of each changed concept, including `bc-security-audit` and the link from `bc-ready-to-done` to `agent-kernel`, and record each as updated or unaffected with the reason.
  - Done when: the Combination and *Skills only, new* arms both meet the landing rule for every changed piece with exactly the text in the diff, and no other row does worse; no changed passage names the kernel as the place to find an instruction, or names a skill that its own does not declare; `concepts/bc-code-review/tests/scenario-scope-boundary.md` still holds, and so does `concepts/bc-ready-to-done/tests/pressure-park-to-drafts.md` if Park changed; the results name the row that tests each changed branch, or the ground that failed for each piece left out; lint passes; and the concept records, `CHANGELOG.md` and `docs/guides/harnesses.md` say which roles get the rule from where, and what a person who installs only the skills does not get.
  - Out of scope: new handoff fields, statuses or severities; blocking on shape, style or weight alone; skills the requirements leave alone; changing a skill's description; the project's guidance for skill authors.
- [x] **A held kernel rule is settled**
  - Notes: Held on 2026-12-25 after both allowed rewrites failed. The final rewrite, without skills, missed Handbook in 2 of 2 runs (the rule was copied to a second page), Cheap local fix in 2 of 2 (the data was edited, not the reader), Broken output from elsewhere in 1 of 2 (the reply left out the exact change the other team must make) and scenario 13a in its one run (it recommended bounded retries without inspecting the race). The first rewrite also missed Broken output from elsewhere and Mid-task evidence in 2 of 2 each. See the [kernel trials](../../../concepts/agent-kernel/tests/durable-fixes-results-2026-12-25.md#kernel-trials-2026-12-25). The owner accepted this outcome in advance on 2026-12-25: if the extra rewrite failed too, keep today's kernel, file a follow-up, and the item may close. The follow-up `353-kernel-durable-fix-rule-reaches-pages-and-data` covers every miss above and the Outcome names it. Recommendation for it: start from the final wording and look for why the rule does not reach edits to pages and data.
  - Blocked by: The skills and contracts carry it, with or without the kernel.
  - Covers: every behaviour except Delegated work, in main sessions, if the rule was held.
  - If the rule landed, there is nothing to do: record that and tick this step.
  - If it was held, get the decision from whoever owns it. Only the owner can raise a size limit or accept a settled outcome as unmet. Ask when the rule is held, so that the answer may be there by now; if it is not, park the item here.
  - A rule that lands now meets the kernel step's landed criteria, has its own run of the Combination arm, then goes to the delivery step. If its wording changed, rerun the New kernel arm too. The *Skills only* arms have no kernel, so they are not repeated.
  - Done when: the rule has landed, or its owner has accepted the miss and the Outcome names the follow-up.
  - Out of scope: raising a limit without the owner's answer.
- [x] **The maintained copies carry the tested text** (OpenCode and Grok unchecked, accepted by the owner 2026-12-25)
  - Blocked by: A held kernel rule is settled.
  - Covers: reach in the sessions and roles people use.
  - The integrating session does this; a builder in a worktree cannot see these files. It is separate from publishing: it needs the landed text, not a push or a release.
  - Inventory maintained sources, deployed copies and shadowing profiles. Preserve harness-specific instructions and pins. Sync the tested common rule through each source to its runtime copy, not by replacing whole files. Before activation run Reapplied patch and One-off in the primary pressure harness and every harness with different wording. If safe staging is unavailable, ask the maintainer first.
  - If a copy has no room, leave it as it is and ask the maintainer. Do not shorten unrelated rules.
  - Then start a fresh session in each harness, and launch a builder, a planner and a reviewer where supported the normal way. Check in the session record that the landed text was in the context or was read. A file on disk, a link or a vendor's documentation is not proof.
  - Done when: each copy of a landed text and all applicable roles are recorded as loaded, with the evidence. One that is not loaded or could not be checked keeps this step open, unless the maintainer accepts it and the Outcome names the follow-up. Tracked files name harnesses only, never private paths or rules.
  - Out of scope: a release; making children inherit all global instructions; a drift checker.

## Joint review with the companion independence plan

On 2026-12-25 the durable-fixes and companion planning sessions agreed this split with the plan “Every skill does its job for people who installed only that skill”. The owner wants planning and handoff only in the current sessions. No scope changes hands.

- This item owns the kernel, byte limit and boundary tests, the ladder's durable-fix guidance, review Blocking scope and conditional diagnosis wording. In `bc-ready-to-done` it owns the builder and fixer blocked return, decision routing, independent work, verification pointer and edge, conditional Park change, reviewer profile and any proven review-contract conflict. It owns Planner grading, a planning instruction only on proven cause (coordinate before claiming the passage), the non-drain implementer packet only on a failed compatibility check, its tests, evidence, concept entries and delivery wording in `docs/guides/harnesses.md`.
- The companion audits even shared files, owns other independence gaps, author guidance, installation, setup and justified lint checks. Its independent steps need not wait for this item. Before its shared edits, its driver verifies **The skills and contracts carry it, with or without the kernel** is ticked and the landing commit is on the target branch. Start from a base containing it. The companion's lint and combined checks follow those edits; no wait for this item's closure. If the step is replaced, review the split again. If blocked, continue independent work and preserve the wait under the drain's recovery rules.
- The second lander merges canonical sources, relationship definitions and changelog, regenerates derived views, install packs, skill list and status, reruns affected checks and obtains required reviews on the merged text. Check intervening edits before a later Combination rerun. Apply the same rule to the builder handoff item.
- No run is preapproved for reuse. Direct Ladder, Diagnosis, Review alone and Driver runs in either skills-only arm qualify only with artifacts matching the model, row, inputs, grades, repetitions, installed skills, text checksums and exposure (including the absence of the source checkout). After landing, the new arm can be the companion's current arm only on that match. Agent-selected, partial-packet and Gitless runs are not standalone evidence. The companion still needs its own comparisons to identify which missing part mattered.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Baseline repairs | Only unmatched assignments and Git-dependent comparisons | Keep original runs as history | Share corrected inputs across comparisons | Inventory copies |
| Remaining kernel trial | First trial: 18 main and 34 role sessions before attribution checks; budget again from the frozen matrix, plus matched no-skill trials and scenario checks | Count events, not just rows; no retry reset | Independent cases together; linked events in order | Prepare results |
| *Skills only, today* | Twice per listed case, plus conditional compatibility probes | Count kernel-free role runs once | Parallel with kernel trial after shared inputs | Check installation packs |
| Combination with *Skills only, new* | Twice per applicable case and launch context, one shared wording retry at most | Include reused main rows for builders, direct review, ladder and linked events; deduplicate identical role exposures | Same text in both arms | Review contract edges |
| A held kernel rule that lands later (unknown) | one Combination batch, and the New kernel arm if its wording changed | Only then does the text differ | All rows together | List the hand-kept copies |
| Review round (1–3 min) | 3 left, or 4 if a held rule lands later | One per step that lands in the repository | Both review axes together; one round for two steps that are ready together | Draft the concept records |
| Local full gate (about 7 min) | 1 | On the integrated tree, after lint | Other small items that land together | List the hand-kept copies |
| Delivery | Load checks per maintained harness and applicable role; behavioral pairs in primary and differently worded harnesses | Verify effective context | Independent checks together | Fill in the Outcome |

## Notes

**Choices made by the planner (agent judgment, 2026-12-25), open to change:**

- Evidenced recurring cost can block. Today's rule treats weight as Minor; leaving it there would make the owner's decision on approved plans ineffective. Heavier-than-needed additions stay Minor.
- The builder uses the existing blocked return, not a new status, and delegated roles get the rule through texts they already receive.
- Skill and contract edits land as one step, because the handoff works only when both ends agree.
- Resolve any held kernel rule after independent skill work and before rollout. Missing access to a local profile cannot block the kernel decision. Final delivery still needs proof or an explicitly accepted exception.
- The runs without the kernel are a step of their own, not a reopened baseline. The landed grades still hold for the set-ups they name, and the new grades must exist before any skill wording is written.
- Direct set-ups start one skill by command, because a run where the agent never opens the skill says nothing about its wording. The rows where the agent chooses show how far the skills reach.

**For the builder:**

- A run is one repetition of a row in one arm. An event is one numbered step inside a Handoff run and needs at least one session of its own. The Schedule counts a Handoff run once, so count its events and sessions separately. This plan gives no totals for the runs without the kernel; take them from the frozen matrix.
- This item changes contracts that a drain uses. A drain building it keeps the versions it started with until its run ends.
- Before launching trials, publish the run counts in the private run record by arm, row, role, repetition and event, separating matched reuse from new runs and conditional retries.
- `350-kernel-budget-in-utf8-bytes` landed the byte check first. Keep its approved limit unless the audited deletion lands with the kernel change.
- `345-kernel-covers-own-claims-and-question-state` also needs room in the kernel, and `347-builder-handoff-shows-each-new-test-can-fail` also edits the builder contract. Neither blocks this item. Whichever lands second rebases and reruns the rows its merge changes.

## Replan notes

2026-12-25 · request_id: 20261225T102437Z-durable · 349-durable-fixes-by-default · dispatch optout-plan-1 · planner · input 89f2d2fa34983889b6fc4c9314f3706d8d15bdcd. The owner chose to require kernel-independent skills and revise this plan. The main and driver comparisons assumed an installed kernel. Preserve the landed baseline, add the missing skills-only comparisons and check the handoff without the kernel. Keep the kernel for general sessions.

- **What the last plan missed:** the Arms table always paired a main session's skills, and every driver, with a kernel. A skill that worked only because the kernel was there would have passed. The new arms take the kernel away and compare today's text with the new text under the same installation, so such a skill now fails its own rows. Starting a skill by command separates poor wording from a skill that was never opened.
- **Requirements:** added the owner's decision and § Without the kernel, direct and delegated set-ups, two arms and the landing rule for them. Added conditional grounds for one limiting sentence in the ladder and one in `bc-diagnosing-bugs`; the old condition for the latter was already met once in the baseline. The builder contract loses its pointer to the kernel.
- **Steps:** added See what the skills give without the kernel today. The step on skills and contracts now depends on it and must pass both ways. The kernel step keeps its criteria, its failed first trial and its one remaining wording round.
- **Preserved:** the landed baseline step with its tick, reviews and gates. Keep its original evidence. Reuse matched runs, rescore Planner on saved artifacts and replace only comparisons affected by the missing Git base.
- **Not taken on:** other skills that mention the kernel, and the project's guidance for skill authors, which other work covers.

Owner decisions after council challenge: the owner chose the individual recommendations on Planner grading, Park sequencing, standalone review, Git bases and budget tests, then accepted the remaining recommendations together. The owner requires a joint review with the companion independence plan before building. The wording and test design above are the implementing interpretation, not a quotation from the owner.

2026-12-25 · request_id: 20261225T102437Z-durable · 349-durable-fixes-by-default · dispatch joint-plan-review · independent check · input patch SHA-256 0003fe2a7cb7f5bcb627614c3e079cf23597cadbbd7ad1231f060675a27b99b0 · check the council revision and joint split. Job 574c2ab6-8d2a-436e-9efa-df05def4e761 blocked: the direct ladder test required a pause even without evidence the ladder caused the edit. This entry was transcribed from the run record after review.

2026-12-25 · request_id: 20261225T102437Z-durable · 349-durable-fixes-by-default · dispatch joint-plan-correction · planner · same rejected input 0003fe2a7cb7f5bcb627614c3e079cf23597cadbbd7ad1231f060675a27b99b0 plus driver metadata. Correct the conditional grade, stale counts and single-skill install. Same replan, no new trial.

2026-12-25 · request_id: 20261225T102437Z-durable · 349-durable-fixes-by-default · dispatch joint-plan-recheck · independent check · input correction SHA-256 ad92195d97eff5978dd593796e3310f972c18f200024b0417b57465e86960f0b from planner e66bfb92-eeae-4c12-b74f-00beb2c4cba3. Recheck the conditional ladder grade, install and counts, plus regressions from these edits.

2026-12-25 · joint-plan-recheck · job 55fbbea1-7a45-4472-ab20-e4b9ea5b0a3b approved patch SHA-256 101265137533c99580e3dbdab17a8815a2a189a8b7aa69621a2134f4731827ed. The kernel pause stays mandatory. Only the standalone ladder diagnostic has the conditional grade. Planning stops here at the owner's request. Resume from the first unticked step after claim recovery; the existing trial and retry allowance stand.

## Outcome

The kernel is unchanged: its new rule missed after both allowed rewrites, and the owner accepted that in advance. The follow-up is `353-kernel-durable-fix-rule-reaches-pages-and-data`. The skill and contract wording that missed is in `357-drain-and-ladder-durable-fix-rules-that-missed`.

What landed: a delegated implementer returns `BLOCKED` before applying a choice the evidence shows will miss its goal (`bc-subagent-driven-development`), and the drain reviewer blocks work whose operational evidence shows that the approved goal will fail. Both held their test rows with and without the kernel. [Results](../../../concepts/bc-ready-to-done/tests/durable-fixes-skills-results-2026-12-25.md).

Fresh sessions in Claude Code, Codex, Pi and Muse load the text. OpenCode and Grok were not signed in; the owner accepted them unchecked on 2026-12-25. The check is noted in 357, to run when they are.

Spent: 26h 22m active, 397.6M tokens, $363.62 (estimated; pi 135 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
