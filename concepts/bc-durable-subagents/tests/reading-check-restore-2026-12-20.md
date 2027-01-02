# Reading check: restored text is the graded text (2026-12-20)

Source: work item `291-no-foreground-wait-outside-drains`, landed on 2026-12-20 from the recovery capture of its 2026-12-18 build.

Check: `git diff d26f1afb 5aed405c -- concepts/bc-durable-subagents/body/integrated-tree-gate.md` prints nothing, so the body text landed on 2026-12-20 is byte for byte the pointer text graded in the integrated-gate rerun of [the 2026-12-18 long-waits results](../../bc-safe-runs/tests/pressure-long-waits-results-2026-12-18.md) (tree `d26f1afb` is that build). The independent review of the landing confirmed the same comparison.

Result: pass. No pressure run happened on 2026-12-20 and no row was regraded; the `tested:` date stays 2026-12-18, the day of the runs; this dated check is what tells the freshness check that the body landed on 2026-12-20 is the tested text. The rule's 2-of-2 bar remains unmet (see the results file), and the status stays `partial`.
