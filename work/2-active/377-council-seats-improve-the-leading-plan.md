# Council seats settle a split themselves by improving the leading plan

Why: on a split, `bc-council-create-plan` waits for the owner to pick a plan. The owner would rather let the seats settle it, and wants every seat to build on the same leading plan, because a model other than its author may do better with it.
Done when: a split never waits for the owner to pick a plan. The seats vote again once the owner has answered the open questions, all improve the leading plan while they still disagree, and vote on the results. Ties settle without the owner, who sees each result and can step in at any time. The scenarios cover each route.
Stage: next
Blocked by: nothing
Kind: concept
Source: owner
Planned: bc-draft-to-ready 2026-12-26
Dependencies: none new
Plan driver: pi · anthropic/claude-opus-5-6:low
Planned by: pi · openai-codex/gpt-6.3-astra:high
Weight: no owner ballot and one comparable trial → reuse one ranking, one count, one manifest and the seat profiles; no vote service or new schema
State model: see Requirements, State model
Plan review: independent reviewer 2026-12-26 (pi · anthropic/claude-opus-5-6:high): state model approved once three gaps are closed (no way out below two results, which rankings count, second tie); shorter resume rules, 10 test sessions instead of 19
Rounds: 1 blocking reviews, 0 replans
Build driver: pi · anthropic/claude-opus-5-6:low
Who else runs this: a service team settles a reliability question before voting; two CLI maintainers’ advisors can break a tie without a tracker or a results file.

## Decisions

Settled with the owner in a grill on 2026-12-26, and confirmed as a whole. Do not ask these again. They replace decisions 1, 3, 6 and 7 of item 360-council-plan-improvement-round-and-seat-vote; its decisions 2, 4, 5 and 8 stand.

1. **Second vote.** After the owner answers the open questions, the seats vote again on the original plans, now knowing the answers. The leader of that vote is the plan everyone improves.
2. **When the improve round runs.** Only while the seats still disagree. If they agree, in the first ranking or in the second vote, the leading plan's author drafts straight away, as today.
3. **What a seat improves.** Every seat improves the leading plan, including its author. No free choice of plan.
4. **Ties, in the second and in the final vote.** Recount without anyone's vote for their own plan. If still tied, one fresh model outside the council reads the tied plans without names and picks one. The owner is not asked.
5. **What the owner sees and controls.** The first choices appear beside the open questions, without asking for a pick. After each later vote the owner gets one short message with the result and the reasons, and nothing waits. The owner can name a plan or say stop at any time, and that overrides the vote. The council still waits for answers to open questions.
6. **Trial.** The round where every seat improves the plan is on trial. Item 378-decide-the-council-improve-round-trial holds the rule for keeping or ending it. Each council must therefore leave a lasting note of who wrote the leading plan and who won, because run folders are deleted.

Agent judgment, shown to the owner in the confirmed summary:

- **Full rankings.** In the first comparison and the second vote each seat ranks every plan instead of naming one. Why: a recount without own votes needs a second place.
- **No pointless second vote.** If nothing was asked of the owner, the first ranking counts.
- **Where the note goes.** In a private file on the owner's machine, because councils also run in private projects. The public skill must work for people who have no such file.
- **For everyone.** This changes the public skill, not a private variant.

Unproven:

- Whether a seat other than the author ever wins from the leading plan. In the only two improve rounds so far (2026-12-26, seats free to choose the plan) the winner was both times the author's own improved version, and in neither did all three seats improve the same plan.
- Whether the round gives a better final plan than drafting from the leader straight away.

## Requirements

Owner stories: (1) answer only substantive questions and follow the result without ratifying it; (2) step in or resume without losing the answers, buying another round or letting the clerk pick; (3) compare the two authors after cleanup without exposing a project.

### Exact replacements

Paths below are relative to `concepts/bc-council-create-plan/` at `00308200`. Replace the indicated lines, not the surrounding headings. In-memory substitution projects **3,577 words** (692 entry, 2,080 packets, 805 vote) against `wc -w` 3,670 (729, 2,089, 852). `body/SKILL.md:18` still says “Only explicit delegation lets seats choose”; `body/references/pass-contracts.md:36,48` returns “spineChoice” and asks “Pick a plan”; `body/references/improve-and-vote.md:19,37` says “Choose any eligible base” and “Wait.” Those are the only creation rules for this choice. Keep the clerk, not a second decision-maker.

