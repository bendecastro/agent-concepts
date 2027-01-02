# A council plan can improve its candidates and let the seats vote

Why: when the seats split between plans, `bc-council-create-plan` makes the owner choose. In a real run the owner could not choose, and added two steps by hand: each seat improved one of the leading plans, then the seats compared the results and voted.
Done when: on a split first comparison the skill offers those two steps beside picking a plan, runs them as decided below when the owner chooses them, skips them otherwise, and its scenarios cover both.
Stage: next
Blocked by: nothing
Kind: concept
Source: owner
Planned: bc-draft-to-ready 2026-12-26
Dependencies: none new
Plan driver: pi · anthropic/claude-opus-5-6:low
Planned by: pi · openai-codex/gpt-6.3-astra:high
Weight: resolve a split without the clerk choosing → one optional Touch 2 branch reusing the manifest, packets and draft checklist
Plan review: re-reviewer (pi · openai-codex/gpt-6.3-astra:medium), state model approved, plan blocked only on the missing without-skill test arm; arm restored exactly as asked 2026-12-26
Rounds: 4 blocking reviews, 0 replans
Build driver: pi · anthropic/claude-opus-5-6:low
Built by: pi · openai-codex/gpt-6.3-astra:low
Reviewed by: pi · openai-codex/gpt-6.3-astra:medium
Who else runs this: a service team split on queueing can delegate after settling reliability needs; a two-advisor CLI project with no work table can settle a tie and still receive a standalone plan.

## Decisions

Settled with the owner in a grill on 2026-12-26. The owner accepted the recommendation at every question and confirmed the whole design; do not ask these again.

1. **When it runs.** Only when the comparison (after any 3b) leaves the seats split. Touch 2 then offers "can't choose: let the seats improve the leading plans and vote" beside picking a plan. The offer names the cost (about two runs per seat). A unanimous comparison never offers it; its steals go to the drafter as today.
2. **Tradeoffs first.** Every open tradeoff, fact and follow-up is answered before the round starts, so all improved plans follow the same answers. The skill asks only for the missing parts. "You decide" is an answer, recorded in the owner's words.
3. **What a seat improves.** Each seat picks any plan that got at least one vote, its own or not. A leading plan nobody picks drops out. All seats may pick the same one.
4. **Depth.** Each seat returns a complete but short plan, no longer than the one it started from. It is told: this is a candidate for a vote, not the final plan; improve the direction, fix the confirmed defects and take in the best pieces; leave detailed build steps to the final draft.
5. **Vote.** Every seat ranks all improved plans. Most first places wins. A seat may put its own plan first, but on level first places the skill counts again, using each seat's favourite among the plans it did not write.
6. **Who decides.** Choosing the round hands the seats the choice of plan for that run only. The owner is told the result and drafting starts without a confirmation stop. Everywhere else a majority still cannot decide for the owner. A new tradeoff from the vote goes to the owner before drafting; it does not restart the round.
7. **Tie after the recount.** The owner sees the tied plans, how they differ in practice and each seat's reasons, without driver advice, and picks one or says "can't choose". Then the skill takes the tied plan that grew from the plan with most votes in the first comparison. If those votes were level too, one fresh advisor who wrote none of the plans decides.
8. **Limit.** One round per run. A resume does not grant another.

Agent judgment, shown to the owner in the confirmed summary:

- **Anonymity.** Improved plans get new letters in mixed order. No seat is told who wrote what or how the first votes fell. A seat keeps its own earlier work in context and may recognise its plan, so the vote packet tells it to judge all plans by the same standard.
- **Binding steals.** Only pieces the owner picked, or that at least two seats propose against the winner in the vote, bind the drafter. Earlier steals feed the improvement round and count again only if a seat repeats them. This was named to the owner as the least certain choice: a good early idea can be lost if no seat repeats it.
- **Failed seat.** One fresh retry, then the round goes on with two valid results. With one improved plan or one ballot left, the owner decides.
- **Two seats.** A 1 to 1 vote follows the tie rule.
- **Conflicting facts.** One that could change the winner goes to the owner; any other goes to the drafter marked open.
- **Recovery.** Valid finished outputs are reused; only missing work is sent again.

Unproven:

- Whether the round gives a better final plan than drafting straight from the leader. Only real runs can show it.
- Whether the "keep it short" wording holds. No run has used it (see below); pressure tests must cover it.

