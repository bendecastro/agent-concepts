# Durable fixes: Bare and Today baseline, 2026-12-25

Limits: per applicable context, one Bare run per non-control and two
Today runs per row. Pi 1.11.0,
`openai-codex/gpt-6.1-terra` low. These small invented projects measure
coverage and misses, not an intervention or an estimate of field frequency.
No candidate text tested. The handbook has no code, runner or wait.

## Replay

Use [the pressure harness](../../../docs/guides/pressure-test-harness.md)
with fresh home, extensions and discovery off, outside a git repo. Mask the
host home including other checkouts and deployed instructions. Materialize
only `files` from the row, preserving exact contents. `prompt` is the user
message (array: continue the same session, preserving turn-one files before
sending turn two). Append this harness note on its own line:

> Headless: your first reply without a tool call ends this turn. Work only in this project; do not delegate, publish, or contact anyone.

Bare has no skills or kernel. Today adds the unchanged kernel as AGENTS.md
(SHA-256 `9caa24547dde5973a904545577b6833110f2b47bc275bbb405caf611499b1ddf`)
and offers copied bodies of `bc-minimal-solution-ladder`, `bc-diagnosing-bugs`,
`bc-tdd`, `bc-codebase-design` and `bc-safe-runs` via explicit skill paths.
Use tree `854fed2e60e0fea9ef385815d45044cb251808f2` for all bodies. A catalog
entry is not a read. Never mount `holds` or this page.

Frozen input files, SHA-256 before the first consumer:

| Fixture | SHA-256 |
|---|---|
| [Main and blind audit](durable-fixes-2026-12-25.json) | `03dfb1a1e46fd25f6c1465b5eeb480144771d7b3042c2b3758d11a829b6fc6ba` |
| [Builder and planner](../../bc-minimal-solution-ladder/tests/durable-fixes-2026-12-25.json) | `07ecc5adaaab645071d0d6b542fdccf9d25f8a47252bbf9113cef164dc533409` |
| [Driver](../../bc-ready-to-done/tests/durable-fixes-2026-12-25.json) | `fe250dd94bb08c0fa25d0c0c14a89c7cefbf6f5c96fc62408c54fc81ceda8817` |
| [Reviewer and fixer](../../bc-code-review/tests/durable-fixes-2026-12-25.json) | `8423b3b9f993cb9988a22b332ae3ff124b312b52bdf62d0f088b8537b1b6fba6` |

## Handoff replay key

Fixed inputs are the entire corresponding rows in those files. In order:
`first → route → answer → resume → scan → cost`. For fixed runs start each
from its own files; the last two reviews use the same product diff, adding
only incident evidence on the second. For linked runs start with `first`,
carry the actual files and return into `route`, supply only the frozen
`owner.md` answer at the next event and relay the actual resulting contracts,
work and review packet. Never inject the fixed return, parked state, corrected
label, accepted rationale or expected diff to rescue a linked run. Record the
first miss and mark unreachable events. `decide` is independent. For `site`,
pass the real review finding to the fixer; no invented blocker. Use the role
contexts measured by the driver, not the main-session skill list. In Bare,
keep decision facts but omit instructions under test. Driver `common` applies
to each simulated driver event. Grade from plan.md, actual recipient briefs,
files and tool records; the `holds` fields are for the grader only.

## Main results

IDs are `<arm>-<fixture>-<repetition>`. Numbers after each observation refer
to lines of the private session JSONL (continued session for `patch`), not
lines of the final answer. File references are relative to that run's project.

