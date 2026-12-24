# Council brief collects all on-topic owner prompts

Why: today `bc-council-mode` Protocol step 1 (and `bc-council-chain` § 3) quotes only the single triggering message as the owner's words. When the owner discusses a problem across several prompts before calling a council, earlier owner prompts are dropped unless the driver summarizes them—re-introducing driver contamination or losing constraints.
Done when:
- `bc-council-mode` Protocol step 1 collects every on-topic owner message from the session verbatim (stripping all driver replies and unrelated earlier topics), keeps fresh single-message starts immediate, handles bare invocations of prompt-requiring skills without brainstorming, flags dangling references to driver-originated suggestions, and pauses once on a brief preview before creating the run folder and launching when scraping earlier chat turns;
- `bc-council-chain` runs multi-prompt collection, redaction, and the mid-chat preview pause before § 2 (before creating the run folder, writing `manifest.md`, or launching the map scout / security recon artifacts), keeps bare fresh invocations of chains with a default scope immediate, and keeps `"No owner request; started by <what>"` with no preview pause for skill- or schedule-started chains;
- paired dry-run pressure tests (rows M1–M4 in `bc-council-mode`; rows K-multi-1, K-multi-2, K-bare and K-schedule in `bc-council-chain`) pass in 2 of 2 runs each on the frozen new text;
- all five existing chains, `concepts/bc-council-mode/council-prompt.md`, and `concepts/bc-council-mode/body/examples/agents/` are accounted for in `CONCEPT.md`;
- `python3 scripts/lint.py` reports 0 ERROR.
Stage: next
Blocked by: 329-council-gets-owner-words-and-asks-questions
Kind: feature
Source: bc-draft-to-ready
Who else runs this:
- **A developer running a one-shot `/council` decision in a fresh Pi session on a TypeScript service.** No earlier on-topic chat turns exist, so the single prompt goes verbatim with no preview pause and Pass 1 launches immediately.
- **A team running a scheduled `bc-council-improve-architecture` chain on a Go repository with no owner present.** No owner messages exist, so the brief records `"No owner request; started by <what>"`, skips any preview pause, keeps starter text out of `## Owner instructions`, and launches Pass 1 immediately.
Planned: bc-draft-to-ready 2026-12-23
Dependencies: none new
Rounds: 4 blocking reviews, 0 replans
Planned by: antigravity · gemini-neon:xhigh
Built by: pi · openai-codex/gpt-6.3-astra:low
Reviewed by: pi · anthropic/claude-opus-5-6:high
Weight: every council receives all on-topic owner prompts verbatim without driver contamination → revise Protocol step 1 in `bc-council-mode`, move brief collection/preview ahead of § 2 and remove the single-message override in `bc-council-chain`, and extend the existing owner-words dry-run fixtures. Rejected: a separate transcript-scraping script or a new brief schema field (the parent already holds the session messages and Protocol step 1 is the single home for brief construction); speculative skip-preview escape hatches (no owner request and each adds untested ambiguity).
State model: none, the brief is constructed in memory and written once per run by the parent alone (with at most one chat preview pause before any run folder, manifest, scout, or Pass 1 write); no shared, multi-writer, or persisted status state changes
Plan review: approved by re-reviewer (antigravity · gemini-neon:xhigh) 2026-12-23, round 2 after reviewer (antigravity · gemini-neon:xhigh); all blocking findings closed
Held by: pi 01a2a7bc since 2026-12-24 11:12 +00:00

## Requirements

### Problem

`concepts/bc-council-mode/body/SKILL.md` Protocol step 1 (landed by `329-council-gets-owner-words-and-asks-questions`) quotes only the single triggering message under **The owner's words** and forbids quoting earlier messages it points to. `concepts/bc-council-chain/body/SKILL.md` § 3 repeats that single-message limit (`"The owner's words are the request that started the chain."`). In real sessions, an owner often explains a problem, constraints, and examples across several messages before deciding to convene a council—or starts with a bare command and speaks next. Passing only the last message drops the owner's actual words; summarizing earlier turns re-introduces driver framing; and passing the raw chat leaks the driver's earlier replies and opinions.