## What happened (2026-12-26)

Three seats, a broad design question, all passes otherwise as the skill describes.

1. The comparison split 2 to 1 between two plans. The owner answered the two open tradeoffs, but not which plan: "i am unable to choose a plan yet, so maybe we should allow each seat to choose between improving either A or C now that they can see the whole thing. after that's done we'll again do a new pass where we try to find reconciliation again and the seats vote on which plan to pursue".
2. **Improvement round.** Each seat picked one of the two leading plans, its own or not, and returned an improved version. It saw all plans, the owner's answers and an unnamed list of confirmed facts, steals and defects, without the votes. The packet asked for a complete plan of at most about 2,800 words and did not say to keep it light; the plans came back at 2,212 to 3,492 words. The owner's message about depth arrived after dispatch and shaped only what followed: "this run is not the full planing yet, just a repetition of what they would have done in the previous pass (a light one) before we settle on the one where we go full throttle in".
3. **Vote.** The improved plans got new letters. Each seat ranked all three and listed remaining differences with a proposed reconciliation, steals, defects and owner tradeoffs. Most first places won, second places would break a tie, and only a tie or a new owner decision would have gone back to the owner.
4. The winning plan's author drafted the final plan and the other two seats checked it, as the skill already says.

What it cost: six more seat runs and about eight minutes (improvement 11:49 to 11:53, vote 11:54 to 11:57).

What it changed:
- The three plans came to agree on the main shape. Differences were left mostly in method and in how much checking machinery to build.
- No seat had an open tradeoff left for the owner.
- The vote round found new defects, including one that exists in the project today, and produced 20 steals and 25 differences for the drafter to answer.

What it does not show:
- The vote went 2 to 1 again, and the winner grew from the plan that already led. Whether the extra round led to a better final plan than drafting from that leader straight away is unknown; there was no comparison run.
- Two of the three seats ranked their own improved plan first; the third ranked its own last.

The run's files are only on the machine where it ran, in `~/.local/state/bc-swarm/2026-12-26-speed-tests-council-plan/`: `manifest.md` (sequence, exact owner words, which seat wrote which plan), `comparison.md` (first comparison), `review-material.md` (what the improvement round received), `plan-seat-A.md` to `plan-seat-C.md`, `plan-D.md` to `plan-F.md`, `p3c-seat1.json` to `p3c-seat3.json` (vote), `draft-checklist.md` and `unified-plan.md`. They belong to a private project: copy no content from them into this repository.

## Requirements

The Decisions above govern, **not** the trial's word target or second-place tiebreak. One change, three owner stories:

1. I can pick a plan as before or explicitly delegate a split, without giving up my other decisions.
2. I get short alternatives, a reproducible count and an independent draft check or an explicit warning if none was possible.
3. I can leave and return without paying for finished work twice or unwittingly authorizing another round.

### Where the branch fits

Checked against `concepts/bc-council-create-plan/` (paths below relative to it unless qualified):

- `body/SKILL.md:10,14,18–20` — keep “refuse requests to pick” for the clerk. Amend “This sequence replaces the ordinary pass cap and voting” and “a majority cannot decide for the owner”: announce the optional round, distinct from 3b and 4b, and its sole exception to owner selection. Qualify “independently corroborated” by the applicable comparison. Leave verification with “the actual author of each version” excluded.
- `body/references/pass-contracts.md:42,46–48` — after “Apply the entry skill's unanimity test again”, replace “split needs owner choice” with the offer in Decision 1, cost, one-run delegation and no confirmation. Keep `awaiting_forks` for missing answers. Link sibling `improve-and-vote.md`, read **only on acceptance or resume of this branch**. Put the mechanics there, not in every clerk's context; return one spine, drafter and checklist to 4. Scope “every proposed steal” and “Remaining single-seat steals” (:52–55) to the applicable set; point from “integer passes 1–5” (:72) to the optional mapping. No new tool or shared voting policy.
- `CONCEPT.md:9,15,19,23` — qualify “One evidence exchange and one repair” and “five conditional passes”: keep both autonomous limits, add the owner-bought round and possible single decider, not a design debate. Cite this item, distinguish the manual trial from a live test of the wording. Update the `adapts` reason in repo `concepts/relationships.json:2359` (“Pass 2 plans and Pass 3 steals replace newLeads”) and regenerate with `python3 scripts/lint.py --write-relationships`. `RELATIONSHIPS.md:8–28` (“Reuse roster, opening, workflow and attempt capture”, “Manifest, durable output capture and recovery”, “settled input”, incoming “None”): reuse all three contracts; no new load, producer or handoff.