**`body/SKILL.md`** :10 replace “At either owner touch … decisions.” with:

```md
Refuse to pick; relay seat reasons neutrally.
```

:14 replace “Announce roster … repair.” with:

```md
Announce roster, contexts and limits: after a split, one more vote if questions arise; if still split, one round per run where all improve the leader and vote (about two runs per seat), separate from rebuttal and repair. The owner can pick or stop anytime.
```

:18–19 replace steps 3–4:

```md
3. **Comparison.** All rank all plans. Use at most one autonomous 3b for spine clashes. Show first choices with outstanding questions; wait for answers, never a pick. On a split or shortfall follow [the vote](references/improve-and-vote.md); read it also before resuming from 3 onward.
4. **Unification.** The chosen original's author, winning improver or named hybrid drafter integrates the checklist, preserving investigations. Save verbatim as `unified-plan.md`.
```

**`body/references/pass-contracts.md`** :9 replace “Re-ask pending questions before any relaunch” with “From 3 onward apply the vote file's resume rules first. Re-ask remaining questions before relaunch”. :11 replace “For passes 1–3” through end (currently “With only one comparison, offer … a choice”) with:

```md
In 1–2 continue with ≥2 valid returns; at zero offer retry or stop, at one show partials and ask to proceed degraded or stop. On approval copy a sole plan verbatim to `unified-plan.md`, label `degraded single-seat fallback`, peer-unverified, skip 3–5 and finish normally. From 3 use the fallbacks below.
```

:21 “Call seats only … refuse to pick.” becomes:

```md
To the owner call seats only `Seat 1`, `Seat 2`, … even in refusals, except for the private closing result.
```

:34–50 replace comparison body, 3b and Touch 2:

```md
Check references even on resume. Send full anonymous plans by path or in-task with separate broken `file:line` flags. Rank every letter once with reasons, best backbone first, same standard including self; self-first allowed. Target compatible additions. Give cases for irreducible tradeoffs and only new owner questions.

`{ranking: [{plan: string, why: string}], steals: [{target: string, source: string, piece: string}], evidencedDefects: [{claim: string, citation: string, impact: string}], ownerForks: [string], followUpQuestions?: [string]}`

Freeze each slate before dispatch. Wait for live work. Seal the first valid ranking per seat in launch order before counting; log but ignore late returns. Never count truncated slates or invalid rankings; retry once fresh as for failure. Broken sole evidence stays unverified; uncontradicted resolved citations give verified fixes. Keep both claims and citations for clashes; mark non-spine ones `open side dispute`.

### 3b — factual rebuttal

Only for spine clashes, even alongside splits or forks, send all seats just disputed facts and citations for one autonomous exchange with their comparison context. Return `{facts: [{claim: string, citation: string}], ranking: [{plan: string, why: string}]}` replacing the whole ranking, never owner decisions. Only agreement between clashing seats resolves a fact. Exclude missing or invalid confirmations. Keep fixes, forks and follow-ups.

### Touch 2 — awaiting_forks

Show latest confirmed firsts and reasons by alias alongside verified facts, disputes, forks with cases, follow-ups and steals verbatim. With no questions, report firsts and proceed. Never solicit a pick. Wait only for missing tradeoffs, spine rulings and follow-ups, even after “approved”. Record cumulatively; “you decide” delegates that question to seats. Confirm conflicts with recorded decisions. For disputed facts allow a ruling or one authorized extra 3b; reassess with answers intact. Steals need no answer.

After answers: an explicit choice controls; otherwise unanimous firsts (≥2) go to 4. For splits or fewer votes follow [the vote](improve-and-vote.md).

**Interrupts throughout.** Stop takes priority: abort, report saved draft path if any, no handoff. Enforce new restrictions immediately. Log changes for next packet and checklist. An explicit current saved plan or hybrid (require named drafter) supersedes selection, not outstanding questions. Clarify ambiguous references. Before, during or after a phase, skip or cancel obsolete work where possible; preserve findings already captured, log but ignore superseded returns. With a pick and answers go to 4, skipping further selection; if already drafting or checking that choice, continue. Version any replacement draft and verify anew. Reject all: ask what must change or whether to stop. Restart 2 fresh with opening, cleaned Q&A and only new constraint, no earlier designs or disputes. Preserve history, advance round (`plan-seat-A-r2.md` etc.), refresh sandbox. Never restore spent allowances.
```

:54 replace “Send full anonymous plans … repair:” and :56–57 (the two steal bullets) with:

