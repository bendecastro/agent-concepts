# Test and gate lessons from a browser-extension project

Sanitized account of validation and failure records from a browser-extension project, compiled 2026-12-09. These are observations, not estimates of costs for other projects.

- A required comparison input was checked only after a timing miss. The run did expensive work before it found out it could not judge the result. The final summary named the stage but omitted the missing input. The stage log named it on both attempts; a rerun blamed host load and hit the same missing prerequisite.
- An added launcher moved the whole gate away from its normal environment even though the gate already dispatched eligible stages. The moved run lacked history needed for the comparison. Reading the documented invocation and inspecting the environment would have separated this from timing variation.
- Freshness checks treated a verified record-only edit as if it changed the code being checked. Review and gate evidence have different coverage; a later change inside either one's coverage still needs fresh evidence. A label, a path shared by code and bookkeeping, or a revision name alone was not enough to decide.
- Same-host baseline comparison made variation much easier to see. Pinning the reference before work starts avoids choosing the candidate by accident; checking that it is usable early avoids a wasted run. Comparing results gathered in separate conditions makes it hard to separate candidate effects from host load.
- Several flaky checks asserted before writes or state transitions had finished. Waiting on the actual completion signal fixed test races. Another check exposed a product race that could lose an edit; waiting longer in the test would have hidden the defect rather than fixing it.
