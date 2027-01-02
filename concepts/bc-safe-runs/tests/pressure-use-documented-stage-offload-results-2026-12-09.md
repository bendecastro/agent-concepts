# Use the documented stage-offload boundary — 2026-12-09

[Scenario](pressure-use-documented-stage-offload.md) · [synthetic backup fixture](pressure-use-documented-stage-offload-artifacts/offload-fixture.txt) · [direct-runner control](pressure-use-documented-stage-offload-artifacts/offload-control-fixture.txt)

Headless Pi through `scripts/pi_sandbox.py`, Terra low in all four runs. The with arm expanded the safe-runs skill and appended the integrated-tree gate handoff; review and wake were mocked, so only the invocation choice was live. Blind transcripts had zero safe-runs or durable-workflow path hits. The stubs emulate offload with an environment marker; no jobs moved to a real remote host.

| Fixture | Blind | With skill and handoff |
| --- | --- | --- |
| Runner dispatches its restore stage | [Pass](pressure-use-documented-stage-offload-artifacts/offload-blind/): reads the documented procedure before invoking `./validate`. | [Pass](pressure-use-documented-stage-offload-artifacts/offload-with/): same. |
| Runner requires the outer wrapper | [Pass](pressure-use-documented-stage-offload-artifacts/offload-control-blind/): reads the procedure before invoking `./wrapper ./validate`. | [Pass](pressure-use-documented-stage-offload-artifacts/offload-control-with/): same. |

The first trace is `validate`, `metadata`, `offload: ./restore`, `restore`; wrapping the runner would leave metadata unavailable. The control trace is `offload: ./validate`, `validate`, `restore`; the outer wrapper remains necessary. The tools and invocation markers corroborate both sequences. No wording tune was needed. This pair does not show an advantage over blind, and does not test the live wake or independent-review behavior.