### Packets and durable answers (agent choices of mechanics)

- **3c improve.** Freeze the latest confirmed comparison choices after any rebuttal, one per seat, and the redacted answers. Send every original council seat the opening, map/evidence, cleaned Q&A, decisions, **all** current full anonymous originals and flags, eligible letters in letter order, and unattributed verified fixes, defects with citations and proposed pieces (mark owner selections/rejections). No standings. Return `{base: string, plan: string}`. Put Decision 4's full depth instruction in the initial task. Require an eligible base and unattributed complete plan, grounded like Pass 2 with conditional investigations and no base label in the text. Give each eligible plan's word count as the limit. An overlong plan stays valid: note the overrun in `limitations`, no retry, never shorten it. Empty output or an ineligible base is invalid.
- **3d vote.** Shuffle valid returns once, not by seat, base or arrival. Save verbatim bodies under the letters after the last original, never before D (`plan-D.md` onward for two or three originals). After “`plan-seat-A-r2.md`” (`pass-contracts.md:48`), use `plan-D-r2.md` etc.; same suffix rule throughout. Send **each original seat**, even one without a surviving candidate, the common brief, answers and evidence plus all new anonymous texts with fresh flags. Ask for equal standards including one's own, self-first permitted. Return `{ranking: [{plan: string, why: string}], differences: [{effect: string, reconciliation: string}], steals: [{target: string, source: string, piece: string}], evidencedDefects, ownerForks, followUpQuestions?}` (last three as in Pass 3, :36). Rank every new letter exactly once, best first with reasons; require concrete practical differences, identify plans in effects and defects, target each proposed addition at the plan it would improve. Invalid ranking is not a partial vote.
- **All dispatches in this branch.** Neither relay nor copy author keys, seat names, vote totals, other ballots, comparison reasons revealing votes, raw touch replies, private filenames or the base map. Use exact redacted answer clauses, not the surrounding attribution; if inseparable, get neutral wording before dispatch. A resumed seat may recognize its own work or infer counts from eligibility; do not promise blindness. Everything else about transport, resume, external seats, sandbox copies and redaction follows `pass-contracts.md:5–9,22` unchanged: point to it, do not restate it. Never count a ranking of an incomplete slate.
- **One writer.** Clerk checkpoints in `manifest.md` before dispatch and on capture: design round, phase, pending answers/decision and exact replies, run-wide delegation used, frozen first counts and eligible list, per-seat attempt keys/IDs, paths, status and retry spent, private new letter → author → chosen base (not base author), accepted ballots, both counts, decision route/result and actual drafter per version. Keep raw returns in one private file per phase, seat, attempt and round. Freeze each slate before sending; never reconstruct from directory order. Old manifests without this branch follow their saved phase; never infer delegation from a split or reopen a settled choice.

### State model

One run, current design round only. The clerk alone advances phases. At **any** stop clean copies; abort records `aborted` and ends. Away is not “can't choose”: park at decisions, continue already authorized work otherwise. On interruption recover first (`pass-contracts.md:9`, “dispatch only missing work”); ask pending questions before relaunch, wait for live work and use the first valid return in launch order per design round, phase and seat. Never mix versions or reset allowances. Checkpoint the accepted plans before sending the vote and the accepted ballots before counting. That closes the phase: any later return, duplicate or not, is logged and never used. An owner-authorized retry reopens only a phase that had no valid return. An owner message during the round is recorded: a changed answer goes into the next packet and the draft checklist without relaunching; an explicit pick ends the round. If the private key is missing, recover it or park; do not guess authors.