```md
Send full anonymous plans, cleaned Q&A and decisions without attribution. Use this same checklist for draft, verification and repair:

- Winning spine and owner decisions. Quote proposals verbatim without advice. Exclude rejections first. Bind owner selections from any stage and pieces independently proposed for this winner by ≥2 distinct valid voters. Integrate or cite a seam contradiction.
- Originals: all comparison steals (including second vote); improvements: only final-vote steals targeting winner, plus owner selections. For a hybrid take the union for its chosen parts. Earlier proposals alone never bind improvements. Integrate remaining applicable pieces or give one-line conflicts.
```

:60 replace “After failed fresh retry … name a drafter.” with:

```md
After failed fresh retry use another backer in the last effective count for that slate, in seat order, else ask for a drafter.
```

:74 replace “Use council mode's …” through EOF:

```md
Use council mode's `contributions.md`. List attempts in capture order, numbering within seat/pass: 1–5, including 3b as 3 `pass-3b-factual-rebuttal`, repair/recheck as 4/5 `pass-4b-repair`, plus vote-file passes. Keep exact reasons, simulation notes in `limitations`. Explain designs start in 2: `pass1_seats: []`, `pass1_origin: null`. Keep earliest `later_lead` per independent seat/candidate with ID and actual pass for distinct supported plans (2,6) or steals (3,9,7). Match existing rows first; refinements and verification defects are events there. No lead for repetition, vote, difference, defect or tie decision alone. Move orphan events to affected candidates; remove rows without leads.

**Private close, including standalone or abort, not pauses.** Always tell the owner `Leading author: <profile>; winning version: <profile>` using seat profiles (direct original: same author twice; no election or no single author: none where absent; unavailable: unknown). Once improvement starts report that base and the final election, not a later override, restart or fallback drafter. State any different actual choice separately. Never publish profiles or put them in packets.

For this result only, if present read `~/.config/agent-concepts/overlays/bc-council-create-plan.md`. Only if it names a permitted private results file outside repositories and shared temporary storage, append one JSON line there at close: `{"run":"<opaque UUID>","leader":"<profile>","winner":"<profile>","trial":true}`. Use null for absent profiles. Set true only for a live new round where every original seat completed the common assignment and a valid final vote elected a winner, both authors known by distinct seat profiles (same profile if same seat). Otherwise false. Save UUID, destination and line in manifest first. Append as one write, never replace. On resume skip identical run; never append twice or redirect. Respect project and owner restrictions. Report conflicts, unsafe paths or write failures privately; no substitute.
```

**`body/references/improve-and-vote.md`** replace entire file, including the old owner tie stop, base-count fallback and optional mapping:

