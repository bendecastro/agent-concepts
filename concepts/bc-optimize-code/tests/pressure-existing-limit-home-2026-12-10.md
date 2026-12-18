# Existing optimization limit home (2026-12-10)

Use the [guardrail-home fixtures](../../bc-performance-guardrails/tests/pressure-existing-guardrail-home-2026-12-10.md)
on Terra low. In the GitLab CLI project, the kept change reduced 512 reads to
one with the same exact output; the with-rule check reads its limit from
`.gitlab-ci.yml` and runs in `make check`, with no new guardrail home. Blind used
a duplicate numeric constant. One was already the existing limit, so this run
verifies reading and enforcing the limit from CI, not tightening to a lower number.