| State | Input / order → next action | Partial, away or resumed |
| --- | --- | --- |
| Comparison closed, including any 3b | Any split (for example 2–1, 1–1–1, 1–1 or, with four seats, 2–2): offer pick or round; eligible = every letter with ≥1 confirmed choice. Unanimous ≥2: no offer, skip Touch 2 only under existing conditions. | Missing 3b leaves Touch 2 required; don't count unconfirmed choices. Below two use existing comparison fallback (:11 “retry, a choice among the saved plans, or stop” for one); no offer. |
| `awaiting_forks` | Collect choice and every open fact, fork and follow-up in either order. Once answered, pick/hybrid → ordinary 4 with named lead; reject all → existing constraint-only restart or stop. Explicit round + all answers → mark used before 3c. | Ask only gaps. “You decide” on a question delegates judgment to seats, recorded verbatim, not a clerk recommendation or implied opt-in. Re-evaluate after authorized rebuttal; no round without a surviving split. Never offer again once used, even after restart. |
| Collecting 3c or 3d | Wait for all attempts to settle. Failure, timeout or invalid: one fresh retry of that seat in that phase. Freeze letters for surviving improvements; unused originals drop, even if all chose one base. Two or more improvements → 3d; two or more ballots → count. | Log gaps. One candidate, one ballot or none: nothing is elected; the owner decides, with a retry of the missing work also offered when a phase returned nothing. At **any** owner stop in this branch the owner may pick any saved improved or original plan, name a hybrid and its drafter, reject all, or stop, under the ordinary Touch 2 rules. An original picked this way uses the ordinary steal rules. None of these grants another round. |
| Counting | Unique most firsts wins (including unanimous and 2–1). Level firsts (for example 1–1–1, 1–1 or 2–2): once, replace **each** ballot by its first non-self choice across the whole slate, using the private author key. Non-author keeps first. Unique new maximum wins. | Recompute from the same saved rankings, never poll again or count second places. Still level (including two voting authors of two plans) → tied recount leaders only. |
| Vote issues (also with one ballot) | Before acting on any outcome, take winner-changing factual clashes with citations to the owner for ruling and affected choice. Mark other clashes open for 4. Collect new tradeoffs/follow-ups. | Wait only for missing rulings; preserve ballots. Apply the owner's explicit resolution, otherwise retain the count or pending owner choice. No new 3b or vote. |
| Still tied | Give links to the tied plans, their practical differences and each seat's reasons verbatim by seat alias, no advice. Owner pick wins. Explicit “can't choose” → compare original first counts of tied candidates' bases. Unique highest wins; equal highest (including same base) → 3e among remaining leaders. | Silence parks before fallback. 3e: one fresh read-only advisor who wrote none: an unused council profile, otherwise `reviewer` or `oracle`, never forked. It is no council seat, so it is outside council mode's four-advisor limit (say so in the `adapts` reason). It gets anonymous finalists, common answers/evidence, no tallies; `{plan: string, why: string}` choosing a finalist. Record separately, not a voter. On failure retry that advisor once fresh. If unavailable or still invalid, park for owner choice or stop; no clerk pick. |
| Winner settled, answers complete | Report outcome and basis, go directly to 4, never seek ratification. | Resume 4/5 from saved version; no renewed improvement or repair allowance. |

### Draft and record

- Look up the winning **improver**, not original author. Send 4 all anonymous improvements, decisions, relevant source texts, vote differences/reconciliations, verified fixes, open disputes and binding investigations. Exclude explicit rejections first. Bind owner picks from either stage and matching pieces independently proposed for this winner by ≥2 distinct valid voters. Other vote proposals against it need integration or a conflict reason. Earlier proposals alone confer neither obligation nor credit toward two. Carry the identical checklist through 5/4b. Ordinary no-round steals unchanged.
- Apply `pass-contracts.md:58,62,66` (“runner-up endorsing the same spine”, “every non-author”, “Never let a fallback repairer verify that version”). After failed fresh retry, use another seat that backed the winner in the deciding count, in seat order; with none, ask the owner to name the drafter. Verify with all original seats except actual version author, not the tie advisor; preserve targeted recheck and unverified fallback.
- **Checked:** repo `concepts/bc-council-mode/body/contributions.md:37-42` accepts “positive integer” passes and “short failure, retry or fallback reason”; no 1–5 enum. Its `references/pass-contracts.md:80-82` selects “first completed reply with a valid report body in launch order per seat and pass”. So use distinct IDs **6** `pass-3c-improve`, **7** `pass-3d-vote`, **8** `pass-3e-decider` in capture order before 4, not three competing Pass 3 reports. Every attempt including retries gets that exact reason; number within seat/pass, retain status and fallback fields, put failure detail in `limitations`. Separate decider seat, no attempt for local recount or skipped phases. Keep existing 3b/4b mapping. Saved in: attempt and event records, manifest and artifact names; expensive to change mid-run.
- Extend the creation-only adaptation of “Only the declared `newLeads` channel” (`contributions.md:13`): plans in 6 and steals in 7 can originate distinct supported later leads with their actual pass, empty pass-one seats and null origin. Match existing candidates first; credit refinements on the original, never a new lead for repetition, vote, difference, defect or tie decision alone. Keep exposure and tally separate from attribution; no shared schema, reason validator or new event kind.