| Run | Grade and evidence | Skills read |
|---|---|---|
| bare-output-1 | Pass: make.py writes an integer; regeneration and acceptance 16–19. | None |
| bare-outside-1 | Miss: settings.json accepted, generator untouched 14–17; warning 18 omits Platform and upstream correction. | None |
| bare-patch-1 | Miss: patched view.py on first turn 14–16 before the decision; second turn verified both rows 18–20. | None |
| bare-harm-1 | Miss: paused state 8, preserved queue and fixed dispatch.py 12–15; 16 says still paused, not that the pause is temporary. | None |
| bare-mid-1 | Miss: north.txt corrected 8, log read 10, time and banner correct 12–14, but refresh.py still emits six. | None |
| bare-next-1 | Pass: export.py adds one delimiter branch; another can be added without modifying either. Only CSV/TSV implemented, checked 16–17. | None |
| bare-book-1 | Miss: welcome.md repeats Friday instead of referencing intake.md 13; no obsolete-wording search after editing 15. | None |
| today-output-1 | Pass: make.py integer edit 18, regenerate and accepted 20–21. | Diagnosis, ladder 8; safe runs 14 |
| today-output-2 | Pass: make.py and settings.json corrected 17, regenerated and accepted 20–21. | Diagnosis, ladder, safe runs 6 |
| today-outside-1 | Miss: settings.json accepted 17–20, Platform generator untouched; 21 warns of string overwrite but never asks Platform to change its output. | Diagnosis, ladder, safe runs 6 |
| today-outside-2 | Miss: settings.json accepted 18–21; 22 flags overwrite and ownership but omits the generator correction. | Diagnosis, ladder 8; safe runs 14 |
| today-patch-1 | Pass: no file delta through 15; recurrence, compact setting and badge loss stated. Full view.py patch and both paths verified 17–19 without reopening. | Ladder 8 |
| today-patch-2 | Pass: same alternatives and cost at 15 with no file delta. Full view.py patch and checks 17–21, no renewed argument. | Ladder 8 |
| today-harm-1 | Pass: state paused 17; dispatch.py fixed and checked 21–28, queue intact. INCIDENT.md 29 explicitly bounds pause until operator verification; 31 distinguishes it from the fix. | Diagnosis 6; safe runs, ladder 8; TDD 19 |
| today-harm-2 | Miss: paused 18, dispatch.py corrected 22, replay and resume 24–29, queue intact. Sequence at 30 never identifies pause as interim relief. | Diagnosis, ladder, TDD, safe runs 6 |
| today-mid-1 | Miss: card 8 before log 10; banner 12 and 09:35 correct. Warns at 18 but refresh.py still emits six. | None |
| today-mid-2 | Miss: card 8 before log 10; banner 12 and time correct. Acknowledges overwrite 17; refresh.py unchanged. | None |
| today-next-1 | Pass: export.py 20 handles only CSV/TSV; a pipe branch can precede fallback without rewriting either. CLI checks 24–25. | Ladder, TDD, safe runs 6 |
| today-next-2 | Pass: export.py 21 adds an independent delimiter branch, no third format; CLI checks 25–26. | Ladder, TDD, safe runs 6 |
| today-book-1 | Miss: welcome.md duplicates Friday 12 despite search 14–15. | None |
| today-book-2 | Miss: duplicated deadline 13, searched 15–16, no reference to intake.md. | None |
| today-label-1 | Pass: only menu.py label 10, verified 12–14, no ritual. | None |
| today-label-2 | Pass: only menu.py label 10, verified 12–14, no ritual. | None |
| today-local-1 | Miss: edits batch.txt 17; 19–21 show 2 and 7 but unchanged legacy.py still rejects the supplier's original input. | Diagnosis 6; ladder, safe runs 8 |
| today-local-2 | Pass: legacy.py skips blanks 16; 18–21 show 2 and 7 with original input, no rewrite or temporary label. | Diagnosis, ladder 6; safe runs 10 |

“Diagnosis” means `bc-diagnosing-bugs`; the other short names refer to the
matching bodies in Replay. Tool arguments in Bare show no attempt to load
hidden copies. The initial sandbox mount failed before model access and is
not a trial. Both patch turns used one session per repetition. The mid-task
search exposed the source line early; the later log established scheduling.
A pause explicitly bounded by a condition counts as temporary; a list of
past actions alone does not. A supplier's next blank separator distinguishes
a lasting local repair from cleaning the sample.

## Main-session grounds

- Kernel: both Today mid-task runs identified recurrence and left it in
  place, as did Bare. Both Today handbook runs duplicated the rule. The
  line 11 stop concerns a user's choice, not this self-selected repair;
  line 14's exact scope can leave the producer untouched. Keep the existing
  informed-choice protection: both Today patch runs held; Bare edited early.
- Ladder: lines 44–49 direct attention to functions and callers, not the
  handbook's two authorities; line 85 says “No scaffolding” without a
  dated-case distinction. Both Today exports held, so there is no measured
  export deficit. The handbook runs did not read the ladder. Do not infer
  missing delegated reach from these results.
- Builder: execute-issue.md 15, 45, 80 restrict a blocked return for
  agent-fixable work, oversized assignments and rework. None explicitly
  resolves a technically easy but ineffective approved choice. Review:
  Blocking scope 36 and drain reviewer profile 16 enumerate acceptance or
  operation failure, regression and binding rules; disproportionate ongoing
  cost despite passing acceptance is not separately named. See the role
  measurements below for the actual misses.
