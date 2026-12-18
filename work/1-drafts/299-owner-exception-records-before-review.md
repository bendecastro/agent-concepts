# Record an owner's partial-deploy exception before the review packet

Why: In drain 2026-12-18 the owner chose to deploy 283 as partial despite a not-held pressure step. The results verdict, the log, `deployed:` and the step tick still said "not redeployed", so both reviewers blocked, and that became 283's third blocking review. Writing the same four records before 282's re-review avoided a repeat.
Done when: bc-ready-to-done says that when the owner grants a partial-deploy exception, the driver updates the results verdict, a log deploy entry naming the exception and follow-up, `deployed:` and the step tick before building the review packet; the change is pressure-tested or, if it is one fixed action at a named moment, reading-checked.
Stage: next
Blocked by: nothing
Kind: concept
Source: self-improve — the self-improve report 2026-12-18-agent-concepts-drain-session-2 (owner's report folder), proposal 2
