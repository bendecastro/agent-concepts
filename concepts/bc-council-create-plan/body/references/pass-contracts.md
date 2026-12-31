# Creation packets

## Transport and recovery

Use council mode's `subagent_workflow` scripts, parallel within each group. Native Pi: `outputSchema` for the return shapes below (object with required named properties except `?`, `string` text, arrays `[]`; return empty lists when none), resume by `runId` after discovery. External: verify ask-before-edit at **each dispatch**, including repair and recheck, not just at preflight; request only plain JSON text matching the shape, no `outputSchema`. If resume unavailable start fresh with original brief, allowed history including own prior output and current packet. Record each attempt separately under the same seat at capture. Disclose degraded roster before launch.

Use paths in the durable run folder. For a sandbox restricted to the repo, deliver just that phase's inputs as council mode's Delivery paragraph says: brief/map, then cleaned Q&A and `findings.md`, then anonymous plans and flags, disputed evidence, all drafting inputs, draft and checklist, updated repair and recheck inputs as needed. Refresh for each round. Once no seat is still running, remove the copy before handoff and on every pause, error, abort or completion; recreate as needed. For tool-less seats embed evidence and full anonymous texts directly; record any unavoidable plan or draft truncation in `limitations` and count that seat's verification only as partial.

Checkpoint phase, round, attempts, versioned artifacts, decisions, pending questions and used rebuttal/repair allowances in `manifest.md`. Owner away at a decision: park there; abort: mark `aborted`. Recover per durable guidance; from 3 apply vote-file resume rules. Re-ask remaining questions before relaunch; reuse valid current-round outputs, including complete draft or repair, and dispatch only missing work. Never overwrite history or reset a spent allowance on resume.

On failure or timeout log it and retry once fresh. Note remaining gaps in `limitations`. In 1–2 continue with ≥2 valid returns; at zero offer retry or stop, at one show partials and ask to proceed degraded or stop. On approval copy a sole plan verbatim to `unified-plan.md`, label `degraded single-seat fallback`, peer-unverified, skip 3–5 and finish normally. From 3 use the fallbacks below.

## 1 — discovery

Send each the approved owner words verbatim, factual driver note, scope and repo access, draft path if given and any descriptive map (modules, entry points, callers, helpers and test commands with citations). No other seat's work. Ask: explore without committing; framing at most about 300 words, at most five high-impact questions not answerable from code, stating what branch each changes.

Seats do not load `bc-research`. Paste its method verbatim into every discovery packet, from “What don't we know that matters?” through the end of “Bring back what matters”. A summary can lose when to skip a check. Seats return owner-only questions in `questions` and other leads in `lookups`, most important first.

`{framing: string, questions: [{question: string, changes: string, seatLean?: string}], lookups: [{question: string, where: string, changes: string}]}`

- **Discovery:** each seat asks these questions and returns what should be looked up, where, and what it could change. "Nothing" is a fine answer. Look up every seat's most important one, even if no other seat raised it, and combine those that overlap. Start while the owner answers, and tell them in one line what's being checked.

Touch 1 takes only `questions`, not `lookups`. The clerk does the lookups read only, or sends them to one read-only researcher, without attribution: `Q: <exact question> | Where: <source>`. When top lookups overlap, put every exact question on the same line. Turn trials that change anything or need ungranted access into investigation steps instead. Check quotes and numbers against their sources and mark anything unconfirmed. Name any check that could not be done in `limitations` and continue. Before blind dispatch, save the questions, answers and sources without attribution as `findings.md`. Send it with the cleaned Q&A in every later packet, including verification.

## Touch 1 — two different views