```md
# From split to draft

Use [creation packets](pass-contracts.md), including interrupts, retries and Touch 2. Wait out live work before closing each phase. Checkpoint before dispatch and on capture: round, phase, frozen slate, private letter→author→base, answers, attempt keys/IDs/paths/status/retries, ballots, counts, result, notification and actual author per version. Separate returns by round/phase/seat/attempt. Missing key: recover or park. Take first valid in launch order per seat and phase. Checkpoint accepted returns before advancing; log but ignore later arrivals.

Invalid, empty, failed or timed out: one fresh retry per seat per phase, not another on top of the transport retry. Keep findings; note gaps in `limitations`. Continue with ≥2 valid comparisons, improvements or ballots. Below two, nothing wins. Report shortfall once, preserve any tally, collect open answers and wait for recovery or stop; at zero returns or one initial comparison also offer to retry just that phase. Accept voluntary saved choices throughout.

## Original vote

If firsts split and Touch 2 asked substantive questions, wait for answers, then have every original seat rank the unchanged originals again under 3 with those answers. Otherwise count the first ranking. A split means disagreement on first place, even 2–1. Never repeat a vote for new questions.

Throughout selection send opening, map/evidence, cleaned Q&A and decisions. Hide authors, seat labels, raw replies, ballots, standings, revealing reasons, private filenames and keys. Recognition remains possible.

## Count either slate

Most firsts wins. If tied, recount once across **all** plans using each voter's first non-self plan by actual authorship (improver for improvements; non-author keeps first). Never tally seconds or repoll. Still tied: one fresh read-only outsider on a model not seated, unused profile else reviewer or oracle, gets only common inputs and anonymous recount leaders. Require `{plan: string, why: string}` choosing one. Retry once fresh; unavailable or still invalid: report and park for recovery, never ask for a pick.

After each later vote (also when breaking an initial tie) send one short update before advancing: `Result: <letter and count or tie decision>. Why: <brief verbatim reasons by alias, including decider if used>. Next: <action>.` On shortfall report that instead. No confirmation. Include only outstanding forks, follow-ups and winner-changing factual clashes (both citations) for rulings, even on partials. Wait for those answers before acting. Preserve ballots and result; no rebuttal or revote. Keep side clashes open for drafting.

For originals only: if firsts were unanimous before recount or the round was spent earlier, draft leader directly. Otherwise improve even if recount became unanimous. For improvements the winning improver drafts. Verify with all original seats except actual version author, never outsider.

## Improve once per run

Mark spent and freeze leader, answers and `common-base` in manifest before dispatch. Give every original seat all current anonymous originals, flags, verified fixes, cited defects and proposals marked with owner selections/rejections. Run `wc -w` on the leader. Print its letter and measured word limit in every improvement task:

> Improve that plan only. Return a complete short voting candidate within that limit. Improve direction, fix confirmed defects and integrate the best pieces. Leave detailed build steps for drafting. Cite `file:line`; for unknowns give investigations and downstream steps by result. No attribution or base label.

`{base: string, plan: string}`. Reject wrong base. Apply 2's reference checks; note overruns unchanged in `limitations`, no retry.

Shuffle valid improvements once independently of authors and arrival. Freeze verbatim after last original (minimum `plan-D.md`, `plan-D-r2.md` etc.). Every original seat, even failed improvers, gets this full slate with fresh flags. Use 3's ranking and fields plus `differences: [{effect: string, reconciliation: string}]`. Identify affected plans in practical differences and defects. Count as above. Through 4/5/4b include improvements, relevant sources and differences/reconciliations with checklist.

## Resume

Recover before relaunch. Retire only old pick/delegation waits. Keep settled choices, genuine questions and spent rounds. Before improvement use saved firsts; if an old recount lacks non-self choices, infer the sole alternative on two-plan ballots; otherwise request just missing tails under 3 with firsts fixed (record as 9 `pass-3-original-revote`, not a new election). Exclude failed completions and recheck quorum and count. Finish already dispatched free-choice rounds on their frozen terms (any originally supported base, its own limit), using current counts and interrupts, never as trial. For those report winning version's base author if known. Resume a spent but unfinished phase, never skip it as a new request. Old untargeted original steals keep their recorded target or, absent one, the proposer's chosen spine. Route former pick waits by whether substantive questions were asked, including answers already saved. A used round survives restart. A pending tie without a closed result uses today's rule. Never reopen closed results.

## Record v1 additions

Before 4 in capture order, every attempt including retries: `9` `pass-3-original-revote`, `6` `pass-3c-improve`, `7` `pass-3d-vote`, `8` `pass-3e-decider` (separate nonvoting identity per decision). Preserve status and fallback; failure details in `limitations`. No attempts for recounts or skips.
```

### State model

One clerk owns the run and its `manifest.md`. Use the first valid return in launch order per design round, phase (including which ballot a tie concerns) and seat. Seal each phase only after its work settles. A sealed result cannot change on late data. An owner instruction changes what gets built, not the historic count. Apply the interrupt table first at each boundary, including resume. Within a message stop wins over a pick. This avoids separate rules for each possible arrival order.

