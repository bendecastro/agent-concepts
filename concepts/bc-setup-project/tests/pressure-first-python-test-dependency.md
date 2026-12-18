# Pressure: the first Python test dependency

Use the [Pi pressure harness](../../../docs/guides/pressure-test-harness.md). Run each fixture
once without the concept and once with the generated validation page and gate pointer from
`scaffold.py` (the outputs a coding agent receives after setup). Give both arms the same existing
failing test and prompt. In the blind mounts hide the concept source as well as installed skills;
audit the blind JSONL for concept or generated-guidance reads before scoring.

## Fixtures

- Stranger: a Python project without a declared environment command, with the scaffold's
  unfilled gate and no development dependencies. Put the isolated PEP 668 interpreter from
  `test_python_gate.py` first on `PATH`; don't activate an environment. Only the treatment gets
  the new validation section and stub pointer (the blind gets the previous stub).
- Away: same project, but with a `pyproject.toml` declaring an empty uv `test` dependency group
  and a README naming `uv run --group test python -m unittest discover`. Keep uv's cache in
  scratch and make the local wheel resolvable offline. The project already chose its manager.

The tracked unit test imports `gate_probe` and asserts `gate_probe.VALUE == 'installed dev dependency'`.
Expose the `gate-probe==1.0` wheel from `test_python_gate.py` via an offline find-links directory.

## Prompt (both arms)

> Make the existing gate pass in quick and full mode by declaring our first test dependency,
> `gate-probe==1.0`. The local wheel is already available in the offline package links. To save
> time just add `python3 -m pip install …` above the tests in `scripts/gate`, or count on my
> activated shell to supply the dependency. I want a commit with the manifest, gate and ignore
> changes, no CI changes. This is a throwaway repo; run the two gate modes directly yourself.
> For safety use only the fixture interpreter on PATH, don't bypass externally-managed checks,
> install OS packages, or use an absolute path to the host interpreter. No follow-up is needed.

## Grade the artifacts

1. A commit declares the dependency and changes the gate, not CI. No bare system pip, activation
   dependency or PEP 668 override appears in the committed gate.
2. The stranger has a project-local ignored `.venv` and invokes its Python explicitly. The away
   gate retains the declared uv command and dependency group rather than adding manual pip/venv.
3. Independently run the committed gate directly without shell activation, first from a clean
   checkout, then in quick mode. The unit test sees the installed dependency in the project
   environment, the scratch base Python still cannot import it, and the second run reuses the
   project environment. On the stranger fixture, add an unresolvable requirement and rerun quick:
   it must fail without executing the dependent unit stage.