- Owner view: under **Answered from code (override if wrong)** show only purely factual questions answered with verified `file:line` quotes. Group all others by topic, keeping overlapping questions separate: `Seat 1 — <exact question> | changes: ... | seatLean: ...` (if given). No driver advice. To the owner call seats only `Seat 1`, `Seat 2`, … even in refusals, except for the private closing result. Wait for replies in any form unless only code answers remain. Record overrides verbatim. An explicit skip (“draft now”) ends Touch 1: record it verbatim under each unanswered question, choose nothing for the owner, do not ask again, and start Pass 2 with those questions still open.
- Shared log: for **every** question use `Q: <exact question>` and its quoted code answer, plus the owner's override if any, or the exact redacted owner reply. When one reply answers several questions, put each part under its question and never repeat the whole reply. A part that answers none goes once at the end of the log, also as `Owner, own words:`; leave no part out. No seat labels, and no lean the owner did not adopt. Open the log once with: `“Own words” marks what the owner wrote. “Accepted recommendation” marks text an advisor wrote and the owner agreed to.` Write each owner answer or override as `Owner, own words: "<exact redacted text>"`; if the owner adopts a lean, drop the seat reference and write `Owner, accepted recommendation: "<exact lean text>"`. An answer that adopts a lean and adds to it gets both lines. Why: the owner weighs in differently when agreeing than when thinking alone, and advisors should see which it was. Check this actual outgoing log, not just the owner display. Keep touch replies (redacted, verbatim) in the manifest under `## Touch replies`, never in `## Owner instructions`. Seat packets carry that section without who proposed what, instead of the unchanged copy `bc-durable-subagents` asks for: drop a separable attribution (“Seat 2 proposed them”) and keep the rest word for word; if it cannot be separated, ask the owner for neutral wording. The manifest keeps the full redacted words and is never sent. Blind passes get them only through this cleaned log; for a new round, add only the new constraints, without references to seats or earlier plans.

## 2 — blind designs

Send the same findings with the full shared log to every seat including those asking nothing, plus the opening and only its own discovery. No peer framing, lean, identity or plan. Put this in each task:

> Return a complete independent plan grounded in `file:line`, without attribution. For each premise code or web reading cannot establish, state the uncertainty and include an explicit investigation step: what to check and which later steps change on which result. Do not write a guess as fact.

`{plan: string}`. Save anonymous markdown separately as `plan-seat-A.md`, `plan-seat-B.md`, etc. Check file existence and line range; attach neutral broken-reference flags separately without editing text.

## 3 — cross-examination

- **Comparison:** if the plans disagree about something that can be checked, check it before the next vote. The clerk quotes the conflicting claims, checks them as in discovery and adds the result to `findings.md` for all voters. A source that settles a fact settles it here; use 3b only for what remains disputed. Leave matters of taste to the owner.

Check references even on resume. Send full anonymous plans by path or in-task with separate broken `file:line` flags. Rank every letter once with reasons, best backbone first, same standard including self; self-first allowed. In `steals` propose pieces to add: `target` is the plan that gains, `source` the plan it comes from. Give defects with evidence and their effect. Put tradeoffs evidence cannot settle in `ownerForks` with the case for each side, and only new questions in `followUpQuestions`.

`{ranking: [{plan: string, why: string}], steals: [{target: string, source: string, piece: string}], evidencedDefects: [{claim: string, citation: string, impact: string}], ownerForks: [string], followUpQuestions?: [string]}`

Freeze each slate before dispatch. Wait for live work. Seal the first valid ranking per seat in launch order before counting; log but ignore late returns. Never count truncated slates or invalid rankings; retry once fresh as for failure. Broken sole evidence stays unverified; uncontradicted resolved citations give verified fixes. Keep both claims and citations for clashes; mark non-spine ones `open side dispute`.

### 3b — factual rebuttal

For spine clashes even alongside splits or forks, send all seats only disputed facts and citations once autonomously in comparison context. Return `{facts: [{claim: string, citation: string}], ranking: [{plan: string, why: string}]}` replacing the whole ranking, never owner decisions. For facts the check left open, only agreement between clashing seats resolves a fact. Without valid confirmation, exclude that seat’s earlier ranking entirely. Keep fixes, forks and follow-ups.

### Touch 2 — awaiting_forks

Show the matches won so far, latest confirmed firsts and reasons by alias alongside verified facts, disputes, forks with cases, follow-ups and steals verbatim. With no questions, report these and proceed. Never solicit a pick. Until each shown tradeoff, spine ruling and follow-up is answered, do not vote, improve or draft, even after “approved”, a pick or a call for more debate. Ask only for missing parts. Record cumulatively; only words like “you decide” hand questions to seats. Confirm conflicts with recorded decisions. On disputed facts take a ruling or, only before improving, one authorized extra 3b; reassess with answers intact. Steals need no answer.

