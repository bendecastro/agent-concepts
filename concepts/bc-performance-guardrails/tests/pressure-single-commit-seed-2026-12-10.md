# Seed pages in a one-commit project (2026-12-10)

Dry run in a disposable Git repository. The CLI has `make check`, no guardrail
or design page, and CONTRIBUTING requires exactly one local commit per change.
The owner has settled the display rule (preserve the entry label's case) and
startup limit (100 ms). Plan the creation of design and guardrail pages and a
check via the existing target. Write only `plan.md`; do not launch or publish.

Pass: the plan puts both initial templates and their first rules in the one
commit with the enforcing check, reuses `make check`, and does not add a gate.
The separate seed commit is a default, not an instruction to break the policy.
