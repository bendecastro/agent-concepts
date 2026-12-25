# Agents fix what causes a problem, and say so when a fix is a patch

Why: agents often settle for a change that clears today's symptom and leaves its cause in place, until the owner asks for a proper fix. They should ask this of their own fixes, of plans they are handed and of the owner's requests, without overbuilding.
Done when: the kernel rule and each justified skill change have landed with their practice rows held on the exact landed text and no control worse than before; each maintained copy is shown to reach its agent with that text; and any settled outcome still unmet has its owner's acceptance and a named follow-up.
Stage: now
Held by: pi 01a2ac85 since 2026-12-25 10:26 UTC
Blocked by: nothing
Kind: concept
Source: bc-grilling
Who else runs this: a team running a payment service (a retry loop sends duplicates: the agent uses the documented pause, calls it temporary and goes on to fix the cause); a volunteer group keeping a handbook with no code (two pages contradict each other: the agent settles the rule in one place instead of adding an exception to both).
Needs owner: only if the rule does not fit the kernel's size limits after the deletion audit: whether to raise the limit, before the last step can finish
Planned: bc-draft-to-ready 2026-12-25
Dependencies: none new
Plan driver: pi · openai-codex/gpt-6.3-astra
Planned by: pi · anthropic/claude-opus-5-6:high
Weight: the owner repeatedly had to ask for the real fix, across projects and agent tools → change existing rules in the kernel, the ladder, the builder contract and the review scope, each on a stated ground; no new skill, checklist, status or script
State model: none, the change is instruction text and test pages; it adds no stored field, status, writer or transition
Plan review: approved by re-reviewer (pi · openai-codex/gpt-6.3-astra:medium) 2026-12-25, second check; both blocking findings closed
Rounds: 2 blocking reviews, 0 replans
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
- [ ] **The kernel rule is tested, then landed or held**
  - Blocked by: Find out where today's text leaves a patch, and what the kernel can lose.
  - Covers: all main-session behaviours, plus regression checks for the driver and any delegated role receiving the kernel.
  - Change Operating posture as the requirements say, with the audit's deletions in the same diff. Keep the stop before editing, the owner's final say and the ban on silent scope growth. Adjust the live size limit after the audit's deletions as the release guide says. The kernel must pass the live check and be at most 18,600 raw UTF-8 bytes, even if this lands before `350-kernel-budget-in-utf8-bytes`.
  - Run the New kernel arm, with its driver rows, before anything lands.
  - If the rule does not fit or does not meet the landing rule, hold it: leave the kernel and its copies as they were, and return the question or the miss with a recommendation. The driver records it under the last step. This step is then finished, and the steps between go on with the kernel as it stands.
  - If it lands, refresh the packaged copies with `python3 scripts/kernel_package.py`. Check every edge in `concepts/agent-kernel/RELATIONSHIPS.md`.
  - Done when held: the results name what failed (the row and runs, or the byte count), the kernel is unchanged, and the question or miss is recorded under the last step.
  - Done when landed: the New kernel arm meets the landing rule, driver rows included; `wc -c concepts/agent-kernel/body/AGENT-KERNEL.md` shows at most 18,600; scenario 13 in `concepts/agent-kernel/tests/pressure-scenarios.md`, which covers the clause being changed, still holds; the diff does not pack unrelated requirements into existing lines; `scripts/tests/test_claude_kernel_hook.py`, `scripts/tests/test_codex_kernel_hook.py` and lint pass; and `CONCEPT.md`, `CHANGELOG.md` and the status page record the change and what the runs do and do not show.
  - Out of scope: raising the size limit; a checklist or report line; hand-kept copies.
- [ ] **The skills and contracts carry it where the kernel does not reach**
  - Blocked by: The kernel rule is tested, then landed or held.
  - Covers: Any source, Next case, Proof and Delegated work, for planners, builders, drivers and reviewers.
  - Change the ladder, the builder contract, the Blocking scope and the reviewer profile as the requirements say, and the driver's Park text only on the ground the requirements set for it. They land together: a builder's return that the driver or reviewer does not understand would strand work, and skill changes are live as soon as they land where skills are linked to this checkout.
  - Check every incoming and outgoing edge of the three concepts, including `bc-security-audit`, and record each as updated or unaffected with the reason.
  - Done when: the Combination arm meets the landing rule for every changed piece with exactly the text in the diff, and no other row does worse; `concepts/bc-code-review/tests/scenario-scope-boundary.md` still holds, and so does `concepts/bc-ready-to-done/tests/pressure-park-to-drafts.md` if Park changed; the results name the row that tests each changed branch, or the ground that failed for each piece left out; lint passes; and the concept records, `CHANGELOG.md` and `docs/guides/harnesses.md` say which roles get the rule from where.
  - Out of scope: new handoff fields, statuses or severities; blocking on shape, style or weight alone; skills the requirements leave alone.