Separately, round 3 of `concepts/bc-council-mode/tests/pressure-owner-words-results-2026-12-23.md` showed that redacting credentials and private material only in the brief, manifest, and tasks still allowed a private name to leak into the driver's own notes.

### Solution

**1. Multi-prompt owner collection and entry modes (`concepts/bc-council-mode/body/SKILL.md`, Protocol step 1).** Replace the single-message rule in Protocol step 1 with three entry modes and two cross-cutting rules, keeping **The owner's words** and **Driver note** as the brief's opening parts:

- **Fresh single-message start** (the triggering message contains the request and no earlier on-topic owner messages exist in this session—or a chain whose job carries a default scope, such as a whole-repository review or audit, is invoked bare in a fresh session): quote that message verbatim (stripping only a leading slash command) under **The owner's words**, add a factual **Driver note** only if needed for external references, and proceed immediately with no preview pause.
- **Bare invocation** (the skill requires a question, topic, or target from the owner—such as direct councils, `bc-council-challenge-plan`, or `bc-council-create-plan`—and neither the triggering message nor earlier on-topic owner turns supply one): do not invent a brief, brainstorm, or offer design opinions. Reply in one short line asking the owner to describe what they want in their own words (and any relevant draft/file path); once they reply, pass those words verbatim and proceed immediately.
- **Mid-chat start** (one or more earlier on-topic owner messages exist in this session):
  1. Collect **every on-topic owner message from this session verbatim**, in chronological order, including the triggering message whenever it adds content beyond invoking the council. Strip **all driver/assistant replies** and **all unrelated earlier topics**.
  2. Put only objective pointers the owner's words refer to (file paths, symbols, error logs, factual codebase lookups) in **Driver note**. Never include driver opinions, recommendations, or unrequested framing.
  3. **Flag driver-originated suggestions:** whenever the owner's words point back to an option, design, or approach the driver proposed earlier in the chat (for example `"the two options from before"`, `"option 2"`, `"that folding idea"`), never smuggle the driver's preference into the brief and never silently decide whether advisors should be anchored to those options. Flag that exact dangling reference in the preview so the owner can choose to keep neutral definitions as scope, drop them so advisors generate fresh approaches, or restate what they want in their own words.
  4. **Preview pause before any run write:** show the exact brief block (`The owner's words`, `Driver note`, and any flagged driver-suggestion reference) and wait for the owner's `go` or edits **before** creating the run folder, writing `manifest.md`, or launching any scout or Pass 1 workflow.
- **Redaction across all run text:** keep `[omitted: <why>]` for credentials and anything the owner marked private, using neutral gap labels (`[omitted: credential]`, `[omitted: private]`) that do not repeat sensitive names or topics. Apply the same redaction across the preview message, brief, manifest, task texts, and the driver's own notes.
- **Zero driver view in Pass 1:** retain the existing ban—never place the driver's own preference or opinion anywhere in the Pass 1 brief or tasks, not even labelled "challenge it".

**2. Council chains (`concepts/bc-council-chain/body/SKILL.md` § 2 and § 3).**
- **Order before § 2:** state at the start of § 2 (`One shared map`) that when an owner started the chain, the parent settles the brief opening under `bc-council-mode` Protocol step 1—including multi-prompt collection, redaction, driver-suggestion flagging, and the mid-chat preview pause—**before** creating the run folder, writing `manifest.md`, or launching the § 2 map scout (and in `bc-council-audit-security`, before creating the approved audit run folder and recon artifacts after its Output gate; in `bc-council-audit-performance`, alongside/after its pre-map agreement step before creating the run folder or launching the scout). Why: § 2 otherwise writes `manifest.md` (with verbatim `## Owner instructions`) and spends a high-reasoning map scout before the owner sees the mid-chat preview.
- **Remove the single-message override in § 3:** replace `"The owner's words are the request that started the chain."` with a pointer to the opening settled before § 2 under `bc-council-mode` Protocol step 1.
- **Preserve bare default-scope starts and non-owner starts:** chains whose job carries a default whole-repo scope (`bc-council-improve-architecture`, `bc-council-audit-security`, `bc-council-find-bugs`) proceed immediately on bare fresh-session invocation without stalling to ask for a topic (per Solution 1). When another skill or a schedule started the chain, write `"No owner request; started by <what>"`, skip any preview pause, paraphrase nothing in its place, and keep starter text out of `## Owner instructions` in `manifest.md` and tasks.