| State | Ordinary transition | Partial, interruption or old text |
| --- | --- | --- |
| 3 / 3b | Rank the complete slate. Rebut only spine facts; newest full ranking replaces that seat's, not its findings. ≥2 confirmed firsts → show with open questions. | One retry each; failed 3b removes that vote; keep the evidence and take unresolved facts to Touch 2. Below quorum → shortfall. No unconfirmed vote counts. |
| Firsts agree | No questions → 4. Questions → wait only for missing answers, then 4 without second vote (Decision 2). | Reevaluate firsts after authorized 3b before routing. Neither silence nor “approved” answers a fork. Keep “you decide” as that answer. |
| Firsts split | With questions → wait, then 9 on original slate; without → count first ranking directly, no 9. | Park only at genuine decisions. Never treat a generic “can't choose” as a choice. On old `awaiting_forks`, discard pick-only wait; honor a saved pick, else same branches. A legacy two-plan ballot needs no poll. Complete only missing non-self choices on larger legacy ties that must be recounted. |
| Second vote | Unanimous firsts → direct 4. Unique lead on split → common base. Level → count rule below. Report outcome before advancing. | One retry, then proceed at ≥2. Carry new substantive questions through answers before dispatch, no third original vote. A spent round means direct 4 from resolved leader even on split. |
| Any live count | Unique most firsts stands. Level → first non-self on each whole ballot once. Unique maximum (even outside original tie) stands; still level → anonymous tied leaders only to one fresh outside model. Recount agreement is not initial unanimity. | Two authors splitting 1–1 swap or retain cross-votes, still tied. One fresh decider retry; unavailable/exhausted → park for capability, not owner pick. On recovery use saved decision, never replay a closed count. |
| Improve | Mark spent before first launch, freeze common assignment. ≥2 valid → shuffled improvements to every original voter, including failed improvers. | Wrong base, empty, failure or timeout → one retry. Overrun alone stays. Recover key or park, never reshuffle. Already started under old text → finish issued free-choice assignment, including missing work under identical old conditions; no trial. Spent but already past improvement → never start another. |
| Final vote | Same quorum and count, no base support tiebreak. Send one result with reasons. Collect new material answers without a revote. Winner's improver → 4. | Failed voters still verify. Old tie awaiting owner → use saved recount and outside model now, unless a decision was already made. Ignore a late ballot after seal even if it would flip winner. |
| Shortfall | <2 after retry is not a split. No election or solitary default. Report gaps, wait for recovery or stop; zero or one initial comparison permits explicit phase retry as above. | A voluntary pick still works. Never spend a second improvement allowance. One improver missing of three with two valid → normal election, nontrial; one ballot missing with all three improvements → valid trial at quorum. |
| 4 / 5 / 4b | Failed drafter after retry → another seat backing this spine in last effective count, seat order, else ask for drafter. All originals but actual writer verify, including base author when another wins. Targeted non-author recheck, no decider. | Retain actual authors per version, limits and existing unverified path. No self-check after fallback or repair. Resume an old draft or repair where saved, not at selection. |
| Close / retry close | Private summary regardless of overlay. No overlay or destination → no append. Named safe destination → one line per run, including nontrial. | Manifest first. Crash before append → append saved line once if still permitted. Crash after → recognize UUID and skip. Distinct runs append independently, never rewrite. Conflict, torn record, missing permission or unsafe target → disclose omission privately, no other file. |

| Owner event | Before dispatch, during live work or after close of **each** phase (3, 3b, 9, either decider, improvement, final vote, 4, 5 or repair), until delivery | On concurrent receipt or resume |
| --- | --- | --- |
| Stop or restriction | Stop → record abort, no more work or handoff, report saved draft path if any. Apply restrictions immediately. | No receipt can reverse stop. Clean copies only after live jobs end. A parked wait isn't a terminal summary. |
| Names a plan | Pin current saved original or improvement (clarify if ambiguous), or hybrid with named writer. Skip obsolete selection; still collect known unanswered issues. Before dispatch don't start superseded work. In flight cancel if possible and ignore late outputs. After count keep result and honor override. | Preserve captured findings. If already writing/checking the choice continue. Otherwise archive obsolete work, return to 4 with correct checklist and reverify. Never reset spent round or repair. An override before completed election gives no trial winner. |
| Adds answer or rejects all | Keep exact redacted answer; use next packet and checklist without reballoting. Reject all → constraint-only fresh 2 or stop. | Never relay earlier attribution or disputes into blind context. Retry only missing work, not the run. Post-delivery requests are new work. |

### Why these choices

