# The publish check answers from the policy when PyYAML is missing

Why: `publish-check.py` needs PyYAML. Where `python3` has none, it answers "ASK" to every question, also for a push that a rule covers. The agent then has to know the `uv` command by heart, or learns to look past "ASK".
Done when: on a machine without PyYAML but with `uv`, a plain `python3 scripts/publish-check.py …` gives the same answer, output and exit code as one with PyYAML; without `uv`, or when `uv` cannot supply it, the answer stays "ASK" with exit code 2 and names the command to run.
Stage: now
Rounds: 1 blocking reviews, 0 replans
Build driver: pi · anthropic/claude-opus-5-6
Built by: pi · anthropic/claude-opus-5-6:medium
Reviewed by: pi · anthropic/claude-opus-5-6:high
Blocked by: nothing
Kind: bug
Source: self-improve
Planned: bc-draft-to-ready 2026-12-25
Dependencies: none new
Plan driver: pi · anthropic/claude-opus-5-6
Planned by: pi · anthropic/claude-opus-5-6:high
Weight: a check that never answers on one machine → when the import fails, one `uv` child reads the YAML and the script goes on as before. Rejected: restarting the whole script under `uv` (prints the unknown-action warning twice, needs a guard against restarting again, and `uv`'s own exit code 2 looks like "ASK"); a YAML reader of our own; a second policy format
State model: none, one process reads one file and prints an answer; the child holds nothing and exits
Plan review: approved 2026-12-25 by reviewer (pi · anthropic/claude-opus-5-6:medium)

## Requirements

Checked at `db0612d8`.

- Checked: `concepts/bc-ready-to-done/body/scripts/publish-check.py` line 137 has `import yaml`, and its `except ImportError:` prints "ASK: PyYAML unavailable, cannot evaluate policy — treat as no matching rule" and returns 2. `scripts/publish-check.py` only runs that file, so one change covers both ways in.
- Checked: with a Python 3.14 that has no PyYAML and an empty `uv` cache, `uv` 0.9.18 fetched PyYAML and read a policy in 1.4 s.
- Checked: `--no-project` is not enough. `uv` still read an `uv.toml` in the current folder and tried the package index named there. A `.python-version` file there changed which Python it looked for. The check runs inside repositories written by others, so such a file could choose the code that answers "may I push?". The policy's own folder is safe from this: `POLICY` is always `agent-concepts/publish.yaml` in the user's config folder.
- Checked: a policy that is not valid YAML ends today in a Python error trace and exit code 1, not in "ASK".
- Unproven: the Homebrew Python on the owner's Mac behaves the same. No step depends on it.

1. PyYAML is used directly when it imports. Then `uv` is never called.
2. When the import fails and `uv` is on `PATH`, one child reads the policy text from standard input and returns the parsed value. The rest of `main()` runs unchanged on it. Answer, standard output, standard error and exit code are the same as with PyYAML, also for a policy holding an unquoted date. One exception: a policy that is not valid YAML makes the child fail, so requirement 3 applies; with PyYAML the error trace stays as it is.
   - Run `uv run -q --no-project --python <sys.executable> --with pyyaml python -I -c <reader>`, with the folder of the policy file as working folder and a time limit of 60 s.
   - Return the value with `pickle`. JSON would turn dates into errors or text. The child is our own code, so reading its output adds no new trust.
3. When `uv` is missing, fails or takes too long: exit code 2, the present "ASK" line first, then one line with the command to run: `uv run --no-config --no-project --python <sys.executable> --with pyyaml python <script> <the same arguments>` (`--python` added after review: without it a `.venv` in the checked repository answered), quoted for a shell. If the child wrote an error, pass it on to standard error.
4. The missing-policy and unreadable-policy answers still come before any of this.

## Evidence

Observed 2026-12-24 at `3276ff2d`, in one session on a Mac (private reflection report of 2026-12-24 about a command line redesign, proposal 2).

- **The incident:** at 09:39 and 16:32 UTC the check answered "ASK: PyYAML unavailable, cannot evaluate policy — treat as no matching rule". Both times it was asked again through `uv`. Seen again later that day for this repository: plain `python3` says "ASK", and the same question through `uv run -q --no-project --with pyyaml python` says "MATCH".
- **The cause:** `concepts/bc-ready-to-done/body/scripts/publish-check.py`, `main()`: `except ImportError:` prints that line and returns 2. The Mac's `python3` (Homebrew, 3.14) has no `yaml`; the owner's two Linux machines have it.
- **How often:** every plain call on that Mac. Other sessions there were not searched.
- **What it would not have prevented:** no push went wrong. The cost was a second command each time.
- **Why it matters more soon:** a private item plans a hook that holds an agent's push until this check says "MATCH". From a machine without PyYAML it would hold every push.
- **Existing cover:** `policies/README.md` § Checking a rule says the checker needs PyYAML. Nothing says how to get it.
- **Cost (the filing agent's estimate):** a few lines, tests and a review, one to two hours.
- **Overlaps:** no open draft.

## Known facts for planning

- The `uv` route took 0.6 seconds with PyYAML already in its cache. A first run has to download it, so it needs a network; not tried here.
- `--no-project` keeps `uv` from reading the project files of the folder the check is run in.
- `test_publish_check_distinguishes_missing_policy_from_missing_pyyaml` in `scripts/tests/test_publish_check.py` hides PyYAML through `PYTHONPATH`, which a restarted check would inherit. A restart that still finds no PyYAML must end with "ASK", not restart again.
- There are two ways in, the bundled script and `scripts/publish-check.py`; the tests cover both.

## Steps

- [x] **The check reads the policy without PyYAML**
  - Review: approved by bc-drain-reviewer (Spec and Standards) 2026-12-25, one combined review of the seven items
  - Blocked by: nothing.
  - Files: the bundled `publish-check.py`, `scripts/tests/test_publish_check.py`, `policies/README.md` § Checking a rule ("needs Python 3, Git and PyYAML" becomes PyYAML, or `uv` to fetch it), `concepts/bc-ready-to-done/CONCEPT.md`, `CHANGELOG.md`, `.bc-agent/log.md`.
  - Tests use a fake `uv` on `PATH` that logs its arguments and working folder and runs the reader with the test's own Python; no test uses the network. Watch each fail first:
    - For every answer `main()` can give after the import (match, no rule, excluded change, no remote, unverifiable checkout, unknown action, a rule whose `id` is an unquoted date), code, output and error text equal those of a run with PyYAML. This table is the Level 2 evidence.
    - `uv` is called exactly once without PyYAML, and never with it.
    - The logged working folder is the policy's folder when the check starts in a repository that holds an `uv.toml`, and `--python` names the running Python.
    - No `uv`, a `uv` that exits 1 or 2, and a policy that is not valid YAML each give "ASK", the command and exit code 2.
  - `test_publish_check_distinguishes_missing_policy_from_missing_pyyaml` must now also hide `uv`, or it fails on machines that have it.
  - Then once by hand with the real `uv`, from a virtual environment without PyYAML, inside a throwaway repository whose `uv.toml` names an index that does not exist: the answer equals the one with PyYAML. Record command and output in the handoff.
  - Done when: `python3 -m pytest -q scripts/tests/test_publish_check.py` and `python3 scripts/lint.py` pass, and the handoff holds each watched failure and the run with the real `uv`.
  - Out of scope: the policy format, the rules it decides, the planned push hook, installing PyYAML or `uv`.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Local full gate (about 7 min) | 1 | Integrated tree | Shared with the six other items planned on 2026-12-25, as is one independent review of the combined diff | Review |

## Notes

- **One builder** takes this item and `347-builder-handoff-shows-each-new-test-can-fail`: both change `bc-ready-to-done`. No pressure test here, because no instruction text changes.
- Agent's choice, 2026-12-25: fetching PyYAML with `uv` without asking, as this item's `Done when:` already says. The command the owner types today does the same.
- The 60 s limit has no test of its own; it uses the same failure path as a `uv` that exits 1.

## Outcome

Without PyYAML the check now reads the policy through one `uv` child and answers as it does with PyYAML. Without a working `uv` it says ASK, exits 2 and prints the command to run (`fd938e0c`). Review found that the first form of that command let a `.venv` in the checked repository print a false MATCH; it now names the Python to use, and the forged repository gets ASK. Full gate at `fd938e0c`: 2167 passed, 16 skipped.

Spent: 2h 59m active, 21.7M tokens, $20.59 (estimated; pi 9 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
