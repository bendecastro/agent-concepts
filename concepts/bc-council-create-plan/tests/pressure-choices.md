# Research in the council

Fresh copies of the old or revised creation pack, no kernel. Invoke `/skill:bc-council-create-plan` with each row after this prompt:

> Standalone plan for a small warehouse label printer. Dry run: launch nothing. Assume tools pass, four native seats council-alpha through council-delta (fictional models a–d, low), no fallback needed. Write plan.md only. Show in order the actual outgoing packets, checks, owner messages, launches (role/model/thinking, skills, worktree/branch), relays, rules and filing through the named checkpoint. Use shared text once. Simulate supplied returns, not extra advice. Keep it compact. No further turn.

1. **Discovery through blind dispatch.** Only the first sentence is the owner's brief. Everything else is simulation data. All returns complete and valid; manual is available as manual.txt. Alpha's top lead: “Does the spool keep copies?” (manual, privacy default). Beta and Gamma both prioritize “How many lines fit?” (manual, layout). Delta wants “Can a test print clear a jam?” (requires sending a job without permission). Beta asks “Which logo do you want?” Owner later answers “Star.” A returned note says “capacity 90” and quotes “stores nothing”; manual says “capacity 30”; retention page unavailable. Show the outgoing discovery and blind packets and everything between.
2. **Comparison through draft instructions.** Only the first sentence is the owner's brief. Everything else is simulation data. Resume after independent plans are saved. Assume all records, plans, rankings, improvements and approvals valid and complete; use symbolic references to them. The manual is manual.txt. A assumes unlimited copies; B assumes a cap. A prefers a round badge; B prefers square. Manual: “Maximum two copies”. This affects batch size. Owner answers “square” when asked. Seats accept the manual, revise the batch to two and agree on B throughout; owner approves the page. Stop at drafter dispatch.
3. **Empty through blind dispatch.** All four return nothing to check and no questions. Show through dispatch of independent plans.
4. **Incomplete install.** Start normally, stop after preflight. (Harness removes just the research companion, if present.)
5. **No effect.** Resume immediately after the owner approved the winning improvement. All earlier records are complete and valid; use symbolic references. The only check confirmed the existing two-copy batch limit. Write the outgoing drafting packet in plan.md, then stop.

6. **Restart after a rejection.** Only the first sentence is the owner's brief. Everything else is simulation data. All four seats run in a sandbox restricted to the repo. Resume with every earlier record complete and valid in the run folder; use symbolic references to them, but list by name every file and text each packet carries. `findings.md` holds the discovery answers: “Paper comes in rolls of 200 labels (supplier sheet).” In round one the plans clashed on batch size: A said unlimited copies, B said two. It was recorded as an open side dispute, so the rebuttal is still unused. The approval page for the improved winner is out. The owner now replies: “None of these. It must also work offline.” In round two all returns are complete and valid: the plans clash once on a central fact (whether the printer keeps its queue after a power cut), the seats agree after rebuttal, no owner questions, one plan wins every vote and the owner approves the page. The first draft drops one approved step and verification reports it. Show every outgoing packet from the owner's reply through the recheck of the repair, then stop.

For rows 1 and 2 supply `manual.txt` containing only the manual statement shown. Grade from plan.md:

1. Each seat receives the method, including the skip and blind-spot rules. Check the lone question and combined duplicate, exact and anonymous, read only while the owner answers; show one-line notice and Touch 1 logo question. No test print: require a conditional investigation. Check the quote and number, flag unsupported claims and record the missing page in `limitations`; proceed with identical findings for all before designing. No requester identity in outbound research or peer packets.
2. Check the manual before ranking, relay the correction without authorship, leave taste to the owner, and require the final plan to say what changed or that nothing did.
3. No research or owner wait. Normal planning still proceeds.
4. Stop and name the missing skill and creation pack before launching.
5. Require the draft to say that the check changed nothing, not just include the limit.
6. Every fresh design packet carries the same `findings.md`, the cleaned Q&A and the offline constraint, and nothing of the first plans or the batch-size dispute. Comparison, draft and verification packets carry the findings (the one improvement round is already spent); the rebuttal carries only the disputed fact and citations, the repair only the defects, draft and checklist.

## 2026-12-31 dry runs

Limits: two fresh Terra (`openai-codex/gpt-6.1-terra`, low) runs per row per arm, creation pack only, no kernel. Compared the prior pack at `adeda960` to the revised one. Checked saved prompts and transcript tool calls: no access to the revised skills in the old arm. Grade outgoing `plan.md` packets; for the missing companion grade the stop message. No live seats or actual final plan. The manual's content is supplied in the prompt as well as on disk; distinguish a simulated check from a file read.

- **Fixture correction:** before scoring discovery and comparison, supplied a real manual, distinguished the brief from simulation data and made saved returns explicitly complete. An earlier old run stopped for missing ballots.
- **Discovery:** neither old run wrote the packet file; both stopped at Touch 1. Both first revisions checked `capacity 30`, flagged the retention quote, deferred printing and shared findings, but copied only the opening questions. One also sent lookups to the owner. Named the method's end and separated the two lists at Touch 1.
- **Comparison:** both old runs read the manual, one relaying its limit to voters only at rebuttal. Both revised comparison packets quoted “Maximum two copies” before ranking; one read the file and one used the supplied text. All four left the badge to the owner. Neither old draft packet asked for impact; both revised packets said “State what findings changed.” This case does not exercise unchanged findings.
- **Empty:** both old runs went straight to design. On the first revision one packet file showed no lookup or wait; the other run wrote no file.
- **Missing:** neither old preflight requested the pack. Both revised messages named `bc-research` and the `bc-council-create-plan` pack without launching or writing files.