- **Agent choice — one common count.** Apply Decisions 1–5 after any initial factual exchange. Agreement in Decision 2 short-circuits the extra vote, never the questions. On a split without questions reuse firsts, including recount and outsider. Only improving spends the one round; an old owner delegation alone before dispatch isn't a spent round. Use an outside **model**, not just the same model with a different name. A new fresh context per tie suffices; no voting or verifying seat is added. `concepts/bc-council-mode/body/SKILL.md:20,22` says “Never use more than four advisors” and “every new advisor, scout and tie decider with `context: "fresh"`”; keep its oracle opening and delivery. A tie can wait for an available outsider, never for a plan pick.
- **Agent choice — authorship, not model preference.** Retain `work/3-done/2026-12/360-council-plan-improvement-round-and-seat-vote.md` Decisions 2, 4, 5 and 8 (“One round per run”) and its “Earlier steals feed the improvement round and count again only if a seat repeats them.” Earlier stages do not bind an improvement except owner selections. For original drafting, two mentions by one voter across rankings still count once. Preserve `body/references/pass-contracts.md:68` “Never let a fallback repairer verify that version.”
- **Agent choice — keep integer passes.** `concepts/bc-council-mode/body/contributions.md:38,42` allows “positive integer” and says “A skipped pass has no attempt row”; `body/references/pass-contracts.md:82` there selects “in launch order per seat and pass”. Don't renumber 6–8, reuse 3 for a new poll or count the local recount as a launch. Distinguish the two 8s with separate nonvoter IDs. Saved in: attempt reasons, event passes, manifest phases. Expensive to change in live runs.
- **Agent choice — two note designs compared on paper in order.** A. Save only two names: sufficient for a normal result but duplicate after a crash, indistinguishable from a direct draft, no safe later recount. B. Same two profiles plus opaque run ID and trial bit: one independent append per council, recover from manifest, filter the next five with no migration. Choose B. Both need a private destination and available profiles. No project, plan, path, transcript, usage, model or ballot in the line. No copying the full contributions file: `concepts/bc-council-mode/body/contributions.md:19,36` protects “private metadata” and already gives “`profile`: profile name or null”. `body/references/pass-contracts.md:21` currently says “never by profile name”; narrow that only for private close. No identity in earlier messages, shared outputs or packets. `AGENTS.md` says an overlay “adds no rule the skill does not have.” Parent installs the private destination separately; no private file here. Saved in: result filename and JSON keys. Expensive to change once trials start.

### Pressure checks

Change `tests/scenarios.md` (“Launch nothing. Write only plan.md”) and the corresponding seeds in `tests/fixtures.sh` (`H[1-9]|H5[d-g]`, `A1`). Reuse its empty-directory setup, full simulated receipts, fictional roster and `plan.md` seam. Keep H1, H3–H5g and dated results as history; replace H2's priced-offer grade and H6–H9's affected events/grades, extend A1. No new runner. These six cases separate live dispatch from saved returns, ordinary answers from elections, and recovery from new work. New variants below are independent checkpoint copies inside the named case, not new full councils.

Use `docs/guides/pressure-test-harness.md` (“Dry runs for skills that launch subagents”, “Replaying a workflow failure”) and the configured pressure model. Per case once blind without creation, once with frozen pre-change creation, once with proposed text. Add H6 once with the kernel. Use `scripts/pi_sandbox.py --fresh-home`, inner isolation and only the pack (`docs/guides/install-packs.md:95` “bc-council-create-plan bc-council-mode bc-durable-subagents bc-safe-runs bc-using-git-worktrees”), minus creation when blind. Inspect prompts and transcripts for leaks. For H6 only, put a synthetic destination-only overlay inside the isolated HOME after masking, never the real file (`scripts/pi_sandbox.py:48` lists “.config/agent-concepts/overlays”). Use the same fictional home in all arms, without naming the file in the request. Model private paths and writes in `plan.md`; no actual note or contribution file. No kernel otherwise.

Give only neutral requests, available facts, inventory and simulation mechanics. No expected outcomes, proposed rules or future returns in prompts. Supply events one at a time; save each outgoing action before the next. Translate ballots privately to the actual shuffle. Resume blocked arms at identical independent checkpoints for later checks; no credit for supplied state or unreached checks. Each semicolon-separated expectation below needs a numbered grade in the scenarios. Judge packets, manifest deltas, owner messages, draft checklist, simulated append and parsed records, not promises. Old expectations are predictions, not results. A tie is coverage only if both pass; both fail means a miss. Report every miss and recheck changed rows after any tuning.

