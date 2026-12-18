# Hold questions never offer waiting for a quota reset when a fallback is configured

Why: In drain 2026-12-18 two hold questions offered "wait for the Codex reset and rerun on Terra" (283 option a, 282 option e), although the pressure-test config already names the fallback model. The owner pointed out that the configured fallbacks exist so work does not wait.
Done when: bc-ready-to-done's hold and stop options leave out "wait for <model>'s quota reset" whenever the pressure-test or subagent fallback config names an available fallback for that model, and say instead that follow-ups run on whatever the config selects at the time; reading-checked or pressure-tested per AGENTS.md § Test.
Stage: next
Blocked by: nothing
Kind: concept
Source: self-improve — the self-improve report 2026-12-18-agent-concepts-drain-session-2 (owner's report folder), proposal 4
