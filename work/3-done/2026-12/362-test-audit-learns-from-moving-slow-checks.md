# The test audit says how to move a slow check safely

Why: `bc-audit-tests-and-ci` finds what is slow and proposes a cadence, but says little about what must be true before a slow check runs less often. One project moved its bulky speed tests to release only, and its reviews found faults the skill would not have pointed at.
Done when: an advisor council has judged the lessons below against other projects, and the skill carries only those that change what an agent does, in about 150 added words or fewer, with overlapping text cut.
Stage: now
Blocked by: nothing
Rounds: 0 blocking reviews, 0 replans
Build driver: pi · anthropic/claude-opus-5-6
Built by: pi · openai-codex/gpt-6.3-astra:medium
Reviewed by: pi · anthropic/claude-opus-5-6:high
Kind: concept
Source: owner
Planned: bc-draft-to-ready 2026-12-26
Dependencies: none new
Plan driver: self
Planned by: pi · anthropic/claude-opus-5-6
Weight: an audit that moves a slow check without a stand-in, or trusts a pass that covers less than it claims → three replaced sentences and one optional line in one file, not a new section or checker
State model: none, instruction text only
Plan review: advisor council 2026-12-26 (Claude, GPT and Gemini, two passes) judged the wording; the paired runs below decide what stays
Who else runs this: any team whose full check is slow enough that someone wants to run part of it less often.

## Evidence

From one browser-extension project, 2026-12-26. Its everyday full check took about 14 minutes before waiting, about 10 of them speed tests run after the main browser tests. Each lesson is a candidate for the council, not a finding about other projects.

1. **Replace before postponing.** Before bulky speed tests moved to release only, cheap counts took over the same faults on every change: searches per keyboard action, list visits as the data doubles, background alarms per simulated minute. They take seconds. The skill asks the owner to accept later detection, but does not ask for a cheap everyday stand-in.
2. **Plant the fault in the product, not the test.** The alarm check had failed on a planted fault, so it looked proven. The fault was an extra dispatch added to the test. The check compared the test's own list with itself, and its simulated clock never moved, so a real alarm loop would have passed. An independent review found both. After the fix, real faults in product code failed it by count. The skill looks for assertions that cannot fail, but does not say where the fault must be planted.
3. **A pass names the code it ran on.** Parts of a long check copied the code when each part started, not when the check started. An edit made and undone in between could give a pass for code some parts never ran on. Also, an older pass on the same code stayed valid after a newer run failed. Found by reading, not seen to happen. The skill's freshness rule covers reruns that are not needed, not passes that are not true.
4. **Missing counts as failed.** A postponed check needs a list of what must run. The release refuses when a part, a result or proof of the right machine is absent. A narrower rerun after a failure must not become the release pass.
5. **Waiting apart from working.** One timing run did 8 minutes of tests and took 45 minutes, nearly all of it queueing for one machine that was running another job. The skill splits out waiting for the slowest files, but does not ask what happens when the only suitable machine is busy or gone.

The origin project's release-only change ran for real on 2026-12-26. Browser and speed tests together took 822 s before and 360 s after (88 s of it waiting). The whole check went from 18.1 to 16.7 minutes, because another part became the longest. The release check takes 41.8 minutes. The lighter everyday check has no known misses, after a few hours only.

## Council result

Two passes, 2026-12-26. All edits are in `concepts/bc-audit-tests-and-ci/body/SKILL.md`; the wording was untested when the council gave it.

1. **Say what can stay** (from lessons 1 and 2; all three advisors). In §2, replace “Split a cheap smoke and a full soak as distinct checks if they see different failures.” with: “Before proposing that a slow check run less often, say what, if anything, can still run on every change: its correctness assertions without the timing, a short smoke or, where repeated work causes the slowness, a count of that work. Name a product fault the replacement must be shown to catch before the old check moves. Why: a replacement can pass by checking its own setup.” Cut “; in the origin audit one such check was nearly half the gate”.
2. **Look for passes that are not true** (from lessons 3 and 4). In §1 Evidence freshness, after “Changes the check covers still need fresh evidence.”, add: “Ask the reverse too: would the gate notice a required test file or job that never ran? Could an older revision or a narrower rerun still earn a full pass? Compare what was required with what ran.” One advisor would drop the second question as special to a custom gate.
3. **Let the run record show overlap and waiting** (what survives of lesson 5). In §1 Cost, change “(stage durations, retries and tree identity)” to “(each stage's start, end and wait, retries and tree identity)”. Cut “Mark any unsplit remainder unknown.”, which §2 already covers.
4. **Optional: what one failure does** (one advisor ranks it first, one would cut it first, one rejects it). In §1 Gate failure paths, add: “Trace one failed assertion through retries and wrappers to the verdict: can the gate still pass, and how much time does the failure add?”

Edits 1 to 3 add 74 words net, the fourth 24 more. If it must shrink, drop the fourth, then “Compare what was required with what ran.”

Rejected: a rule for a machine that is busy or gone (recorded waits show it); ordering stages by end time; counters as the default stand-in; locks, pass records and release certificates (one project's own gate); more critical-path arithmetic. How to plant a fault belongs in `bc-tdd`; noise and limits belong in `bc-performance-guardrails`.

## Testing

Two sample projects, neither of them a browser project, at least one with hosted CI only. Same prompt and model for every text. Grading rows are written before the first run and cover each planted situation and two traps where current practice is right. Three runs per project on: today's text, edits 1 to 3, and edits 1 to 4. One blind run per project.

- An edit stays only if its rows do better than today's text. An edit that ties is dropped, because its words buy nothing.
- No other row, including the traps and the rows the skill held on 2026-12-24, may do worse.
- After dropping an edit, rerun the final text three times per project unless that exact text already ran.

## Steps

- [x] **Apply the edits that make a difference.** Blocked by: nothing. Build the sample projects, measure today's text, then the two edited texts, and keep only what the rule above allows. Done when: the skill carries the surviving edits within 150 added words, the scenarios and all counts are in the concept's `tests/`, and an independent reviewer approves.

## Notes

- 2026-12-26: the session that runs the origin project ran the council; this item owns the edit, the tests and the landing.

## Outcome

Edits 1 and 3 landed, 37 words net. Edits 2 and 4 were dropped: today's text, and even a run without the skill, already found the check that never ran, the release built on another commit and the retry that hides a failure. No text caught both ways an old pass can cover the wrong code.

- Kept a cheap everyday check for the slow fault: 2 of 6 reports before, 6 of 6 after.
- Asked for proof with a product fault: 0 of 9 before, 9 of 9 after.
- Asked for a run record with starts, ends or waits: 0 of 3 before, 3 of 3 after.

Every planted row matched or beat the old text in nine runs of the exact final wording. Writing predictions before seeing any result stayed at 4 of 6 across the two local projects (Python 1 to 2 of 3, Node 3 to 2 of 3). One detail outside those rows got weaker: only one of three final reports on the Python project added up its two short sleeps, against three of three before. All three final reports on the hosted project worked out its sleep loop. Results: `concepts/bc-audit-tests-and-ci/tests/pressure-everyday-stand-in-results-2026-12-26.md`.

Full gate at `cb0edf91`: 2220 passed, 16 skipped.

Spent: 1h 32m active, 19M tokens, $15.42 (estimated; pi 6 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