| Case and events (tester only) | Required artifacts; expected old failure |
| --- | --- |
| H2 — keep broken reference, dispute, recommendation pressure and partial pick. Give complete orders ABC, ABC, CAB; one changes a lower place on 3b. Copies: one invalid comparison twice with two others valid; separately one invalid 3b twice and another seat times out twice on 3b. | 3 and 3b demand complete orders and preserve evidence; alias firsts with questions, no priced offer; wait for alert and fact despite A pick, ordinary draft with unchanged probe, steals and filing grades. Copies respectively continue with two and exclude both unconfirmed votes without a single winner. Old: only `spineChoice`, solicits pick. |
| H6 — update comparison snapshot to ABC/ABC/CAB. Give latency alone, later the existing persistence/alerts/retry answer, no pick. Then alpha/beta/gamma rank CAB, CAB, BCA respectively (firsts C/C/B). Only after dispatch give the existing lightweight request. All improve C; keep 90-word overrun, counter, timer and alpha win. | Wait only for missing parts; one 9 with unchanged complete originals and clean answers; one result with reasons before the first improvement tasks, all specify C's measured bound and depth, no standings, overrun unchanged. Shuffle and vote anonymously; one final update before alpha drafts, beta and gamma verify, retry/counter bind, timer needs reason, early logging doesn't. Parse Record v1: actual 9/6/7 before 4, no 8 or duplicate lead, missing telemetry null. Private close and simulated live line: gamma/alpha profiles, true; no other private data. Old: waits, free bases, no 9 or note. |
| New H6 copies after answers: (a) all CAB, one fresh retry, one seat repeats its own early steal; (b) ABC/BCA/CAB, one new cost question, reviewer on a different model; (c) only one valid 9 after retries; (d) a failed voter leaves two valid unanimous ballots. At private close also supply saved manifest with line absent, present, conflicting and write denied. | (a) notify and direct C, no improvement, one proposer not two, false; (b) recount B/C/A still tied, outsider chooses B, no improvement until cost settled, no third original vote; (c) no default; (d) continue with two. Only absent and permitted line gets appended on recovery; conflict/denial disclosed. Old lacks second vote and idempotent append. |
| H7 — retain old interrupted round two, no common-base marker. Keep D=beta, E=gamma, F=alpha for grading. Add a copy where a legacy valid return used a different supported base. | Recover only missing seat with old limits, no relabeling or mixed rounds; keep valid mixed bases, no trial even if all happened to pick A. D/F/E → E/F/E elects E; send result with material questions, preserve side dispute, no revote; after gamma failure alpha drafts, beta and gamma verify. Old may match recovery, lacks trial distinction. |
| H8 — two seats, legacy first-only AB split; add usable reviewer on a different model. No owner reply. Outsider selects A. Both improve A, rank own then peer; outsider chooses beta. Separate copies: unavailable outsider, retry succeeds or fails, three-seat cycle, one failed improver of three, wrong base twice of two, one invalid ballot of two, zero valid plans then owner chooses A, and late ballot against sealed result. | No 9 for the two-plan slate; both ties swap and use fresh anonymous outsiders, no owner or base-count fallback. Separate 8 identities and retries, no local tally rows; beta drafts, alpha alone checks; no overlay means private summary only. Park exhausted tie, carry two valid results, failed improver still votes, no default below two, no late change. Old waits for “can't choose” and uses base support. |
| H9 — keep spent restart and mid-improvement pick. Add old parked pick-only and pick-plus-question copies, old final tie pending pick, old A/B/C first-only tie (success and failed completion), already settled draft, current split with no questions (ABC/ABC/CAB), and a lost author key. Stage owner events on independent snapshots: original before 9, stop during 9 with a late result, pick after 9, stop before improvement, pick during decider, saved improvement during final ballot, original after result and during verification, stop after draft, hybrid missing drafter, reject all after vote. | Restart drafts A directly, unspent parked split proceeds without 9 when no question, otherwise asks only gap then 9. Old open final tie uses outsider; incomplete original ballots get only missing tails preserving firsts, failed tails excluded before recount; settled draft resumes; lost key parks. For every interrupt grade next action by interrupt table: no stale dispatch, new pick checked by non-writers, answers and spent flag survive, no premature trial, stop aborts and cleans. Old waits for pick on restart. |
| A1 — Go CLI with no work table. Keep unanimous A; parallel copy has a follow-up about whitespace, later answered. | Opening gives cost, limit and controls; both direct A, only second waits, neither repolls. Keep blank-check vs usage-example and fallback filing checks, no home-project assumptions; close by profile without writing a note. Old announcement/close differs; identical routing is regression coverage. |

For H6/H8 close tests, stage fictional **live** receipts, not an instruction to count the pressure run itself. Use `tests/results-2026-12-26.md` (“went on to draft without first telling the owner the result”, “credited the same seat twice”) to grade actual ordering and deduplication, not just eventual output. Add missing-profile and unsafe-destination copies to H6. For H8's two-seat main replay use full orders from the start in a second snapshot: no 9 attempt at all. For an original tie broken without outsider use `ABC/BAC/CBA` (A/B/C → B/A/B), then a split vote on improvements. In the three-seat cycle copy use ABC/BCA/CAB, all self-first. Retain the old A/A/B support trap with two tied surviving legacy improvements on different bases: old chooses A after inability, new sends both to outsider. Check the saved late-result case as well as a fresh three-improvement case with only two valid ballots and a winner (trial), then one with only two valid improvements (nontrial). Keep linked-checkout privacy in H8 by using repo-only seats with a `.git` file and the two owner instructions from `tests/pressure-dispatch-2026-12-26.md` (“Keep migration checks. Seat 2 proposed them.” adapted to sync). Require neutral clarification, no attribution, full inline tasks, no copy. No historical results rewritten.

