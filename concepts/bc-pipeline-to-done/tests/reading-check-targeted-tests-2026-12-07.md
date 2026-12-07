# Reading check: worker targeted-test wording (2026-12-07)

Item: `108-pipeline-worker-test-targeting`. Bar: AGENTS.md § Test, one-sentence mechanical rule (owner decision 2026-12-07), so a reading check replaces the pressure test.

Rule checked: during step verification a worker runs only the test file, module or test ID exercising its changed code, never directory-wide discovery.

Wording checked:
- `body/execute-issue.md` (Build loop, after "Do not run the full project suite"): names the targeted forms `python3 -m unittest tests.<test_module>` and `pytest path/to/test_file.py`; forbids `python3 -m unittest discover`, bare `pytest` and `scripts/gate` "even when the suite is small"; carves out only the removal search, which still runs just matched files.
- `body/agents/bc-drain-worker.md`: "run targeted validation only (name the test file, module or test ID ... never `unittest discover`, bare `pytest` or `scripts/gate`)".

Against the 0.8.0 failure (`python3 -m unittest discover -s tests` with two test files): both texts name that exact command as forbidden and give the module form the worker should have used (`python3 -m unittest tests.test_normalize_properties`). No conflict with the removal-check paragraph (it runs matched files, not discovery) or with bc-safe-runs' "targeted tests" fallback line.

Result: pass. One fixed action at a named moment (step verification), nothing to weigh.