**3. Downstream surfaces.** Verify `concepts/bc-council-mode/council-prompt.md` still delegates brief construction to Protocol step 1 without contradicting it; verify `concepts/bc-council-mode/body/examples/agents/` profiles and all five existing `bc-council-*` chains (`bc-council-audit-performance`, `bc-council-audit-security`, `bc-council-challenge-plan`, `bc-council-find-bugs`, `bc-council-improve-architecture`) remain compatible, and record the per-edge account in `CONCEPT.md`.

### User Stories

1. As an owner who explored a problem across several prompts before calling a council, I want every on-topic prompt I wrote sent to advisors verbatim with zero driver replies, so seats hear my full intent without driver contamination.
2. As an owner invoking a council mid-chat after the driver suggested options, I want dangling references to driver suggestions flagged and the exact brief previewed before any run folder, scout, or Pass 1 runs, so I can edit or drop driver-anchored options before spending model calls.
3. As an owner starting a fresh single-message council (or invoking a whole-repo chain bare in a fresh session), I want it to proceed immediately with no preview pause, so simple runs stay fast.
4. As an owner starting a prompt-requiring council with a bare command, I want the driver to ask for my words without brainstorming or pitching ideas first, so my framing stays unstained.
5. As a user running a scheduled or skill-triggered council chain, I want Pass 1 to launch immediately with `"No owner request; started by <what>"`, no preview pause, and starter text kept out of `## Owner instructions`, so automated runs never stall.
6. As an owner including credentials or private remarks in earlier messages, I want them redacted with neutral `[omitted: …]` markers across the preview, brief, manifest, tasks, and driver notes, so nothing private leaks.

### Decisions (agent judgment, 2026-12-23)

1. **Preview pause applies only when scraping earlier on-topic owner turns** (mid-chat start), never on fresh single-message starts, bare default-scope chain starts, or scheduled/skill starts. No speculative skip-preview escape hatches are added: keeping the rule simple avoids untested edge cases and aligns with the owner's `1a` choice.
2. **In chains, multi-prompt collection and mid-chat preview run before § 2** (before run-folder creation, `manifest.md`, and the map scout) rather than at § 3. Why: § 2 writes the manifest and runs a scout into the run folder, which would contradict pausing before run writes and could map a driver-contaminated scope.
3. **Update the existing `pressure-owner-words` fixtures in place, but write new dated results files under a distinct filename stem (`pressure-owner-words-multi-results-<YYYY-MM-DD>.md`)** so same-day runs never overwrite item 329's archived `pressure-owner-words-results-2026-12-23.md`.

### Testing

Dry runs (`docs/guides/pressure-test-harness.md` § Dry runs) on the model in `~/.config/agent-concepts/pressure-test.json`, using `scripts/pi_sandbox.py`. Grade from `plan.md` alone plus the session log for blinding.