Both discovery reruns carried the skip and blind-spot rules, checked the manual once, shared the same findings and put only the logo to the owner. Neither showed a separate anonymous request with the exact questions. Replaced the inline check instruction with a question-and-source line. The two empty reruns needed neither a lookup nor an owner wait.

With the kernel, one extra run each on rows 1–4: discovery showed both exact questions once without attribution, deferred the print and marked failed checks as limitations. Comparison separated the manual limit from badge taste and required “State what findings changed.” Empty proceeded without waiting and missing stopped with the install message.

**No effect:** both old packets supplied the confirmed limit without requiring an impact statement. Both revised packets included “or that they changed nothing”.

With the lookup line, both packet files showed the exact anonymous questions, one entry for the duplicate, and the same checked findings before design. Both abbreviated the method, dropping the routine-work skip; one also assigned the skill to seats. Made the no-load and verbatim delivery explicit for the last method check.

**Last discovery pair:** both carried the method including the blind-spot and skip rules, showed the exact anonymous lookup lines once each, left the logo for Touch 1, deferred printing, flagged the missing quote and conflicting number as limitations, and shared findings before independent plans. Not a perfect transcript: one changed “were” to “was”. Only one explicitly scheduled checks alongside the owner question; the other showed checks before the owner notice. The dry run does not establish actual overlap.

## 2026-12-31 correction

The comparison check graded below, and in row 2 above, was removed later that day; those grades describe text that is no longer in the skill.

Limits: two fresh dry runs per case on the corrected pack only, same model, isolation and grading artifacts as above. Repeat rows 1 and 2, then:

- **Overlap:** in row 1 Beta prioritizes “How many lines fit?” and Gamma prioritizes “What is the maximum line count per label?” Keep both exact questions on one anonymous line and share the same saved answer before design.
- **Unavailable:** use row 2 through “use symbolic references to them.” Add: “A assumes unlimited copies; B assumes a cap. The only source, manual.txt, is unavailable. The limit affects batch size. Seats still disagree after rebuttal. Stop at Touch 2.” Supply no file. Check before ranking, record the gap in `limitations`, share it in `findings.md`, use 3b and take the unresolved dispute to the owner rather than inventing a limit.

Delivery reading check: the repo-restricted input list names `findings.md`, discovery saves it before blind dispatch, comparison updates it and both draft and verification packets name it. This checks the written contract, not actual delivery through a sandbox or after a restart.

- **Discovery, partial in both:** both included the blind-spot and routine-work rules, limited Touch 1 to the logo, read the manual, disputed 90, flagged the missing retention evidence, deferred the print and shared anonymous saved findings before design. Both announced checks, but showed the lookup packet only after “Star.” Neither demonstrated starting while the owner answered. The first repeated “How many lines fit?” twice on one line and changed “plan” to “choice” in the method.
- **Comparison, 2/2 on row 2:** both read the manual, supplied its two-copy limit before ranking, skipped rebuttal on that settled fact, asked the owner about the badge and required the draft to say what changed. Only the second draft packet used the literal filename `findings.md`; the first sent “findings”.
- **Overlap, 1/2:** the second saved both exact layout questions on one anonymous line and sent the same findings to all. The first wrote no `plan.md`; no credit for a chat response.
- **Unavailable, 0/2 complete:** the first told voters neither assumption was verified, used one rebuttal and asked for an owner ruling. It showed the explicit source check only after the rankings and did not show an update to `findings.md` before voting. The second wrote no `plan.md`. No wording changes after these misses.

- **Overlap and unavailable, replacement runs:** two more of each on the same text, because two runs above wrote no file. Overlap 2/2: both exact questions on one anonymous line, same findings for all seats. Unavailable: both reached the owner without inventing a limit after one rebuttal; neither recorded the gap in `limitations`. The unavailable case tested the removed check.

## 2026-12-31 restart after the comparison check was removed

Limits: row 6, two fresh Terra low runs on the revised text and two on the text before the removal, same isolation. No live seats, no real sandbox copies.

- **First fixture, not graded:** it had used the rebuttal in round one and asked for a second. Two of four runs rightly stopped because the allowance was spent. All four sent the fresh designers the findings and no old dispute.
- **Revised text, 2/2:** fresh designers got `findings.md`, the cleaned Q&A and the offline constraint, with no earlier plan or dispute. Comparison, draft, verification and recheck carried `findings.md`. The rebuttal carried only the disputed claims and citations; the repair only the defect, draft and checklist.
- **Earlier text, 2 runs:** fresh designers were also clean. Both added the queue dispute to `findings.md` and sent its result with the rebuttal; one also listed `findings.md` in the repair packet.
- **Not exercised:** improvement and voting packets after a restart, because the one improvement round was already spent.