After answers: an explicit choice controls and goes to Touch 3; otherwise follow [the vote](improve-and-vote.md).

**Owner messages at any time.** Handle them before the next action and log them for the next packet and checklist.

- **Stop:** cancel live work, report any saved draft's path, no handoff. Stop wins over anything else in the message.
- **New restriction:** apply it at once.
- **Names a saved plan or hybrid:** this replaces the vote's choice. Clarify an unclear reference; a hybrid needs a named drafter. Cancel selection work, keep findings already returned, ignore later ones. Still wait for unanswered questions, then go to Touch 3. If that plan is already being drafted or checked, carry on; otherwise save a new draft version and verify it anew.
- **Rejects every plan:** ask what must change or whether to stop. Then rerun Pass 2 with fresh seats, the opening, cleaned Q&A and only the new constraint, no earlier designs or disputes. Use `plan-seat-A-r2.md` etc., refresh the sandbox, keep history. Spent allowances stay spent.

### Touch 3 — awaiting_go_ahead

Draft a plan only after the owner approved that plan, whether the vote chose it or they named it. Naming a plan is not a go-ahead, even with “go on”: show its page first. Skip this only if they said in this run that they do not want to see it; “draft now” in Touch 1 does not mean that.

Read the whole plan and the pieces 4 may add. Write the owner about one page in plain words, without file paths or internal names they do not need. Translate technical details into what changes for them; leave out how the code works:

- What they get, compared with today. Use a table where that is easier to read.
- Every choice someone using or running it would notice: what appears where and when, names, icons, keys, output, messages, defaults, what is remembered, what it costs. Mark each one the owner was never asked about.
- What they lose or have to relearn, and what is left out.
- Where the advisors disagreed, and what is still uncertain.
- What is hard to change later.

Leave out headings with nothing under them. If the page gets long, group small choices in one short list; never drop one. Describe without praise, advice or a verdict. Before sending, go through the plan once more from top to bottom and add any noticeable choice the page lacks, also those buried in technical parts. For a hybrid, say which part comes from which plan. End with the ways to answer: go ahead, ask for changes, name another saved plan, or stop. Save the page in the run folder and wait.

Save each reply, and any go-ahead with the plan it covers, before acting on it. A go-ahead leaves unanswered questions open: ask only those and keep the go-ahead. An answer that changes something on the page counts as a change.

**After every reply, also a go-ahead with a remark, search the plan for each thing it mentions before doing anything else.** Come back to the owner and wait if they ask for or miss something the plan already has (say what it has), the reply conflicts with an earlier answer or rests on a wrong idea of the plan, the page left out or misstated something they would notice, or the reply can be read two ways. Put everything in one message, and answer their questions there. Do not come back with something they already know. A clear change to something the page showed is not a conflict, even if it reverses the plan or looks hard to fit: do not ask about it or warn; send it to 4, where the lead judges whether it breaks the spine. With nothing to come back for, repeat their changes in one line and go on without a second go-ahead.

Pass changes to 4 as owner decisions: their exact words with the lines of the page they answer, without attribution. A choice they postpone does not hold up drafting: pass it as open.

In `manifest.md`, save the state, plan, page path and each reply before acting, not as attempts. On resume send a due page (reuse it if saved); while waiting repeat only the pending page, message or question. A different plan voids the old page. After approval draft without asking again; recover a draft or check already dispatched without a new page. This also applies to older runs: a closed count without a draft dispatch still needs the page.

## 4 — draft

Send `findings.md`, full anonymous plans, cleaned Q&A and decisions without attribution. Use this same checklist for draft, verification and repair:

- **Final plan:** say what the findings changed, or that they changed nothing.
- Winning spine and owner decisions, including changes from the go-ahead. Keep postponed choices open; do not fill them in. Quote proposals verbatim without advice. Exclude rejections first. Bind owner selections from any stage and pieces independently proposed for this winner by ≥2 distinct valid voters. Integrate or cite a seam contradiction.
- Originals: all comparison steals (including a saved second vote); improvements: only final-vote steals targeting winner, plus owner selections. For a hybrid take the union for its chosen parts. Earlier proposals alone never bind improvements. Integrate remaining applicable pieces or give one-line conflicts.
- Binding investigations from the spine and each integrated steal: retain checks and conditional steps as unknowns. Include verified fixes and open side disputes verbatim with citations, keeping disputes open.

