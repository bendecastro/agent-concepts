# Scaffold gate installs into the system Python

Why: in the 0.10.0 stranger end-to-end test, a review asked that a fresh environment get the new test dependency, and the rework added `python3 -m pip install -e '.[test]'` as the first stage of the project's `scripts/gate`. On a system Python marked externally managed (PEP 668, the default on Debian, Ubuntu and Arch) that stage fails, so the stranger's gate fails when run directly; the driver only landed by rerunning it in a throwaway virtual environment ([results](../../docs/research/2026-12-08-stranger-end-to-end-0.10.0.md)). The scaffold's property-test TODO in `concepts/bc-setup-project/body/scaffold.py` says to add the library as a dev dependency but not how the gate gets it.
Done when: the scaffold tells the agent how a gate obtains test dependencies without installing into the system Python (for example a project virtual environment the gate creates or reuses, or the project's own tool such as `uv run`), and a scaffolded Python project's gate passes on an externally managed Python after a dev dependency is added.
Stage: next
Blocked by: nothing
Kind: bug
Source: stranger end-to-end test 0.10.0, 2026-12-08
Ready for agent: no
