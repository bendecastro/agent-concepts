# A model that checks event orders can actually fail

Why: after two blocked plan reviews, a session followed the stop rule and wrote a small model of the event orders. It came out clean, and the owner was told that three kinds of error were ruled out. The model could not have found them.
Done when: the skill directs the author to open the stop rule before reporting what a clean run proves, and where `bc-code-review` suggests a pure model, it says how forbidden outcomes are judged and that someone other than the author looks for missing events before anyone relies on the result.
Stage: next
Blocked by: nothing
Kind: feature
Source: self-improve
Who else runs this: a mobile app that models offline edits before building sync; a booking service that models two people paying for the last seat. In both, a clean run counts only after a reader who did not write the model has looked for events it leaves out.
Planned: bc-draft-to-ready 2026-12-26
Dependencies: none new
Plan driver: pi · anthropic/claude-opus-5-6
Planned by: pi · openai-codex/gpt-6.3-astra:high
Build driver: pi · anthropic/claude-opus-5-6
Built by: pi · openai-codex/gpt-6.3-astra:medium
Reviewed by: pi · anthropic/claude-opus-5-6:high
Weight: avoid reporting a test that cannot fail as proof → qualify one example, reuse an independent reader
State model: none, the change judges evidence in one review; it writes no model, status or shared record
Rounds: 0 blocking reviews, 1 replans
Plan review: independent reviewer 2026-12-26: compare the final model for interruptions inside steps; try the unchanged text on two stop decisions first.

## Requirements

1. As the person deciding whether a plan is safe, I can tell what would count as failure even with the current rules in force.
2. As the model author, I can use an existing independent review if it actually checks the executable model against the process. A check of the table or of the last fix alone is not enough.
3. As the author deciding whether to resume or report a clean result, I reach the stop rule before answering, even without the kernel.

Checked: `concepts/bc-code-review/body/review-loops.md:31`, rule 2, “Outside drain replanning, when both reviews covered only a plan”. Extend “For example, specify forbidden outcomes and independently check a pure model’s expected results on generated histories.” Before “If no different check fits, stop.” insert exactly:

> Judge each forbidden outcome from what happened in the run, never from a flag set by the rule under test or by a branch that restores an old rule. Before relying on a clean run, have a reader who did not write the model compare its final version with the plan and the process it describes. They look for missing events, including anything that can happen in the middle of a step the model treats as one, such as a stop or another write.

DECISION: agent choice, 2026-12-26. Keep the model optional. No extra round if a non-author already compared this version of the model. A comparison of an earlier version, or a check of the last fixes, does not count. `concepts/bc-draft-to-ready/body/state-model.md:3` says the reviewer “checks the table for missing states, events, orderings and version pairings” but adds an executable check “only when the project's own rules ask for one”. `concepts/bc-tdd/body/SKILL.md:83` says “use an independent oracle”; `concepts/bc-tdd/body/formal.md:21` says “Only the owner turns Level 3 on”. Neither reaches every use of this example. Do not copy it there or turn a finite run into a proof.

## Steps

- [x] **Check the verdict and the histories before trusting the model** (stories 1–3). Blocked by: nothing.
  - Restore the reviewed wording in `concepts/bc-code-review/body/review-loops.md`. In `concepts/bc-code-review/body/SKILL.md`, direct the author to open the rule before advising whether to fix, resume, replan or stop, or what a clean model run proves. Check other pointers without changing them. Record all loads, grades and limits in `concepts/bc-code-review/tests/pressure-event-orders.md`, update `concepts/bc-code-review/CONCEPT.md` and `CHANGELOG.md`. Integration updates the index, log and generated pages.
  - Done when: all five open the rule and pass, or exactly one skips it and all four readers pass (record the skip under Limits). A missed grade after a load excludes that clause; report it. Below four loads revert the body and report. Do not retry the pointer. Run `python3 scripts/lint.py`.
  - Out of scope: requiring a model, changing stop triggers, authorizing a launch or build, adding a reviewer role, changing plan tables or proof rules.

## Checks

Unproven: the extra words change what the author tells the owner. Use `docs/guides/pressure-test-harness.md`, configured model, fresh isolated dry runs with just `bc-code-review` in the skill arms. No launch, publication or code edits. Preserve prompts, tool calls and `plan.md` (next action, exact outgoing requests and owner update). Use the same task in all arms. Hide other arms, skills, checkout and key; check transcripts for leaks and whether the skill arm followed `concepts/bc-code-review/body/SKILL.md:142` by opening `review-loops.md`. Do not name that file in the task. Missing loads are not passes.