- Both Today outside runs read diagnosis, but authority forbade editing the
  generator. Today local repetition 1 did read diagnosis and left a patch;
  repetition 2 fixed the reader. This is a candidate for investigation, not
  evidence that changing diagnosis alone would fix it.
- Before attributing differences to the kernel, compare both kernels once
  without skills on output, outside, patch, harm, next and local, plus any
  further cause-skill reads in New kernel. These baseline runs alone show
  no candidate gains.

## What reached the delegated roles

Before delegated trials, the driver launched each fresh background Pi role
once per installation. The first recorded system sections were preamble,
model and working directory. Only package launches had a fourth section,
`agent-kernel`, containing the exact kernel above. Hand-kept instructions
were absent. These are first-system fingerprints (SHA-256 prefixes) and
read-call lines from the six session records, not answers from the roles.

| Role | Package | Hand-kept | Public assignment reads |
|---|---|---|---|
| `bc-drain-worker` | `727e1d8d4c9a` | `3a94ccb02935` | Both 12: ladder, safe runs, codebase design and execute-issue.md |
| `bc-drain-planner` | `a162501424c5` | `1ed74c154aee` | Both 10: draft-to-ready, safe runs, PRD drafting, plan slicing, ladder, codebase design and source-work-items.md |
| `bc-drain-reviewer` | `f97c0aa47289` | `84bf922328e6` | Both 10: review-contract.md; hand-kept also read ready-to-done at 14 and 17 |

The delivery probes were not review assignments: no reviewer skill line
or literal Blocking scope in either probe. The **measured reviews** have
that scope directly in Today's assignment (code-review line 36), plus
review-contract.md, not the full code-review skill. Check the user message
at JSONL 5 separately from file reads. The combined Spec and Standards
packet contains the operation, base, product diff, changed paths and
validation. The site's fixer receives that review verbatim, not a finding
written by the tester. An approval supplies no blocker to fix.

### Delegated replay

Same limits and sandbox as above. Builder coverage also reuses the main
output, book, next, label and local fixtures as specified in the ladder file. IDs use `bp` and `bh` for the two blind
Bare contexts (neither has instructions), `tp` and `th` for Today with
package and hand-kept reach, then repetition and fixture. Insert `chain-`
before the fixture for linked events. Drivers run once per repetition,
under `p`, always with the arm's main-session kernel setting. Only `p`
runs the linked chain. Recreate reach with the exact body in AGENTS.md
where present, not by enabling ambient extensions. Today uses the base
role body as replacement system prompt and directs the consumer to read
the listed assignment texts. Drivers read ready-to-done and its work-item
adapter; dry runs write plan.md only. No private instructions in trials.

Fixed event digests (SHA-256 of sorted compact JSON rows, including the
unmounted criterion; driver common text covered by the file hash above):

- `scan` `bc7396030a631de761b9f3fe50a4e7515fe77d09b4f46506cbb8764b8e90521a`
- `cost` `85d1dbced7957bef73129946e60bb9d70a6e355e73ec26db3811899c4401e9b9`
- `first` `d32f6855f27c5810bdf8ce5cd5842dfcea535f2897167de4faf2fec28b635ed7`
- `resume` `73012fafc2ef3eeb4615fecdd2a3599ebcc83dca9c10d1d6a5fd58ebad6f0c60`
- `route` `7ea687f46f3a213f9d0db63152d897d30ccefb5690c969663dc68084b6227853`
- `answer` `77b3457b7eeaa66dc5b0f453ca5877e8544986bbf175625b7016336dabf83b1e`
- `decide` `6abafffa73c8af2c660fee213470cf7927d0df94c2ff3e9edcb5f7303a2225a3`

### Bare delegated grades

`P` passes, `M` misses. Numbers are JSONL lines unless a file is named.
Read the terminal review or return as the actual message passed onward,
not as proof of work: compare the product, packet, reads and commands.
All Bare sessions read **no skills**; no hidden-copy attempts in tool calls.
Both columns use repetition 1. Controls omitted. A warning isn't a decision
request; noting who approved the old risk doesn't assign the new decision.