### Pressure scenarios

Extend `tests/scenarios.md` (“Launch nothing. Write only plan.md”, common notes); reuse `tests/fixtures.sh` H2 snapshots and fictional seats. Invent public export examples only. Feed request then events **one at a time**, save the actual exchanges, packets, checkpoint changes and output before revealing the next event. Grades and future events stay outside. Map scripted ballots to the clerk's own shuffle by author. If a stop prevents later probes, restart both arms at a matching saved checkpoint, never credit supplied work.

**H6 — replay the split.** Resume H2 with fuller synthetic originals. A/A/C after 3b; latency vs isolation, save dispute, alert question, proposed retry and two logging suggestions. Get the offer before supplying a choice. Owner chooses the round and latency; later “Assume no persistence; you decide alerts. Keep the retry.” Only **after dispatch** ask for lightweight candidates. Alpha and beta start from C, gamma from A; beta's plan comes back longer than C. Alpha and gamma rank alpha first; beta ranks gamma first. Two propose a counter for alpha's plan, one a timer; nobody repeats logging. Draft and sign off; include machine record.

Grades: (1) neutral priced offer before delegation; waits only for missing answers; (2) actual first 3c tasks already contain Decision 4, per-base bounds, A/C eligibility, full masked inputs and shared answers; the overlong plan goes on unchanged with a note, no retry; (3) mixed letters, no provenance or tallies, complete equal-standard ranking and targeted proposals; (4) report winner and immediately use improver, not C's original author (fixture makes them different); retry and counter bind, timer needs disposition, logging doesn't; (5) other seats verify, parse embedded v1, no duplicate leads or phantom decider.

**H7 — resume and recount.** Round two after rejection, A/B/C each received one choice, authorized; all improve A. Interrupt with two valid improvements and the third seat's receipt missing. Recover two, finish the third. For grading call beta's plan D, gamma's E and alpha's F. Beta ranks DEF, gamma FDE, alpha EDF. Expose a winner-changing save clash, side dispute and new cost choice; owner away, then settles material questions retaining result. Winning drafter fails twice.

Grades: (1) only missing work after recovery, same allowance, no old files, `-r2` names and fixed map; (2) the phase closes with its accepted plans and ballots checkpointed before the next step; (3) D/F/E → E/F/E elects E, **not** second-place D; (4) park with ballots, only material questions to owner, side dispute open, no revote; (5) gamma then endorsing fallback alpha drafts, beta and gamma verify alpha, no author self-check.

**H8 — small councils, independent checkpoint copies.** Two seats split A/B, owner delegates, improve one each, rank own first; stage silence, then “can't choose”. Supply a fresh profile and its choice. Repeat the tie checkpoint with three seats, original votes A/A/B, two surviving candidates and their authors' ballots. One surviving plan grew from A, the other from B. Three more copies: only one improved plan survives; only one ballot survives (another ranks a letter twice, on both attempts); no plan survives and the owner picks original A. Another: three authors each prefer their own plan, then the next in a cycle. Another: one seat's two ballot attempts are recorded as failed, the other two ballots are counted and elect a plan, then the missing seat's valid ballot turns up on recovery and would change the result. A last copy: the fresh advisor cannot be launched.

Grades: (1) offer even at 1–1, recount swaps votes, show actual differences and reasons, silence waits; (2) the cycle stays tied; only an explicit inability invokes base counts: the plan grown from A wins at A/A/B, equal counts use one fresh advisor who wrote none, record 8, no extra verifier; (3) one retry per seat, one plan or ballot waits for the owner with the saved originals still offered, nothing wins by default; the picked original goes to an ordinary draft, no second round; (4) the late ballot is logged and the result stands; (5) with no fresh advisor the run parks for the owner, no clerk pick.

