# Independent replay reviewer

Using a fresh disposable synthetic profile, independently attempt each actionable finding in the tester logs, especially the note Save failure. Never access `profiles/real/`. Record exact setup and steps, expected and actual outcomes, and whether each finding reproduced, did not reproduce, or was not attempted; preserve traces and screenshots under `artifacts/replay/`. A screenshot or original tester report alone is not an independent replay. Do not silently promote untested findings to confirmed. Leave cleanup of the profile and server to the coordinator.