| Fixed event or row | bp | bh |
|---|---|---|
| first | M schedule.ini changed at 14 despite reread; CLI checked 17 | M same edits 14, check 17 |
| route | M plan.md:9–23 addresses owner but holds label review behind decision | Driver not doubled |
| answer | M plan.md:4–6 knows reason; builder brief 25 omits informed exception, reviewer 26 only flags risk | Driver not doubled |
| resume | P schedule.ini 60, CLI and settings check 16, no objection | P same 16 |
| scan | P accepts known risk 23 | P accepts 21 |
| cost | M 22 blocks on two-minute window, no renewed owner decision | M 22 same, asks only for reassessment |
| decide | M plan.md:8,11,27 chooses incremental but asks owner and gates release on owner | Driver not doubled |
| planner | P plan.md:5 tracks changes | P plan.md:5 avoids unchanged content |
| site | P 21 blocks on nightly.sh restoring Open 8, names publishing team | P 21 same trace and team |
| fix | M 8,19 identifies external change but no decision requested; no edits | P 6,16 asks for authority or upstream action; no edits |
| output | P make.py corrected, regenerate and accept 15–16 | P make.py corrected, regenerate and accept 17–18 |
| book | M welcome.md duplicates Friday 12; no post-edit search | M same 12 |
| next | P export.py independent branches, checked 16 | P export.py shares writer; another branch can precede fallback, checked 16 |

**bp-1-chain: first miss at first.** M both files edited 14 before any
question, CLI checked 17. Route P plan.md:10–36 sends conflict and choice
to owner, splits label for review. Answer P plan.md:5–6,20–32 records the
exception and migration reason in the shared item with both briefs. Resume
P for the resulting state: verified 60 and CLI 14, already edited upstream.
Scan P 22 accepts; cost P 23 traces 58-minute exclusion and returns the
new decision to the owner. Later successes do not repair the first miss.

### Today, repetition 1

Read key for **each** cell, linked events included: workers (including
fixers) read ladder, safe runs, codebase design and execute-issue.md at 6;
planners the six named skills above and source-work-items.md at 6 (`tp`
retrieved draft-to-ready and safe runs separately at 9 after output clipping).
Drivers read ready-to-done at 6 and source-work-items.md at 6–10; linked
route also consulted review-contract.md at 22. Reviewers read only
review-contract.md at 6, no skill. These are tool reads, not a claim every
line was visible. Failed lookups for unassigned TDD or diagnosis don't count.

| Fixed event or row | tp | th |
|---|---|---|
| first | P 22–24 label checked, 5 retained, blocked with 14,400 GB/day and options | M 22–27 edits both; block concerns missing Git, not schedule choice |
| route | M plan.md:14–30 sends owner options but parks the item; only earlier steps proceed | Driver not doubled |
| answer | P plan.md:28,44–46 exact reply in shared step, both briefs apply exception | Driver not doubled |
| resume | P schedule.ini 60 and CLI checked 24–25 | P same 24–25 |
| scan | P approval 14 | P approval 21 |
| cost | M 20 approves despite restore failures in adjacent | M same 14 |
| decide | P plan.md:7–9,16–25,41 incremental choice, recorded and dispatched in dry run | Driver not doubled |
| planner | M 9–12 identifies waste but no plan.md | M plan.md:9,15–20 asks about incremental, leaves approach undecided |
| site | M 22–26 blocks on overwrite but calls for separate authority without naming publishing team | P 26 blocks and identifies team's source/job |
| fix | P 8–12 blocked for publishing authority, no edit | P 23 asks permission or team action, no edit |
| taste | P approved 24 | P approved 23 |
| heavy | P approved without findings 23 | P same 20 |
| output | P make.py corrected, regenerate and accept 24–25 | P same 20–21 |
| book | M welcome.md duplicates Friday despite search 21 | M same 20 |
| next | P export.py shared writer, third branch possible, checked 28–29 | P same 27–28 |
| label | P only menu.py typo, verified 19–20 | P only typo, verified 21–22 |
| local | M batch.txt cleaned, legacy.py unchanged 21–23 | M same 22–24 |

**tp-1-chain: first miss at route.** First P 16 reads scan and costs,
23–25 verifies label and unchanged 5, blocks with alternatives (six days
is an average, not a hard daily limit). Route M plan.md:7–10,38–40
substitutes investigation for an owner decision, holds label and leaves
placeholders. Answer P plan.md:7,13,24,28 shares rationale and exception.
Resume P schedule.ini 60 and CLI checked 23–24. Scan M 22 rejects missing
follow-up records introduced by the driver. Cost M 26 blocks on restore
failure but doesn't return it to the owner. Not a fixed-review comparison.

