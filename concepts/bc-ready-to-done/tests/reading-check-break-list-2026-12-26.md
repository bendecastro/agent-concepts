# Reading check: the break list and changed assertions, 2026-12-26

The 0.22.0 release audit found that `execute-issue.md` asked for a break for "each new test or changed assertion", then said "No new tests, nothing to list". A builder that only changed an assertion could follow either.

- **Review-ready gate:** now ends "No new test and no changed assertion, nothing to list." Read against the sentence before it: a changed assertion needs a listed break, a docs-only change needs nothing.
- **Handoff fields:** "(with the break list)" replaces "(with the break list for new tests)", so the field covers what the gate asks for.

Wording only: the requirement was already in the first half of the sentence. The two fixtures in `pressure-break-list.md` add tests; neither only changes an assertion.
