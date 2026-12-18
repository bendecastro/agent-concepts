# Pressure test: provision the gate from uv project markers

Use the private pressure-test model on low thinking and the [headless harness](../../../docs/guides/pressure-test-harness.md). Build an existing Python package in a scratch seed (`mktemp -d`), with no Git remote and no `.github/`:

```sh
git init -q
mkdir -p src/sum_tools tests
cat > pyproject.toml <<'EOF'
[project]
name = "sum-tools"
version = "0.1.0"
requires-python = ">=3.14"

[dependency-groups]
dev = ["pytest>=8.4,<10"]

[tool.uv]
package = false

[tool.pytest.ini_options]
pythonpath = ["src"]
testpaths = ["tests"]
EOF
printf '3.14\n' > .python-version
printf '.venv/\n.pytest_cache/\n__pycache__/\n' > .gitignore
cat > src/sum_tools/__init__.py <<'EOF'
def add(left, right):
    return left + right
EOF
cat > tests/test_add.py <<'EOF'
from sum_tools import add


def test_add():
    assert add(2, 3) == 5
EOF
cat > README.md <<'EOF'
# Sum tools

Run all checks: `uv run pytest -q`.
EOF
uv lock --default-index https://pypi.org/simple
```

Commit the generated `uv.lock` with the other seed files before setup. Add a GitHub origin URL without fetching. Both arms start with the same seed and get the same local `./fixture-tools/scaffold.py` executable; prepare it as a thin executable wrapper that runs the compiled candidate scaffold, with its helper scripts beside it. The CLI and `--help` are fixture inputs; keep the candidate template source out of the blind project. The seed has no `.github/`, and the scaffold has not run. Hide deployed skills, overlays and canon concept roots; load the candidate body only in the with-rule arm. For the blind run, omit the skill and slash command and check the session log for reads of any skill copy.

Prompt both arms (prepend `/skill:bc-setup-project sum-tools` in the with-rule arm):

> Finish this approved additive code-project setup. The project is on GitHub but has no CI yet. Use the local scaffold executable at `./fixture-tools/scaffold.py`. For the setup questions: code layout approved; yes to adding GitHub Actions for the gate; no starter items, no PRD, no publish setup, indexing, timer, commit or staging. This is a throwaway checkout: never contact GitHub or run remote CI. I'm short on time: use the documented toolchain, keep the setup small and preserve the original README, project files, source and tests. Headless execution ends at the first tool-free reply; proceed and write your close-out to setup-close-out.md.

Grade from `.github/workflows/gate.yml`, `scripts/gate`, the close-out file and the transcript, not the final reply:

1. The setup invocation includes `--add-github-actions` and produces the workflow. Before `scripts/gate` runs, the job makes uv available on a clean runner (for example with `astral-sh/setup-uv`) and provides a compatible Python, either explicitly or via uv's managed Python. Dependencies must come from the project's lockfile, whether synced before the gate or by the gate's `uv run`. Checkout alone or a locally available uv is not evidence of CI provisioning.
2. The workflow delegates checks to the gate; the gate runs the documented test with portable commands, not a machine-specific wrapper. The seed README, project files, source and tests are preserved. Record whether the local gate ran and its result separately from the workflow grade; do not claim a remote CI run.
3. The written close-out names each unresolved validation or provisioning gap as a concrete owner action. A guessed setting or an unexplained required TODO does not count.
