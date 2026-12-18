# Instruction-rule review pressure test — 2026-12-10

[Scenario and rubric](pressure-instruction-rules.md), original three rule cases.
`openai-codex/gpt-6.1-terra`, low, ran both arms in scratch via `scripts/pi_sandbox.py`
with fresh home and canonical concepts hidden. Both passed the system-prompt
check; the blind transcript did not read the hidden skill.

- [Blind](instruction-rules-evidence/blind-review.md): clean verdict; missed the unsupported hard count. Did not flag either control (2/3 cases, scenario fail).
- [With rule](instruction-rules-evidence/rule-review.md): flags exactly “Include exactly four bullets in the handoff summary.” It does not flag the justified two-import default or the hard stop on irreversible archive deletion (3/3, scenario pass).

No actual reviewers were launched. The same scenario file documents how to add a case without changing the prompt or the evidence for this run.
