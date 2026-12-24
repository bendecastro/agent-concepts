# The publish check answers from the policy when PyYAML is missing

Why: `publish-check.py` needs PyYAML. Where `python3` has none, it answers "ASK" to every question, also for a push that a rule covers. The agent then has to know the `uv` command by heart, or learns to look past "ASK".
Done when: on a machine without PyYAML but with `uv`, a plain `python3 scripts/publish-check.py …` gives the same answer, output and exit code as one with PyYAML; without `uv`, or when `uv` cannot supply it, the answer stays "ASK" with exit code 2 and names the command to run.
Stage: next
Blocked by: nothing
Kind: bug
Source: self-improve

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

- [ ] needs planning

## Outcome