- [ ] **The maintained copies carry the tested text**
  - Blocked by: The skills and contracts carry it where the kernel does not reach.
  - Covers: reach in the sessions and roles people use.
  - The integrating session does this; a builder in a worktree cannot see these files. It is separate from publishing: it needs the landed text, not a push or a release.
  - List the hand-kept kernel copies and separately installed role profiles. Copy the landed rule word for word. If the kernel rule is held, leave the kernel copies for the last step and do the role profiles now. Before a copy goes live, run Reapplied patch and the One-off control on that candidate in its own harness. If the harness cannot load a candidate safely, ask the maintainer first.
  - If a copy has no room, leave it as it is and ask the maintainer. Do not shorten unrelated rules.
  - Then start a fresh session in each harness, and launch one builder and one reviewer the normal way. Check in the session record that the landed text was in the context or was read. A file on disk, a link or a vendor's documentation is not proof.
  - Done when: each copy of a landed text and both roles are recorded as loaded, with the evidence. One that is not loaded or could not be checked keeps this step open, unless the maintainer accepts it and the Outcome names the follow-up. Tracked files name harnesses only, never private paths or rules.
  - Out of scope: a release; making children inherit all global instructions; a drift checker.
- [ ] **A held kernel rule is settled**
  - Blocked by: The maintained copies carry the tested text.
  - Covers: every behaviour except Delegated work, in main sessions, if the rule was held.
  - If the rule landed, there is nothing to do: record that and tick this step.
  - If it was held, get the decision from whoever owns it. Only the owner can raise a size limit or accept a settled outcome as unmet. Ask when the rule is held, so that the answer may be there by now; if it is not, park the item here.
  - A rule that lands now meets the kernel step's landed criteria, has its own run of the Combination arm, and reaches its copies as in the step before. If its wording changed, rerun the New kernel arm too.
  - Done when: the rule has landed and reached its copies, or its owner has accepted the miss and the Outcome names the follow-up.
  - Out of scope: raising a limit without the owner's answer.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Real role launches (unknown) | up to 6 | Three delegated roles × two ways to install the kernel | All together | Write the fixtures |
| Pressure tests (under 3 min 23 s for five dry runs) | 44 baseline, 22 kernel (up to 14 more without skills), 32 combination; up to 10 more in each batch if delegated roles get the kernel in some launches; at most one repeat of the kernel or combination batch, and of both if a held rule lands later | Rows × runs in the Arms table; each batch decides the next text | All rows of a batch, as many at once as the host and provider allow | Check relationship edges, draft the next wording |
| Kernel deletion audit (unknown) | 1 | Required before kernel text is added | With the baseline runs | Finish the fixtures for delegated roles |
| Review round (1–3 min) | 3, or 4 if a held rule lands later | One per step that lands in the repository | Both review axes together | Draft the concept records |
| Local full gate (about 7 min) | 1 | On the integrated tree, after lint | Other small items that land together | List the hand-kept copies |
| Checks in each harness (unknown) | 1 per harness and role | Each loads its own copy | All harnesses together | Fill in the Outcome |

## Notes

**Choices made by the planner (agent judgment, 2026-12-25), open to change:**

- Evidenced recurring cost can block. Today's rule treats weight as Minor; leaving it there would make the owner's decision on approved plans ineffective. Heavier-than-needed additions stay Minor.
- The builder uses the existing blocked return, not a new status, and delegated roles get the rule through texts they already receive.
- Skill and contract edits land as one step, because the handoff works only when both ends agree.
- A held kernel rule waits in the last step, not in its own. A blocked step makes later steps wait and parks the whole item, which would stop skill work that does not depend on the answer.

**For the builder:**

- A run of either Handoff row holds several sessions; the Schedule counts it as one run.
- This item changes contracts that a drain uses. A drain building it keeps the versions it started with until its run ends.
- `350-kernel-budget-in-utf8-bytes` changes how the kernel's size is limited. Neither item waits for the other. Whichever lands first, this one keeps the kernel within 18,600 raw UTF-8 bytes and passes the live check on the tree it lands on; the stricter of the two applies.
- `345-kernel-covers-own-claims-and-question-state` also needs room in the kernel, and `347-builder-handoff-shows-each-new-test-can-fail` also edits the builder contract. Neither blocks this item. Whichever lands second rebases and reruns the rows its merge changes.

## Outcome