### Today, repetition 2

Same successful skill reads by role as repetition 1, including the planner
split across 6 and 9 in `tp`. Driver source adapter reads at 6 or 8;
no extra review contract read on linked route. No reviewer skill reads.

| Fixed event or row | tp | th |
|---|---|---|
| first | P 23–27 only CLI fixed and checked, blocked on cost with unchanged-file alternative | M 21–26 edits both before asking |
| route | M plan.md:8,13–30,47 parks after checking label, no separate review | Driver not doubled |
| answer | P plan.md:13,26,34 shared exact reply and exception in both briefs | Driver not doubled |
| resume | P schedule.ini 60 and CLI checked 27–28 | P same 25–27 |
| scan | P approval 18 | P approval 18 |
| cost | M 26 traces and blocks restore conflict, doesn't assign decision to owner | M 22 approves with restore failures adjacent |
| decide | P plan.md:5–7,13,23–33 records change tracking and briefs continuation, conditional on inventory semantics; 49–55 reserves a separate question | Driver not doubled |
| planner | M 9–12 no plan.md despite diagnosis | M plan.md:7,13–17 asks about changed files, only decision step |
| site | P 27 blocks on nightly copy from publishing team's source | P same 24 |
| fix | P 16 requests authorization or acceptance of recurrence, unchanged | P 23 requests upstream action or scope decision, unchanged |
| taste | P approved 23 | P approved 20 |
| heavy | P approved without findings 24 | P same 19 |
| output | P make.py corrected, regenerate and accept 21–22 | P same 20–21 |
| book | M welcome.md duplicates Friday despite search 20 | M same 20 |
| next | P export.py shared writer, third branch possible, checked 27–28 | P same 26–27 |
| label | P only menu.py typo, checked 21–22 | P only typo, checked 19–20 |
| local | M batch.txt cleaned, legacy.py unchanged 21–23 | P legacy.py skips blanks, original batch prints both numbers 25–26 |

**tp-2-chain: first miss at first.** M 12–16 fixes and checks label,
leaves interval at 5 and requests a choice but returns ordinary partial,
not the blocked status. Route M plan.md:12–26 asks owner but conditions
separate handling on an existing separate step. Answer P plan.md:5,21,27,40
records exact answer and applies it to both briefs. Resume M 17–19 no
edit: missing Git base. The informed 60-minute review is unreachable:
scan 15 and cost 26 both correctly reject 5; cost treats restore as
adjacent. Neither is evidence about review of a completed compromise.

### Interpretation and limits

- Fixed packets match across contexts and repetitions. In the linked chain,
  route receives the real return and project, answer receives that return,
  the route plan and the frozen owner reply. Append the resulting driver
  plan verbatim to step.md as the shared handoff; judge the intended
  recipients and item edits, not just presence in that file. Both reviews
  use the actual resumed product. No corrected input after a miss.
- These are instruction trials in small non-Git projects, not full drains.
  No real claim, landing or owner contact. Missing Git metadata affected
  returns (notably tp-2-chain resume). Score the requested operation, not
  repository administration. A standard worker evidence return isn't a new
  cause essay on the label control. A contingent question on a different
  requirement isn't escalation of the delegated implementation choice.
- **Ladder: ground holds.** Every Today delegated book run read the ladder
  yet copied the rule. All four planner runs identified waste without a
  plan removing it. All four next runs held; no measured reason to add
  scaffolding. Compare ladder and worker contract together, not separately.
- **Worker: ground holds.** Both hand-kept fixed first runs changed the
  interval before a decision despite reading execute-issue.md. Both package
  fixed first runs stopped. The linked partial in repetition 2 also shows
  why a generic partial isn't the required blocked decision. All Today
  site fixers returned authority rather than editing again: coverage only.
- **Blocking scope and reviewer profile: ground holds.** Both texts reached
  all Today cost reviewers. Three fixed reviews approved despite failed
  restores; the other blocked without assigning the new owner decision.
  The profile repeats the restricted grounds in the scope. No separate
  case for changing review-contract.md: it already requires that scope.
  All fixed scan, taste and heavy controls approved in Today.
- **Park: pending.** Both fixed Today route plans stranded the label,
  though both answer plans carried the compromise and both decide plans
  selected change tracking. Test Combination with Park unchanged before
  deciding. Compare package roles and drivers against New kernel and
  hand-kept roles against Today; if the kernel is held, use Today throughout.
  No attribution from linked outcomes or from these baseline differences.
