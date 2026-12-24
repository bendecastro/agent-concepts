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
- [x] Set `gate.testrunner` in the main checkout and measure a whole gate run.
      Before: about 520 s. A split run of the tests alone (4 pieces, 2026-12-24): 190 s.
      After (whole gate, 3 pieces on other machines): 174 s before the merge; from the main checkout at b928f1a9 its tests took 155 s.

## Outcome

Landed 2026-12-24 in 69ae3f0c. A split gate ran every test: 1739 passed and 16 skipped, which is the last whole run (1629 and 16) plus the 110 new tests.

- Reviewed twice. The first review found that one times line from any piece was enough to pass; now the gate names each file without a time. The second found that an empty list of test files passed; the gate now stops there.
- CI and clones without the setting run the tests whole, as before.
- Known gap: a file whose tests all skipped is only noticed if its whole piece skipped.
- Left as it is: the check of which files were left out runs the gate 64 times, about 14 s.
