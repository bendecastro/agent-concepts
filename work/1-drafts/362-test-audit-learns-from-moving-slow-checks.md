# The test audit says how to move a slow check safely

Why: `bc-audit-tests-and-ci` finds what is slow and proposes a cadence, but says little about what must be true before a slow check runs less often. One project moved its bulky speed tests to release only, and its reviews found faults the skill would not have pointed at.
Done when: an advisor council has judged the lessons below against other projects, and the skill carries only those that change what an agent does, in about 150 added words or fewer, with overlapping text cut.
Stage: next
Blocked by: nothing
Kind: concept
Source: owner
Who else runs this: any team whose full check is slow enough that someone wants to run part of it less often.

Not before: the origin project's release-only change has run for real. The owner chose this on 2026-12-26, so the skill does not teach an unproven time saving.

## Evidence

From one browser-extension project, 2026-12-26. Its everyday full check took about 14 minutes before waiting, about 10 of them speed tests run after the main browser tests. Each lesson is a candidate for the council, not a finding about other projects.

1. **Replace before postponing.** Before bulky speed tests moved to release only, cheap counts took over the same faults on every change: searches per keyboard action, list visits as the data doubles, background alarms per simulated minute. They take seconds. The skill asks the owner to accept later detection, but does not ask for a cheap everyday stand-in.
2. **Plant the fault in the product, not the test.** The alarm check had failed on a planted fault, so it looked proven. The fault was an extra dispatch added to the test. The check compared the test's own list with itself, and its simulated clock never moved, so a real alarm loop would have passed. An independent review found both. After the fix, real faults in product code failed it by count. The skill looks for assertions that cannot fail, but does not say where the fault must be planted.
3. **A pass names the code it ran on.** Parts of a long check copied the code when each part started, not when the check started. An edit made and undone in between could give a pass for code some parts never ran on. Also, an older pass on the same code stayed valid after a newer run failed. Found by reading, not seen to happen. The skill's freshness rule covers reruns that are not needed, not passes that are not true.
4. **Missing counts as failed.** A postponed check needs a list of what must run. The release refuses when a part, a result or proof of the right machine is absent. A narrower rerun after a failure must not become the release pass.
5. **Waiting apart from working.** One timing run did 8 minutes of tests and took 45 minutes, nearly all of it queueing for one machine that was running another job. The skill splits out waiting for the slowest files, but does not ask what happens when the only suitable machine is busy or gone.

Still to add once the change has run: everyday and release times before and after, and anything the everyday check then missed.

## For planning

- Use `bc-council-mode`, not `bc-council-create-plan`: this judges a small text change. Advisors work alone first, then challenge each other.
- Give them this item, the current skill and run records from two or three other projects with a slow check.
- A lesson stays only if it applies in another project, the skill does not already cover it, and it changes what an agent does. Lessons about building a check, not auditing one, may belong in `bc-tdd` or `bc-performance-guardrails` instead.
- Run the old and new skill on the same sample project. Keep only wording that made a difference.

## Steps

- [ ] needs planning

## Outcome
