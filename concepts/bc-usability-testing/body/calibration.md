# Calibrating models for the tester and replayer roles

Run this before the first real pass in a harness, and again when the available models change. The result goes in the harness configuration (which model and reasoning level fills the tester role and the replayer role), not in this skill. Why: models change faster than the method, and each harness reaches different ones.

1. **Fix the target.** One build and one fixture, with a few known defects: planted ones, or defects already confirmed by a human. Write the list of known defects down and keep it from every agent.
2. **Pick two personas** from the product's set, with the same tasks and step limits for every candidate.
3. **Pick candidates** that differ in size, reasoning level and vendor — for example a mid-size model at medium reasoning, a small model at high reasoning, and another vendor's mid-size model at high reasoning.
4. **Run the same tester tasks on each candidate**, fresh each time, from the same starting state.
5. **Replay every finding** with one fixed replayer so the comparison is fair.
6. **Score each candidate:** known defects found (recall), false alarms after replay, tokens or cost, and wall time.
7. **Assign roles.** Tester: the cheapest candidate whose recall is close to the best and that finishes its tasks inside the step limit. Replayer: a candidate with few false alarms, preferably from another vendor than the tester. If only the tester’s model is available, use fresh sessions and record that choice. Record the choice, the scores and the date in the harness configuration and in the run folder.

What one calibration found (2026-12, a browser-extension bookmark manager, three candidates): a mid-tier model at medium reasoning found the most owner-listed problems per step and finished inside its step limit; the smallest model at high reasoning was cheapest but ran out of steps and misread more; another vendor's model at high reasoning reported too little to be a tester. A second vendor helps avoid sharing the tester’s blind spots. Treat this as evidence for your own run, not a choice: models change.

A calibration run is small: two personas, one build. Do not grow it into a benchmark.
