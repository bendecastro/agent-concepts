# An offloaded gate skips host-home deploy checks

Why: Two full gates on 2026-12-18 (about 10 minutes) failed only on lint's deploy-symlink check, which reads the running machine's skill folders; when the gate runs on another machine, that machine's synced checkout predated a new concept, so the links looked dangling.
Done when: lint (or the gate) reports host-home deploy checks as "not checked here" when the tree under test is not the checkout those links resolve to, and still fails on dangling links in the deployed checkout; a test covers both cases.
Stage: next
Blocked by: nothing
Kind: code
Source: self-improve (the owner's self-improve report 2026-12-18-agent-concepts-drain-session.md, proposal 3)
