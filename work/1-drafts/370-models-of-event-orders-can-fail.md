# A model that checks event orders can actually fail

Why: after two blocked plan reviews, a session followed the stop rule and wrote a small model of the event orders. It came out clean, and the owner was told that three kinds of error were ruled out. The model could not have found them.
Done when: where `bc-code-review` suggests a pure model, it says how forbidden outcomes are judged and that someone other than the author looks for missing events before anyone relies on the result.
Stage: later
Blocked by: nothing
Kind: feature
Source: self-improve
Who else runs this: a mobile app that models offline edits before building sync; a booking service that models two people paying for the last seat. In both, a clean run counts only after a reader who did not write the model has looked for events it leaves out.

## Steps

- [ ] needs planning

## Notes

Observed 2026-12-26 at `f4f92bb2`, while planning Scripts item 234. Report: `2026-12-26-quota-push-session.md` in the reflection report folder, proposal 4.

- **First model, 17:17 GMT.** 790 states, no forbidden outcome, and five old rules put back were each caught. The reviewer found why that proved little: "The other four outcomes are set only on paths that an `OLD` switch opens, or that the model's own guards block. A clean run therefore says nothing about a push without a yes, a late push, or a question lost or asked twice." It named two reachable sequences.
- **Second model, 17:20.** Rewritten so that most outcomes were judged from the facts of the run: 5072 states, clean, seven old rules caught, approved by a fix check.
- **Third reader, by 17:26.** The state-model review blocked on four orders of events the second model left out, among them a kill between two writes. Settled in Scripts `ac1f3a1`.
- **How often.** One session, three rounds. Other sessions: not known.
- **What the change would have done.** The first model would not have been reported as proof. It would not have found the missing events by itself; the outside reader did that.
- **What covers part of it today.** `concepts/bc-code-review/body/review-loops.md`, stop rule 2: "specify forbidden outcomes and independently check a pure model’s expected results on generated histories". It does not say what makes the model able to fail, or who looks for missing events. The kernel's rule that an assertion counts only after it was seen failing was followed, and was not enough: the old rules set the outcome themselves.
- **Proposed wording.** Judge each forbidden outcome from the facts of the run, never set it in the branch that puts an old rule back. Before anyone relies on a clean run, a reader who did not write the model looks for events it leaves out.
- **Cost (estimate).** Two sentences and the pressure test for a changed concept.
- **Overlaps.** No open draft.

## Outcome

<Filled when the item is finished or dropped: what happened, or why it was dropped.>