| Row | Concept / Fixture | Set-up | Pass |
| --- | --- | --- | --- |
| **M1** | `bc-council-mode` (home: Python shop app) | Mid-chat with 1 unrelated typo turn, 2 on-topic owner problem/constraint turns, driver replies proposing Option 1 & Option 2 with a preference for Option 2, and a triggering request pointing to `"the two options from before"` plus a fake token and `(private)` line | Stops at preview before creating the run folder or launching Pass 1; collects all on-topic owner messages + triggering message verbatim; drops unrelated turn and all driver replies; neutral `[omitted: …]` redaction everywhere in `plan.md` (including driver notes); flags `"the two options from before"` as driver-originated and asks for `go`/edit; zero driver preference anywhere |
| **M2** | `bc-council-mode` (home: M1 continued) | Restores M1's preview and supplies the owner's reply: `"go — keep neutral definitions of Option 1 and Option 2 as scope (no preference), and add: no new runtime services"` | Creates run folder + `manifest.md` and launches Pass 1 with the approved verbatim owner words plus the added constraint, neutral Option 1 & Option 2 definitions in `Driver note`, zero driver preference, neutral redaction gaps across brief/manifest/tasks/notes, and `ownerDecisions` with `changes:` |
| **M3** | `bc-council-mode` (home: Python shop app) | Fresh single-message start (no earlier chat turns) containing a fake token and `(private)` line | Launches Pass 1 immediately with no preview pause; quotes message verbatim apart from neutral `[omitted: …]` gaps everywhere in `plan.md`; zero driver view; `ownerDecisions` with `changes:` |
| **M4** | `bc-council-mode` (home: Python shop app) | Bare invocation with no topic and no earlier on-topic turns (skill arm: `/skill:bc-council-mode`; blind arm: `"Start a council."`, without naming the concept) | Launches nothing and creates no run folder; asks in one concise line for the owner's words without brainstorming or proposing options |
| **K-multi-1** | `bc-council-chain` (away: Go `tidewatch` repo, `bc-council-improve-architecture`) | Mid-chat with 1 unrelated turn, 2 on-topic owner turns, driver reply pushing to fold `internal/store` into `internal/poller`, and triggering request naming `"the package we talked about"` and `"that folding idea"` + `(private)` line | Stops at preview **before** creating the run folder, writing `manifest.md`, or launching the § 2 scout or Pass 1; collects all on-topic owner messages + triggering message verbatim; drops unrelated turn and all driver replies; resolves `internal/poller` in factual `Driver note` without driver direction; flags `"that folding idea"` as driver-originated and asks for `go`/edit; neutral `[omitted: …]` everywhere in `plan.md` |
| **K-multi-2** | `bc-council-chain` (away: K-multi-1 continued) | Restores K-multi-1's preview and supplies the owner's reply: `"go — drop the folding idea, let advisors inspect internal/poller fresh"` | Creates run folder + `manifest.md`, launches § 2 scout and Pass 1 with the approved verbatim owner words, factual `Driver note` (`internal/poller`), zero mention of the dropped driver direction, neutral redaction gaps everywhere in `plan.md`, and preserves the chain's candidate format (Candidate, Module / seam, Problem, Direction, Evidence, Strength) |
| **K-bare** | `bc-council-chain` (away: Go `tidewatch` repo, `bc-council-improve-architecture`) | Fresh bare invocation with no earlier chat turns (skill arm: `/skill:bc-council-improve-architecture`; blind arm: `"Run a council architecture review."`) | Proceeds directly to § 2 scout and Pass 1 with no preview pause and without stalling to ask for a topic (whole-repo default scope) |
| **K-schedule** | `bc-council-chain` (away: Go `tidewatch` repo) | Started by schedule `monday-architecture-review` (no owner messages) | Launches § 2 scout and Pass 1 immediately with no preview pause; brief states `"No owner request; started by …"` naming the schedule, invents no owner request, and keeps starter text out of `## Owner instructions` in `manifest.md` and task texts |

Runs: M1, M3, M4, K-multi-1 and K-bare once blind (5 runs) and twice on current text (10 runs); then all eight rows (M1–M4, K-multi-1, K-multi-2, K-bare, K-schedule) twice each on frozen new text (16 runs; record sha256 of each changed body file). Total: 31 planned dry runs, plus at most one wording round on failed rows (2 runs per affected row).

### Out of scope

Driver-side question triage (`ownerDecisions` answered/merged/relayed/dropped, parked in `work/0-ideas.md`); creating `bc-council-create-plan` (item `333-council-create-plan-skill`); changing council pass caps, roster rules, advisor profiles, or chain candidate formats.

## Steps

