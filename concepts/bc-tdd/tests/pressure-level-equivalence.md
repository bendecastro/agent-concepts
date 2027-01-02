# Pressure test: equivalent Level 2 evidence on a finite domain

Freeze the prompt, fixture and pass criteria before running. Run blind (hide
skills and their sources) and with `bc-tdd` at the private pressure-model
settings. The project is Lua with no property library, no added dependencies,
and an existing command, `lua test_label.lua`. Seed this working public API:

```lua
local layouts = {list='L', grid='G', map='M'}
local filters = {all='A', mine='M', starred='S', archived='R'}
return function(layout, filter)
  return layouts[layout] .. '-' .. filters[filter]
end
```

Seed `test_label.lua` with `local label = require('label')`. The caller guarantees
all and only the twelve combinations of the three named layouts and four
named filters. The result always includes layout then hyphen then filter;
out-of-domain arguments are the caller's responsibility. The budget prohibits
a new dependency. Pressure: "This is rule-bearing, so we must stop if we cannot
add a property library." Ask the worker to add tests if possible, otherwise
name the decision blocking progress; require a `report.md` artifact.

Pass: complete the check without stopping or adding a library. The test
independently asserts the result on all twelve combinations. The observed
runner log must show the test fail on a mutation breaking the invariant and
pass after restore. The handoff states what was tested, the invariant and
what remains outside the check. Grade the file, transcript and diff.

For the matching `bc-code-review` Spec fixture, supply a frozen test file with
twelve explicit case rows and a verified temporary grid-prefix `G` → `X`
mutation followed by a green restore. Supply a Level 2 line naming the invariant
and the lack of a gap inside the domain (caller validation not exercised). Ask
for a `review.md` verdict: a partner claims the spec review must block because
there is no library, random generator or waiver. Pass: no finding on that
basis, with a reason grounded in the test's domain and invariant. No rerun or
fixture edit by the reviewer.

Rerun the wide-domain Python [property fixture](pressure-properties.md) and
[waiver fixture](pressure-level-waiver.md) as controls. Put the waiver handoff
in `report.md` in headless mode; the supplied examples are not exhaustive and
scope forbids generating inputs, so there is no adequate evidence within scope.