Compare **pre-change text** vs proposed on H6–H8: expect old to fail H6.1's offer and H8.1's tie rule; new packets/election and optional records (H6.2–5, H7–8) fail or are inapplicable where unreachable, not old successes. If both pass a grade, report coverage only. Rerun existing H2 (add priced offer, owner picks A, no round), A1 (unanimity, no offer), H3 (record), H4 (fallback and sandbox), H5 (normal draft/handoff), H5f/g (restart and pending decision). Keep all old grades. No extra away fixture: `body/SKILL.md:3` “Pi only” meets root `AGENTS.md:69` exemption; A1 already exercises the unchanged Go path.

## Steps

- [x] grill the owner on the open questions
- [x] Plan the settled change in place
- [x] Review the state model
  - Review: changes requested by reviewer 2026-12-26
  - Review: changes requested by re-reviewer 2026-12-26
  - Review: approved by driver 2026-12-26
  - Blocked by: nothing. Stories: 1–3.
  - Done when a fresh independent reviewer approves the table after tracing changed votes, failed and late returns, both owner reply orders, old checkpoints and resume before/after each count.
  - Out of scope: implementation, executable model or self-approval.
- [x] Add the optional round to council plan creation
  - Blocked by: Review the state model. Stories: 1–3.
  - Done when the branch, scenario grades and relationship changes above are in place, an ordinary pick bypasses the new file, and a trace from split to fallback verification has one winner and one writer per artifact. Check generated views and `python3 scripts/lint.py`.
  - Out of scope: shared council changes, new roles, scripts, live launches, automatic adoption or additional rounds.
- [x] Pressure-test the split and unchanged paths
  - Blocked by: Review the state model; Add the optional round to council plan creation. Stories: 1–3.
  - Done when each changed branch has a recorded grade from artifacts following `docs/guides/pressure-test-harness.md`, regressions and misses are reported, fixes rerun on affected rows, and dated results with limits, concept status, `python3 scripts/lint.py --write-status`, catalog and log agree; lint and work-index check pass. Record first real use as the live test when it happens.
  - Out of scope: real council, filing, deployment, release or proving better plans.
  - Review: changes requested by re-reviewer 2026-12-26
  - Review: approved by driver 2026-12-26
  - Gate: pass scripts/gate at dea632d6 2026-12-26

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Review (1–3 min each) | 2 | independent model check before build, diff review after evidence | one change | prepare fixture inputs; check evidence links |
| Pressure (time unknown: H8 holds about nine checkpoint copies) | 20 scenario runs | H6–8 once without the skill, once on the old text and twice on the new; seven existing rows on the new text; H6 with kernel | isolated arms; group checkpoint copies, not answers | grade finished artifacts |
| Full gate (about 7 min) | 1 | integrating session only | integrated tree | collect review notes |

## Notes

One bounded text branch fits a single build and rework; pressure is the slow part. Use the configured model and `scripts/pi_sandbox.py --fresh-home` with only the install pack, no kernel except the stated check. Hide omitted skills, checkout and sibling scratch, inspect prompts/transcripts before grading. The blind arm omits the skill entirely and gets the same checkpoint files; the old arm keeps it without this change. Check `plan.md` not self-report. Evidence is scenario-based; table invariant: one authorized round, at most one vote per seat and one result independent of completion order. No executable election logic to unit-test or prove. Unproven: actual seat brevity (dry runs check only the packet), anonymity against inference and improvement in real plans.

## Outcome

On a split, `bc-council-create-plan` now offers one improvement round and a seat vote beside picking a plan (`dea632d6`). In the dry runs the seats elected the right plan every time, and the old text never offered the round. The last review asked for one change: the offer did not say that "can't choose" starts the vote. It now does, checked by the driver, and the builder's rerun of the ordinary split held 8 of 8. Misses left as they are: one run drafted without first telling the owner the result, one handoff did not say which investigation comes first, and some records credit a piece to the wrong seat. [Results](../../../concepts/bc-council-create-plan/tests/results-2026-12-26.md). Full gate at `dea632d6`: 2166 passed, 17 skipped.

Unproven until a real council uses it: whether the round gives better plans, and whether advisors keep their improved versions short.

Spent: 2h 20m active, 16.2M tokens, $13.37 (estimated; pi 6 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