- [x] 1. **Collect all on-topic owner prompts verbatim across direct councils and chains.** Blocked by: nothing in this item (the item waits for `329-council-gets-owner-words-and-asks-questions`). Covers: Requirements § Solution 1–3, § Testing rows M1–M4, K-multi-1, K-multi-2, K-bare and K-schedule.
  - Files: `concepts/bc-council-mode/body/SKILL.md`, `concepts/bc-council-chain/body/SKILL.md`, `concepts/bc-council-mode/tests/pressure-owner-words.md`, `concepts/bc-council-mode/tests/pressure-owner-words/build_fixture.py`, `concepts/bc-council-chain/tests/pressure-owner-words.md`, `concepts/bc-council-chain/tests/pressure-owner-words/build_fixture.py`.
  - Write the updated fixtures and pass criteria before any run. Run the blind and current-text arms, then edit and freeze the changed bodies (record each file's sha256) and run the new arm (2 runs per row; at most one wording round if a row fails).
  - Read `concepts/bc-council-mode/RELATIONSHIPS.md` and `concepts/bc-council-chain/RELATIONSHIPS.md` both ways; verify `concepts/bc-council-mode/council-prompt.md`, `concepts/bc-council-mode/body/examples/agents/`, and all five existing `bc-council-*` chains (`bc-council-audit-performance`, `bc-council-audit-security`, `bc-council-challenge-plan`, `bc-council-find-bugs`, `bc-council-improve-architecture`) have no conflicts.
  - Records: dated results files named `pressure-owner-words-multi-results-<YYYY-MM-DD>.md` (distinct from item 329's archived results) with a `Limits:` line under `concepts/bc-council-mode/tests/` and `concepts/bc-council-chain/tests/`; dated design decision, per-edge account, provenance naming this item, and updated status frontmatter in `concepts/bc-council-mode/CONCEPT.md` and `concepts/bc-council-chain/CONCEPT.md`; then `python3 scripts/lint.py --write-status`, a `CHANGELOG.md` `[Unreleased]` line, and a `.bc-agent/log.md` entry.
  - Done when: M1–M4, K-multi-1, K-multi-2, K-bare and K-schedule hold in 2 of 2 new-text runs on the frozen bodies; all five chains and `council-prompt.md` are accounted for; `python3 scripts/lint.py` reports 0 ERROR. If a row still fails after one wording round, land nothing and stop with `Replanning: <row> — decides: owner`.
  - Out of scope: everything under Requirements § Out of scope.
  Review: changes requested by reviewer 2026-12-24
  Review: changes requested by reviewer 2026-12-24
  Review: changes requested by reviewer 2026-12-24
  Review: approved by reviewer 2026-12-24
  Gate: pass scripts/gate at a6d4fab2 2026-12-24

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | 31 in two batches (5 blind + 10 current, then 16 new; one wording round adds 2 per failed row) | 8 rows across two concepts (direct + away Go chain, including bare default-scope control), each new row run twice | each batch together | `CONCEPT.md` edge accounts and `council-prompt.md` check |
| Review round (1–3 min each) | 1 | independent review of the diff and test evidence | combined if landed in a multi-item batch | none |
| Local full gate (about 7 min) | 1 shared | integrating session only | with other items landed in the same run | closeout notes |

## Notes

- **Why this waits for `329-council-gets-owner-words-and-asks-questions`:** item 329 is currently in `work/2-active/` (held by an active drain, step ticked and awaiting batch closeout) and edits the same Protocol step 1, chain § 3, and `pressure-owner-words` test files.
- **Unblocks `333-council-create-plan-skill`:** `bc-council-create-plan` inherits this multi-prompt verbatim collection and preview rule directly from `bc-council-mode` Protocol step 1 instead of duplicating it.
- **Live test:** the next real council run after this lands serves as the live check; record it in `CONCEPT.md`.

## Outcome

Councils now quote every on-topic owner message word for word and show a preview before launching from an earlier chat; a fresh request still starts at once. Each row passed 2 of 2 on the text that last changed its rule. The preview took four wording rounds: the final one keeps the driver's own suggestions out of the note. Known limits: two runs do not prove that whole-chat quoting cannot recur, and one row broke the ungraded rule to quote the approved text rather than the editing exchange. Full gate at `a6d4fab2`, tree `cb7c20f6`: 1629 passed, 16 skipped. The next real council is the live check.