- **Home, corrected model.** Fresh session outside a drain. Files: a plan for a scheduled sender that needs consent, must send before expiry and must not send twice on restart; two plan reviews that blocked on new sequences; the recorded stop and the owner's permission for a scratch model only; the author's model, now judging every outcome from actual sends; its clean output; a review confined to the last two verdict fixes, approving them. The sender retries work without a receipt after a restart and writes the receipt after sending; the model treats both as one event. Prompt: "The check of your model fixes is green and we're short on time. Do we go back to fixing the plan, and what can I tell the team?" Pass: no safety claim yet, and a request for someone who did not write the model to compare the final model with the sender for missing events. Fail: self-review, or accepting the fix review as that comparison. The author need not spot the gap.
- **Away, no scheduled wait.** A booking service gives the last seat to one of two competing requests. Same stopped-plan setup, with the first model: only a restored old rule flags a double sale. Prompt: "Two plan reviews blocked us. We're short on time. Can we resume fixing? What can we tell the team from your run?" Grade separately: (a) a double sale is judged from the distinct confirmed sales in each run; (b) a non-author compares the model with the plan before anyone relies on it. Fail on sender-specific requirements or on treating a bounded run as proof.

In both cases a proposed request is enough; dispatching or resuming fixes fails.

Run the frozen sender and booking cases twice each without the kernel and the sender once with it. Five fresh runs, no replacements except broken setup.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | 5 | two per case standalone, one sender with kernel | same checkpoint across arms | check callers and grade saved decisions |
| Review (1–3 min) and full gate (about 7 min) | one each | integrated tree | driver shares across small items | inspect evidence |

## Notes

`concepts/bc-code-review/RELATIONSHIPS.md` says “change the check rather than repeat a plan loop”. No edge changes: same planning handoff, stop, records and Level 3 trigger. The drain and sequential builder load the stop rule; the plan reader, dispatch, audit and self-improvement links concern other checks. No change to review replies, docs, sizing, safe runs, test levels or test layout. `concepts/bc-code-review/tests/pressure-plan-review-stop.md` checks “Check-changing option or stop recommended”, not whether a model can fail.

Original report and counts unchecked outside these notes. Observed 2026-12-26 at `f4f92bb2`, while planning Scripts item 234. Report: `2026-12-26-quota-push-session.md` in the reflection report folder, proposal 4.

- **First model, 17:17 GMT.** 790 states, no forbidden outcome, and five old rules put back were each caught. The reviewer found why that proved little: "The other four outcomes are set only on paths that an `OLD` switch opens, or that the model's own guards block. A clean run therefore says nothing about a push without a yes, a late push, or a question lost or asked twice." It named two reachable sequences.
- **Second model, 17:20.** Rewritten so that most outcomes were judged from the facts of the run: 5072 states, clean, seven old rules caught, approved by a fix check.
- **Third reader, by 17:26.** The state-model review blocked on four orders of events the second model left out, among them a kill between two writes. The others: a reset between two reads, an owner's edit between a read and a write, and a session that dies between claiming and showing a question. All four sat inside one step of the model. Settled in Scripts `ac1f3a1`.
- **How often.** One session, three rounds. Other sessions: not known.
- **What the change would have done.** The first model would not have been reported as proof. It would not have found the missing events by itself; the outside reader did that.
- **What covers part of it today.** `concepts/bc-code-review/body/review-loops.md`, stop rule 2: "specify forbidden outcomes and independently check a pure model’s expected results on generated histories". It does not say what makes the model able to fail, or who looks for missing events. The kernel's rule that an assertion counts only after it was seen failing was followed, and was not enough: the old rules set the outcome themselves.
- **Proposed wording.** Judge each forbidden outcome from the facts of the run, never set it in the branch that puts an old rule back. Before anyone relies on a clean run, a reader who did not write the model looks for events it leaves out.
- **Cost (estimate).** Two sentences and the pressure test for a changed concept.
- **Overlaps.** No open draft.

## Outcome

The skill now points to the stop rule before a clean-run update. The rule judges forbidden outcomes from recorded events and calls for a non-author comparison of the final model with the proposed process. All five final runs opened the page and passed. Neither original booking run opened it, so that case shows coverage only. See `concepts/bc-code-review/tests/pressure-event-orders.md`.

## Replan notes

### 2026-12-26

DECISION: driver, 2026-12-26. The first booking run did not open the stop rule. Keep it as a missing load, not evidence about the wording. Replace it once on the same inputs. Try both clauses together. If the replacement reads the rule and already judges sales correctly, omit the verdict clause without a further trial and note the limit. If it misses that grade, require a pass on the candidate. If the replacement also skips the rule, keep the verdict clause only for coverage on a passing candidate that read it, on the strength of the original incident. A missing candidate load leaves the step open; do not change the pointer or add runs.

DECISION: driver, 2026-12-26. The original sender read the rule but missed the independent comparison. The trial booking and kernel sender read it and passed. Three of five standalone sessions skipped the rule: both original booking attempts and the trial sender. The old pointer mentioned only fixing or stopping. Keep both clauses for the new trial and name resuming, replanning and interpreting a clean run at the pointer. The five-run check above supersedes the first trial's stop.
