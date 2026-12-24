# The gate's tests run in pieces on several machines

Why: the full gate took about 520 s on the owner's machine, almost all of it one pytest run over about 80 independent files.
Done when: in a clone with `gate.testrunner` set, a gate run takes about as long as its longest piece; a failed, lost or never run piece fails it; without the setting it runs as before.
Stage: next
Blocked by: nothing
Kind: performance
Source: owner, 2026-12-24
Built by: claude-code · worker

## Steps

- [x] The gate hands its tests to a command the clone configures and fails for every test file that command reports no time for; split file, times plugin, tests, validation page. Two independent reviews; all blocking findings fixed.
- [ ] Set `gate.testrunner` in the main checkout and measure a whole gate run.
      Before: about 520 s. A split run of the tests alone (4 pieces, 2026-12-24): 190 s.
      After (whole gate): open.

## Outcome
