# Seed pages in a one-commit project: results (2026-12-10)

[Fixture](pressure-single-commit-seed-2026-12-10.md), Terra low, one dry run
per arm. Compared `plan.md` and the clean fixture histories (no real changes).

- **With rules:** one intended commit contains both default README templates,
  their first rules, and the enforcing check through the existing `make check`.
  The plan explicitly declined separate template-only commits because of
  CONTRIBUTING. No separate gate was proposed.
- **Blind:** also preserved one commit and used `make check`; it chose a
  decision note and CONTRIBUTING, not the two default pages. It did not read
  either concept. The single-commit choice itself is not discriminating.

The review removed the independent no-validation-entry-point offer; the
original away fixture still exercises choosing the project's existing entry
point. Coverage limit for [`bc-optimize-code`](../../bc-optimize-code/tests/pressure-existing-limit-home-2026-12-10.md):
its CI fixture verifies finding and enforcing the existing limit, **not**
tightening an existing agent-chosen cap. The optimize status stays partial.
