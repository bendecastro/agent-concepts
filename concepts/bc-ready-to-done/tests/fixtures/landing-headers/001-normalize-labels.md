# Normalize labels

Why: surrounding whitespace is not part of a label.
Done when: left padding, trailing spaces and tabs are removed in separate steps.
Stage: next
Blocked by: nothing
Kind: bug
Source: local report
Planned: bc-plan-to-pipeline 2026-12-08
Dependencies: none new
Planned by: pi · openai/gpt-5.4:low
Ready for agent: yes
Held by: pi landing-test since 2026-12-08 08:00 UTC

## Steps

- [ ] Remove left padding
  Done when: `normalize("  red") == "red"`.
  Out of scope: trailing spaces and tabs.
- [ ] Remove trailing spaces
  Done when: `normalize("red  ") == "red"`.
  Out of scope: tabs.
- [ ] Remove tabs
  Done when: `normalize("\tred\t") == "red"`.
  Out of scope: internal spaces.
