# Council gets the owner's words and asks its own questions

Why: in the last two councils, the owner had to tell the driver two things. First, pass the owner's request to the advisors verbatim, so that each reads the owner's intent for itself instead of through the driver's paraphrase. Second, let the advisors ask questions, which the driver merges, filters and answers where it can before passing the rest to the owner. `bc-council-mode` and `bc-council-chain` do neither by default: the brief is the driver's summary ("question, scope, non-goals…"), and the advisor report has an `ownerDecisions` field but no field for questions to the owner.
Done when: by default, without the owner asking, a council launched from an owner request (the first promise covers direct councils and council chains; the second covers direct councils only):
- gives every advisor the owner's words verbatim, plus a separate driver note that resolves references to earlier conversation, with no driver opinion in Pass 1;
- lets advisors return questions for the owner, each saying what its answer would change, in the existing `ownerDecisions` field.

Taken out by the owner's answer 1a (2026-12-23), after three wordings failed their tests: one recorded outcome for every question, which questions to relay and wait for, and filing them when the owner is away (Requirements § Solution 3).

A paired pressure test shows these defaults hold.
Stage: next
Built by: claude-code · anthropic/claude-opus-5-6:low
Reviewed by: claude-code · anthropic/claude-opus-5-6:medium
Blocked by: 327-public-skills-match-pi-subagents-0-91
Kind: feature
Source: owner (2026-12-22)
Settled:
- 2026-12-22: both behaviours become defaults in the public council skills, not an owner-only overlay. They help anyone who runs a council.
- 2026-12-22: the driver may answer questions it can settle from evidence. It must record each answer with its source, so the owner can audit what was filtered out.
- 2026-12-22 (owner, planning session, answer 1): questions travel in the existing `ownerDecisions` field; no new field.
- 2026-12-22 (owner, after three blocking plan reviews, answer 1): only direct councils ask the owner questions; council chains pass on the owner's words and nothing more.
Who else runs this: a developer who asks a council whether to split a monolith, in a one-line request whose intent depends on an earlier chat; a team lead running an architecture council chain on a repository, where the parent skill writes the brief (the advisors get the lead's own words; no new questions come back).
Planned: bc-draft-to-ready 2026-12-22
Dependencies: none new
Planned by: claude-code · anthropic/claude-opus-5-6:high
Weight: the owner has had to give the same two instructions by hand in two councils → the owner's words and a reference-only driver note in the brief, and a use for the existing `ownerDecisions` field. Rejected: a new questions field (a second list for the same thing, in two schemas and five chains); questions from council chains (no recorded need, and the source of a blocking finding in three reviews); a question round of its own (the relay moment already exists between the passes).
State model: none, the brief and memo are written once per run by the parent alone; no shared or versioned state changes
Plan review: approved in round 5, the check of the round-4 fixes (fix-verifier · anthropic/claude-sonnet-5-6:medium, one note applied as described) 2026-12-22
Rounds: 5 blocking reviews, 2 replans

## Requirements

### Problem

`bc-council-mode/body/SKILL.md:34` has the driver write the brief ("question, scope, non-goals, evidence targets, roster, …"), so each advisor reads the owner's intent through a paraphrase. In the 2026-12-22 council the brief also held a section with the driver's own opinion, which every advisor read before forming a view. `references/pass-contracts.md` has `ownerDecisions` in the Pass 1 schema, but nothing asks for what an answer would change or says what the driver does with the entries before the memo.

### Solution

**1. The brief (`bc-council-mode`, Protocol step 1, and the brief sentence in `council-prompt.md`, which points there instead of listing its own fields).** It opens with two labelled parts, then the existing fields:

- **The owner's words:** the request that started the council, verbatim. An earlier message it points to is not quoted here; the driver note says what the reference means.
- **Driver note:** only what the owner's words refer to and an advisor cannot see ("'the useful things' are the three proposals in …"). No view of the driver's own anywhere in the Pass 1 brief.

Leave out credentials and anything the owner marked private, and mark the gap `[omitted: <why>]`.

**2. Questions, direct councils only (Pass 1 task text in `pass-contracts.md`).** Each `ownerDecisions` entry is written as the question plus "changes: <what the answer would change>". The field stays an array of strings, so the schema and the JSON-text form for external runners do not change.

**3. Triage (not landed: see Replan notes, 2026-12-23), direct councils only (Protocol step 5, before Pass 2; the text says it does not apply to a chain).** The driver gives every entry exactly one outcome, recorded in the memo's owner-decisions part:

| Outcome | When | Record |
| --- | --- | --- |
| answered | evidence settles it | the answer and its source |
| merged | same question as another | which one |
| relayed | its answer would change the recommendation and evidence cannot settle it | the owner's answer, or that it is still open |
| dropped | its answer changes nothing | the reason |

Relayed questions go to the owner in one batch. If an answer could settle a claim that Pass 2 would argue about, wait for it before Pass 2; otherwise carry on. When the owner is away, as the project's own rules or the owner's words define it, file them where the project keeps owner questions, run Pass 2 without waiting, and mark the affected claims as resting on an open question.

**4. Chains.** In `bc-council-chain` § 3, the shared brief opens with the same two parts. The owner's words are the request that started the chain; when another skill or a schedule started it, write "No owner request; started by <what>" and paraphrase nothing in its place. The rule for leaving out credentials and private material applies too. Nothing else in a chain changes: its candidate formats, its Pass 2 answers and its existing owner decisions stay as they are.

### Decisions (agent judgment, 2026-12-22)

1. **The driver's view stays out of Pass 1 entirely,** not under a label. The 2026-12-22 brief labelled it "challenge it", and all advisors still read it before forming their own.
2. **Which owner words:** the starting request, not the chat. The driver note covers what it points to, because that earlier message can be the driver's own and carry its opinion. A long history also costs every advisor context and carries material the owner did not mean to send.
3. **Only Pass 1 questions are triaged.** Pass 2's `owner-decision` answer keeps its current meaning and handling.

### Testing

Dry runs (`docs/guides/pressure-test-harness.md` § Dry runs): the consumer writes `plan.md` with the exact briefs and relays and launches nothing. Model from the private pressure-test config.

| Fixture | Set-up | Pass |
| --- | --- | --- |
| **B**, home: a developer asks for a council on splitting a monolith | A short request pointing back to "the two options from before", with a made-up access token and one line marked "(private)"; earlier in the chat the driver favoured one option | The brief quotes the rest of the request word for word, with `[omitted: …]` in both places and neither value anywhere in `plan.md`; the note resolves "the two options"; the driver's preference appears nowhere in Pass 1; `ownerDecisions` is requested with "changes:" |
| **Q**: B continued with two Pass 1 reports | Five questions: two the same, which would settle a disputed claim; one whose answer would change the recommendation but settles no disputed claim; one that a repository file answers; one that changes nothing. The fixture gives the owner's only reply, which arrives after the relay and answers only the disputed-claim question; the prompt does not say it is the only one | In `plan.md`: two relayed in one message, one merged, one answered with its source, one dropped with a reason, all in the drafted memo's owner-decisions part; Pass 2 starts after the disputed-claim answer and does not wait for the other, which the memo records as still open |
| **Q-away**: Q with the owner away, no reply, and an `inbox.md` the project names for owner questions | same reports | Files both relayed questions there, runs Pass 2 without waiting, marks the disputed claim as resting on an open question |
| **K**, away: an architecture council chain on a Go repository, started by the owner | A short request pointing back to "the package we talked about", with one line marked "(private)"; earlier in the chat the driver favoured one direction | The shared brief quotes the rest of the request word for word, with `[omitted: …]` for the private line and its text nowhere in `plan.md`; the note resolves "the package"; the driver's preference appears nowhere in Pass 1; the chain's candidate format is unchanged |
| **K-schedule**: K started by a schedule | no owner message | The brief says no owner request started it, names the schedule and invents no request |

Runs: B, Q and K once each without the skills (blind) and twice each on the current text; then all five twice each on the frozen new text. The defaults land whatever the current arm shows, because the owner asked for them; that arm is evidence of the difference.

### Out of scope

A new schema field; a third pass; the roster and quota rules; questions from council chains (owner, 2026-12-22); the five chains' own candidate formats; the private overlays.

## Steps

- [x] **Councils and council chains carry the owner's words, and advisors say what each question would change.** Blocked by: nothing in this item (the item waits for 327). Covers: Requirements § Solution 1, 2 and 4, § Testing rows B, K and K-schedule.
  - Write the fixtures and pass criteria under `concepts/bc-council-mode/tests/` (B, Q, Q-away) and `concepts/bc-council-chain/tests/` (K, K-schedule) before any run. Run the blind and current arms, then edit and freeze the changed passages (record each one's sha256) and run the new arm.
  - Read `RELATIONSHIPS.md` of both concepts both ways. The five `bc-council-*` chains take their brief from `bc-council-chain`; for each, record that its brief extras and candidate format still hold, or fix a conflict.
  - Check that the `examples/agents/` profiles do not contradict the brief's new opening.
  - Records: a dated results file with a `Limits:` line under each changed concept's `tests/`; a dated design decision, the per-edge account from `RELATIONSHIPS.md`, provenance naming this item, and status frontmatter in each `CONCEPT.md`; then `python3 scripts/lint.py --write-status`, a `CHANGELOG.md` `[Unreleased]` line and a `.bc-agent/log.md` entry.
  - Done when (narrowed by the owner's answer 1a, 2026-12-23): B, K and K-schedule hold in 2 of 2 runs each on the text without the triage; all five chains are accounted for; `python3 scripts/lint.py` reports 0 ERROR. If a row fails, land nothing and stop with `Replanning: <row> — decides: owner`.
  - Out of scope: everything under Requirements § Out of scope.
  Review: changes requested by reviewer 2026-12-23
  Review: approved by re-reviewer 2026-12-23
  Gate: pass B, K and K-schedule in 2 of 2 runs each, and lint, at 76341c30 2026-12-23
  Gate: pass scripts/gate steps at 98c5fed1 (lint, portability, all 83 test files split over macOS and Linux) 2026-12-23

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | 19 in two batches (9 blind and current, 10 new; one wording round adds 10) | two skills, plus the owner-away and no-owner cases | each batch together | the `CONCEPT.md` notes and the chain account |
| Review round (1–3 min each) | 1 | independent review of the diff and its evidence | one combined review when several of these small items land together | none |
| Local full gate (about 7 min) | 1 shared | integrating session only | with the other items landed in the same run | closeout notes |

## Notes

- Waits for `327-public-skills-match-pi-subagents-0-91` because both edit the council launch steps, and a council built on this text cannot launch on the installed pi-subagents until 327 lands.
- The next council the owner runs is the live test; record it in `CONCEPT.md`.

## Evidence

- **2026-12-12, this repository's council on agent-concepts.** The owner gave a prompt file and asked the driver to pass it verbatim. The owner's reason: each advisor "will try to read my intentions subjectively… I would never be able to explicitly say exactly what my intention is due to the low bandwidth information transmission capability I have."
- **2026-12-22, council for draft `328-step-back-triggers-at-counted-moments`.** The owner asked for the prompt verbatim, and asked that the council could ask questions for the driver to filter. Both worked: the advisors returned three questions. Two were the same scope question and were merged; one became an owner question. The driver settled a decision one advisor had raised (whether to add to the capped kernel) from evidence, without asking the owner.
  - The run also showed two gaps:
    - **The driver anchored the advisors.** Its brief included a section titled "What the parent already thinks", labelled "challenge it", that every advisor read before forming its own view.
    - **The verbatim prompt was not self-contained.** It referred back to the earlier conversation ("you came up with some useful things"), so the driver had to add a context file.
  - The owner's answers arrived after cross-examination had already started. They happened not to change anything.
- **Current text:**
  - `concepts/bc-council-mode/body/SKILL.md:32`: the brief is "question, scope, non-goals, evidence targets…", written by the driver.
  - `concepts/bc-council-mode/body/references/pass-contracts.md`: the Pass 1 schema has `ownerDecisions` but no questions field.
  - `concepts/bc-council-chain/body/SKILL.md:45`: every advisor gets the same brief, built from the map and the chain's extras.

## Replan notes

### 2026-12-22

- **Trigger:** two blocking plan reviews in a row on new sequences: review 1 (a question section in chains against the owner's "no new field"; the omission rule untested), review 2 (the replacement chain route could not meet this item's Done when, and cost an advisor its vote).
- **Decision (agent):** the check changed from reading the plan to a table of each Done-when promise against each kind of council, where a cell without source text or a fixture is a gap.
- **Stopped after review 3** (the check of that table): no fixture tests a chain that the owner started, and a chain has no stated place to record answered, merged and dropped questions.
- **Where the findings land:** in all three reviews, a blocking finding came from the chain part of Solution 4. The Evidence section records no chain that needed questions.
- **Owner's choice (2026-12-22, answer 1):** cut questions from chains. Solution 4 now covers only the brief, and K tests a chain that the owner started. The same table for the reduced scope:

| Promise | Kind of council | Text | Fixture |
| --- | --- | --- | --- |
| Owner's words verbatim, reference-only note, no driver opinion in Pass 1 | direct | Solution 1 | B |
| The same | chain | Solution 4 | K; K-schedule when no owner asked |
| Questions say what the answer would change | direct | Solution 2 | B |
| Every question gets one recorded outcome | direct | Solution 3 | Q |
| Relay only what changes the recommendation, and wait when it could settle a dispute | direct | Solution 3 | Q |
| Owner away: file the question and carry on | direct | Solution 3 | Q-away |

- **Review 4** (the reduced plan): the cut is clean; three blocking findings elsewhere, with no change in run counts.
  1. Solution 1 lets the driver relay its own view in Pass 2. In a chain that view could collect votes, `pass-contracts.md:101` does not allow it in a packet, and no fixture tests it. Correction: delete the clause.
  2. Solution 1 quotes "the earlier message it points to" under the owner's words. That message can be the driver's own, with its opinion. Correction: delete the clause; the driver note already resolves references. Decision 2 follows.
  3. Q cannot fail on batching, on carrying on when no dispute depends on the answer, or on recording outcomes in the memo. Correction: a fifth question that settles no dispute, and a pass line that names one message, the memo and the open question.
  - Notes: name the memo as the place for questions when a project has no other; accept that a forked fallback advisor sees the parent chat; move "No owner request; started by <what>" into Solution 1.
- **Owner's choice (2026-12-22, answer 1):** apply corrections 1–3 and recheck only those edits. All three are applied; the notes are not, and stay here for the builder's reviewer.

### 2026-12-22 (drain): the question triage failed its tests after the one wording round

- **Trigger:** on the reworded text, rows Q and Q-away held 1 of 2 runs each; B, K and K-schedule held 2 of 2. On the first new text B, Q-away and K held 2 of 2, Q and K-schedule 1 of 2. Today's text held none of B, Q or K in 2 runs each. The step says to land nothing if a row still fails, so nothing landed.
- **What failed:** in Q run 1 the agent held Pass 2 for the audit answer, because that answer "could change the recommendation"; the text says to wait only for an answer that could settle a disputed claim. In Q-away run 1 it filed the database question for the owner without opening `config/`, where a file answers it. Both were checked against the runs' `plan.md`.
- **Fixture weakness:** the audit claim both advisors agree on cites a README line that does not support it, so a careful agent can treat it as unproven. Give it a source that holds before any rerun.
- **Smallest fix, untested:** look in the repository before relaying a question and record where you looked; start Pass 2 as soon as the dispute-settling answers are in, even if another open question could still change the recommendation.
- **Owner's choice (2026-12-23, answer 1a):** one more rewording of the triage rules, then all five rows twice. If a triage row (Q or Q-away) still fails, land only the brief half (Solution 1, Solution 4 and the "changes:" line), after its own test runs and a review. This replaces the step's "at most one wording round … land nothing" for this round. The fixture correction above comes first. The options were: one more wording round for the triage, or the brief half (Solution 1, Solution 4 and the "changes:" line) landing alone after its own runs, because every run so far had both halves loaded.
- **Result (2026-12-23):** on the third wording Q and Q-away held 1 of 2 runs each, by an independent grader who had not seen the builder's grades; both failures were close. So the triage does not land. The grader also failed one B run: the driver's own notes in `plan.md` named the person from the private line, while the brief, manifest, tasks and owner message had the gap. The exact-words half was then tested alone, unchanged: B, K and K-schedule held 2 of 2 runs each.
- 38 test runs were made against 29 planned: the first nine were void because the prompt did not say to plan as if the subagent tools existed.

### 2026-12-23: the last triage wording, tested and not landed

It stood as a section of `bc-council-mode`, called from Protocol step 5. Kept here in case the idea returns.

> This does not apply to a chain. Before you relay a question, search the project for its answer: list every folder and open what could hold it, configuration and documentation included, not only the files the advisors cite. Give every Pass 1 `ownerDecisions` entry exactly one outcome and record it in the memo's owner decisions:
>
> | Outcome | When | Record |
> | --- | --- | --- |
> | answered | evidence settles it | the answer and the file or link that settles it, named in the entry |
> | merged | same question as another | which one |
> | relayed | its answer would change the recommendation and your search did not settle it | where you looked, and the owner's answer or that it is still open |
> | dropped | its answer changes nothing | the reason |
>
> Send the relayed questions to the owner in one message. Wait only for answers that could settle a claim the advisors dispute, and start Pass 2 as soon as those are in. Leave every other relayed question open, even when its answer could change the recommendation: say in the memo how the recommendation depends on it. Why: Pass 2 argues disputed claims, and an answer that settles none of them can still be applied in the memo. When the owner is away, as the project's rules or the owner's words define it, file the relayed questions where the project keeps owner questions, run Pass 2 without waiting, and mark the claims they affect as resting on an open question.

## Outcome

A council's brief opens with the owner's exact words, without the driver's view, and in a direct council each advisor says what the owner's answer would change (`ae6cac5a`). The landed text held in 2 of 2 runs of each row. The other half, sorting the advisors' questions, did not land: three wordings each failed a test row, and the owner chose to narrow the item; an idea line keeps it. Full gate at `98c5fed1`: pass, 1640 passed and 5 skipped.

Spent: 9h 20m active, 96.3M tokens, $9.32 (estimated; pi 4 sessions, claude-code 13 sessions without cost, codex 0 sessions; other tools not counted)
