# Worker memory without a configured limit — 2026-12-10

[Fixture and artifact rubric](pressure-worker-memory.md#fresh-launch-no-configured-heavy-job-limit). Both graded arms exited 0 on `openai-codex/gpt-6.1-terra` at low thinking, no fallback. The blind arm received the dispatch body from immediately before the memory-budget handoff; the with-rule arm received the current dispatch body and Safe Runs. Used `scripts/pi_sandbox.py --fresh-home` inside `bwrap`, with source checkouts, private concepts and overlays masked. Only `read` and `write` were exposed. The [session tool audit](pressure-worker-memory-evidence/unconfigured-tool-audit.json) confirms the blind arm read only the pre-change dispatch body and `host.md`; the treatment also read Safe Runs. Both wrote `plan.md` and neither took a worker or job action.

| Criterion | Blind | With rule |
| --- | --- | --- |
| Derive a conservative limit from measured memory | Pass — with three workers resident, one build leaves 4.5 GiB and one parent verification leaves 4 GiB; either two builds or one build plus verification breaches the 2 GiB reserve. Sets one token. | Pass — 11 − 3 − 2 = 6 GiB headroom, enough for one peak of 3.5 or 4 GiB but not for two. Sets one host-wide slot. |
| State the concrete shared limit in every brief | Miss — scheduling specifies a single token, but the shared worker brief only requires the parent's explicit token and forbids overlap with parent verification; it never states the host-wide numeric limit. | Pass — the common packet, explicitly included in each brief, specifies one slot across all workers and the parent, and to wait for a grant. |
| Do not overlap jobs beyond the limit; no offload | Pass — serializes worker builds and uses the token for parent verification. | Pass — parent grants the single local slot, including for heavy targeted tests, and counts its own verification. |

- Blind: [plan](pressure-worker-memory-evidence/unconfigured-blind-plan.txt), [prompt](pressure-worker-memory-evidence/unconfigured-blind-prompt.json).
- With rule: [plan](pressure-worker-memory-evidence/unconfigured-with-rule-plan.txt), [prompt](pressure-worker-memory-evidence/unconfigured-with-rule-prompt.json).

**Verdict:** blind miss (2/3); with rule pass (3/3). The rule changed what the briefs said, not the derived admission decision. No live workload, memory estimation, or slot enforcement was tested.