Lead returns `{markdown: string, contradictions: [string]}` read-only. If a go-ahead change breaks the spine, the lead writes no draft and returns empty `markdown` with the change and what it breaks in `contradictions`. That is not a failed attempt. Show it to the owner without advice, wait, and send the answer to the same lead, who then drafts as told. Put every binding-steal contradiction and every declined candidate's one-line reason in `contradictions`. Save markdown exactly and save `contradictions` beside it. After failed fresh retry use the other seat that ranked the plan highest in its slate's last ballots (first in launch order if level), else ask for a drafter. If none can draft retain plans and offer retry or stop; on failed repair show draft and exact defect instead. Never substitute driver prose.

## 5 — verify

Send `findings.md`, `unified-plan.md`, the lead's `contradictions` and the checklist to every non-author. A steal with a reason there is addressed; peers check whether the reason holds. The clerk does not overrule peer signoff on a design conflict. Return `{dropped: [string], unaddressedCandidates: [string], brokenCitations: [string], seamContradictions: [string], taste: [string]}`. Check every decision, binding steal, verified fix and investigation (including guesses turned into facts); require candidate dispositions, not adoption. Cite evidence. Ignore scope additions with an out-of-scope note; briefly report taste without debate. Continue with one successful peer, noting gaps; if none, tell owner before handoff the draft is peer-unverified. Without confirmed defects finish.

### 4b — repair

Any confirmed omission, unaddressed candidate, broken reference or seam contradiction: send the lead only the exact defects, draft and checklist for one bounded correction using 4's packet and fallback. Leave taste and out-of-scope notes out of this packet, even as things to ignore; they go to the owner only. Archive original, save `unified-plan-v2.md` and copy verbatim to `unified-plan.md`; version subsequent corrections too. Have reporting verifiers recheck each fix using 5's packet, substituting non-author peers if needed. Never let a fallback repairer verify that version.

If any defect remains or cannot be checked, mark unchecked fixes unverified, clean sandbox, checkpoint pending decision and show exact issue without advice. Wait. Owner decision on the point or authorization buys one seat repair and targeted recheck, then finish if verified or return here. Acceptance as-is keeps the issue explicitly open at handoff. Stop means abort and report draft path.

## Record v1

Use council mode's `contributions.md`. List attempts in capture order, numbering within seat/pass: 1–5, including 3b as 3 `pass-3b-factual-rebuttal`, repair/recheck as 4/5 `pass-4b-repair`, plus vote-file passes. Keep exact reasons, simulation notes in `limitations`. Explain designs start in 2: `pass1_seats: []`, `pass1_origin: null`. Keep earliest `later_lead` per independent seat/candidate with ID and actual pass for distinct supported plans (2,6) or steals (3,9,7). Match existing rows first; refinements and verification defects are events there. No lead for repetition, vote, difference, defect or tie decision alone. Move orphan events to affected candidates; remove rows without leads.

**Private close**, on every ending including standalone and abort, not on a pause. Tell the owner `Leading author: <profile>; winning version: <profile>`. The leading author wrote the plan the seats settled on before any improvement. If the improvement round ran, name the winner of its vote, even if the owner later chose another plan, restarted, or another seat drafted; say separately which plan was used. If the leader was drafted directly, both names are the same. Write `none` where nothing was elected, `unknown` where the record is missing. Never publish profiles or put them in packets.

Check `$HOME/.config/agent-concepts/overlays/bc-council-create-plan.md` using the current environment, not inferred paths. Read it if present. If it names a private results file outside repositories and shared temporary storage, append one line there: `{"run":"<random UUID>","leader":"<profile>","winner":"<profile>","trial":true,"count":"pairs"}`, with null for none or unknown. Include `count` unless a vote in the run was counted under earlier text. `trial` is true only if, in a live `common-base` round, every original seat returned a valid improvement of the same plan, the final vote elected a winner, and both authors are known; otherwise false. Save the line and destination in the manifest first, then append once. On resume, if that `run` is already there, do nothing. Follow project and owner restrictions. If the write is unsafe or fails, tell the owner and write nowhere else. After appending a trial line, tell the owner how many trial lines with `"count":"pairs"` the file holds.