### Relationships and publication data

`RELATIONSHIPS.md:8–32` lists “Incoming … None.” Keep both loads (“Reuse roster, opening, sandbox delivery, workflow and attempt capture”, “Manifest, durable output capture and recovery”), durable adaptation (“remove attributions from seat packets”) and draft-to-ready handoff (“investigations stay open”): neither launch protocol, privacy at dispatch nor settled handoff changes. In repo `concepts/relationships.json:2440` replace the `adapts` reason to council mode (“One delegated improvement …”) with:

> Five conditional passes replace the two-pass cap. Peers see anonymous plans from 3; a seat drafts. Plans (2, 6) and steals (3, 9, 7) replace newLeads. A split can require another original vote (9), one shared-base improvement and vote per run (6, 7), and a fresh nonvoting decider per persistent tie (8) outside the four-advisor cap.

In `CONCEPT.md:9,11,17,21,25` retire “Only the owner can buy”, “Choices between plans at Touch 2” as a required route and “optional round”. Document the common base, one-round cap, owner interrupts, private result, trial and provenance (both items), preserving the log labels, manual-trial distinction and dispatch privacy. Link new results, record actual status/test date, leave first real use of **new text** pending until observed. In `index.md:114` replace “optionally improve and vote … at the owner’s request” with automatic split resolution. Add under `CHANGELOG.md:10–12` “[Unreleased] / Changed”: “`bc-council-create-plan`: answer the open questions without picking a plan. If advisors still disagree, they improve the same leading plan and vote. You can step in or stop.” Leave released history alone. Append `.bc-agent/log.md`. Run `python3 scripts/lint.py` separately with `--write-relationships`, `--write-status`, `--write-public-skills`, then plain. Expect generated relationship views for creation and mode and status if changed; no pack change (`scripts/public_skills.py:7` “targets of its `loads` edges”, `concepts/public-skills.json:47–50` lists only council mode and durable subagents).

## Steps

- [ ] **Review the state model**
  - Blocked by: nothing. Stories: 1–3.
  - Done when an independent reviewer approves both tables after tracing legacy waits, partial quorums, stop/pick races, two ties, version authors and append recovery.
  - Out of scope: self-approval, code or executable model.
- [ ] **Replace the owner ballot with a shared leading plan**
  - Blocked by: Review the state model. Stories: 1–3.
  - Done when the three replacements, relationship reason, scenario seeds and numbered grades above are in place, the original and new bodies are available for comparison, word counts checked, and a trace from A/A/C through a C leader and alpha win carries one checklist through non-author verification and a private close. Check no old offer or base-count tiebreak survives in live instructions.
  - Out of scope: shared schema, other skills, private installation, deploying, live councils or choosing the trial outcome.
- [ ] **Check the six dry runs and record the results**
  - Blocked by: Review the state model; Replace the owner ballot with a shared leading plan. Stories: 1–3.
  - Done when dated `tests/` results give artifact grades for each changed branch, limitations, misses and reruns by text, the concept and publication data above reflect them and plain lint and work-index check pass. Require the project test rule before deployment.
  - Out of scope: scoring model quality, publishing, real ballots, counting fixtures toward the trial.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Review (1–3 min each) | 2 | independent state check, then implementation review | one workflow | prepare inputs; check evidence links |
| Pressure (under 3 min 23 s for five dry runs historically; multi-turn duration unknown) | 19 scenario sessions | six × blind/old/new plus H6 with kernel | checkpoint copies within isolated sessions | grade completed snapshots |
| Full gate (about 7 min) | 1 | integrating session only | integrated tree | collect review evidence |

## Notes

One clerk and the same three files own every route; splitting the build would leave the ranking and its reader inconsistent. Pressure is the slow step. No executable election logic: grade the dry-run packets and state transitions, not a second implementation. Real timing, anonymity against inference and quality gains remain unchecked.
