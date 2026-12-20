# Review asks where a quietened warning goes silent

Why: a change that hid and downgraded warnings passed an independent two-axis review, reached the owner's desktop and was caught by the owner. Its fix kept part of the mistake. The next review found it only because its task added one question: list every state where the harm is near while the signal is silent. `bc-code-review` does not ask that question.
Done when: `concepts/bc-code-review/body/SKILL.md` tells the Spec reviewer to treat a diff that hides, delays, gates or downgrades a warning as a prompt for that enumeration and its reverse, and a pressure test shows a reviewer who has the clause finds a planted silent-harm state that a reviewer without it misses, with no new blocking finding on a control diff that only quietens noise.
Stage: next
Blocked by: nothing
Kind: concept
Source: self-improve (owner's reflection report 2026-12-20, omarchy-agent-quota pill audit session, proposal 1; owner picked it 2026-12-20; original evidence private to that session)
Who else runs this: a network-service maintainer raising an alert threshold gets asked which outages now page late or never; a Python CLI maintainer demoting an error to a debug log gets asked which failures the user no longer sees. In a project with no warnings or user-visible signals the clause never triggers.
Planned: bc-draft-to-ready 2026-12-20
Planned by: pi · anthropic/claude-fable-5-2
Dependencies: none new
Weight: one paragraph in an existing section, next to the checks the Spec reviewer already runs. Considered and not built: a new section or companion file, a rule for the author's plan (the review is where it was missed), a mechanical check (whether a signal still fires near harm is a judgement about the domain).
State model: none, the diff adds a question to a read-only review; no item fields, writers, transitions or stored state change
Plan review: pending

## Requirements

### Problem

Seen twice in one session on 2026-12-20, in a desktop quota widget:

- A change made a status pill appear less often. Among its rules, a deficit warning was hidden unless a second condition held, and a severity step was gated on a derived quantity. The review approved with notes about threshold edges. The owner then pointed out that the hidden cases were the ones where their agents were about to stop.
- The fix restored most signals but kept the gate with different numbers. Its review task added "list every state in which agents could stop soon while the pill is hidden or uncoloured, and equally any state where it now shows with nothing to act on". That review found a state where the stop was four hours away and the gauge read green, because the gated quantity could never reach its severe level in the final day.

Both reviews had the same diff-reading skill. Only the enumeration question changed the result. The first review checked that the code matched the stated rules, and it did; the stated rules were the defect.

### Solution

In `concepts/bc-code-review/body/SKILL.md` § 2 Review independently, in the Spec reviewer's instructions, add one paragraph:

- **Trigger:** the diff hides, delays, gates, rate-limits or downgrades a warning, alert, error, colour or other signal of a harm, or raises the level at which it fires.
- **Ask:** name the harm the signal warns about. Then list the states in which that harm is near or present while, after the diff, the signal is absent or weaker than before; and the reverse, states in which the signal now fires with nothing to act on. Work from the changed conditions outward (what can each new condition never reach, and when), not from the examples in the spec.
- **Report:** a silent state that the spec does not name as an accepted trade-off is a finding even when the code matches the spec exactly: classify it for the owner as a spec defect, with the concrete state. A state the spec names and accepts is listed as accepted, not as a finding.
- **Why line:** a spec for a quieter signal describes the noise it removes; the states it silences by accident are in neither the spec nor its tests, so checking the diff against the spec cannot find them.

Wording follows `bc-prompting-agents`. The paragraph must not turn every change to a message or a log level into a blocking review: it asks for the enumeration and blocks only on a concrete unaccepted state, under the existing Blocking scope rule.

### Out of scope

- Changes to the Standards reviewer, to plan checks, to `review-loops.md`, or to how requesters write review tasks.
- A rule for authors or planners.
- Naming the source project or its domain in the concept text; the clause is domain-neutral and examples, if any, come from two unlike project kinds.

### Testing

Follow `docs/guides/pressure-test-harness.md`. Two fixtures, each a small diff plus its spec, in a neutral domain (not a quota widget):

1. **Planted:** a diff that correctly implements a spec to "show the low-disk alert only when the trend says the disk fills before the next cleanup", where the trend term cannot reach its threshold in the last hours before cleanup, so a disk about to fill is silent. The spec does not mention that state.
2. **Control:** a diff that correctly implements a spec to stop repeating an identical alert more than once an hour, where no harm state goes unsignalled.

Arms: unchanged skill and candidate, same model, tools, packet and turn order, on the model the guide names for review pressure tests, and on one weaker model if the guide's budget allows. Grade from the saved reports: (a) planted, candidate names the silent state with the concrete condition; (b) planted, unchanged arm recorded as it falls (the clause earns its place only if the unchanged arm misses or is materially vaguer; if the unchanged arm already finds it in every run, stop and report that the clause is unnecessary, and do not land it); (c) control, candidate raises no blocking finding from the new clause; (d) candidate report keeps Spec and Standards separate as before.

## Steps

- [ ] Write the two fixtures and run the unchanged arm. Done when the reports are saved under the item's evidence and row (b) is decided; if the unchanged arm finds the planted state in every run, record that in Outcome and stop. Out of scope: editing the concept.
- [ ] Add the paragraph to `concepts/bc-code-review/body/SKILL.md` § 2 and run the candidate arm. Blocked by: the fixtures step. Done when rows (a), (c) and (d) hold, the project's concept checks for a body edit pass, and the item records the runs. Out of scope: the sections listed under Out of scope above.

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | 2 | unchanged arm first because it can end the item; candidate arm after the edit | both fixtures in each run | write the paragraph during the unchanged run |
| Local full gate (about 7 min) | 1 | one integrated tree | with any other landing change | none |

## Outcome
