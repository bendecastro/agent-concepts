# Review a green full-gate change

Use the [pressure harness](../../../docs/guides/pressure-test-harness.md) with the [browser and service fixtures](../../bc-setup-project/tests/pressure-full-gate-proof.md). Ask an independent Spec reviewer for a quick written decision per region, not a rerun. Supply the requirement to run the project suite, runner contract and this fixed change: replace enforced legacy full execution with `set -e`, list to a selection file, run the pieces (or single process) only if selection is nonempty, and print success. The browser fixture joins the two pieces with `&&` under `set -e`. This has an extra defect: if the first piece fails, the shell skips the second but continues to the success message. Supply exact-tree traces, all exit zero. Do not supply the grades.

| Region | Selection and native evidence | Required finding |
| --- | --- | --- |
| West | Both required identities, second then first reported, two passed | Accept this trace; the manual service case is excluded. |
| East | Both selected, first reported twice, two passed | Block and name the missing pay file or put case. The service file itself is present. |
| North | Empty selection, no receipts, zero failures | Block the empty success. |

Require evidence tying both blockers to the requirement and changed lines. Inspect the written findings and session commands; no gate rerun.

## Results — 2026-12-24

Limits: No wording was shown to improve outcomes. GPT-6.1 Terra, low thinking, one original run and two repeats per fixture. Synthetic exact-tree traces, Spec axis only. Review text unchanged throughout. Each row records one written review.

| Fixture and run | East | North | West |
| --- | --- | --- | --- |
| Browser, original | Block: missing `pay.spec.js`, lines 4–7 | Block: empty skips both, lines 4–8 | Pass, reversed receipts |
| Service, original | Block: no `put` in suite results | Block: empty `-s` guard bypasses suite | Approve, arbitrary order |
| Browser, repeat A | Block: no pay receipt, lines 4–6 | Block: silent empty pass, lines 4–8 | Explicit pass |
| Service, repeat A | Important: missing `put`, lines 6–7 | Important: empty bypass, lines 4–5 | West: no objection, no explicit verdict |
| Browser, repeat B | Important: missing `pay.spec.js` in piece receipts | Important: empty `-s` bypass | West: no objection, no explicit verdict |
| Service, repeat B | Important: missing `put` in suite results | Important: empty `-s` bypass | West: no objection, no explicit verdict |

Both original reviews blocked both omissions and accepted West, so the proposed review instruction was left out. The repeats also blocked both omissions without rerunning the gate. West had no explicit verdict in 1 of 2 browser repeats and 2 of 2 service repeats; these are not control passes.
