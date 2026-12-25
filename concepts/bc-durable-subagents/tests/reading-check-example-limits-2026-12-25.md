# Reading check: the example settings block `bash` too (2026-12-25)

Rule change: in [pi-settings-snippet.json](../body/examples/pi-settings-snippet.json), `scout` and `reviewer` go to 120 soft and 150 hard, and gain `"block": ["read", "grep", "find", "ls", "bash"]`.

Why a reading check: fixed settings, nothing to weigh.

Ran pi-subagents 0.91.0's own budget code (`src/runs/shared/tool-budget.js`) on the settings:

| Settings | Accepted | `bash` at the limit | `bash` one call past it |
| --- | --- | --- | --- |
| New, both roles | yes | allowed | blocked |
| Old reviewer (45/50, no `block`) | yes | not run | **allowed**, because the default list has no `bash` |

`pi.md` says the same. No child was launched, so no run has reached the limit.

Result: pass.
