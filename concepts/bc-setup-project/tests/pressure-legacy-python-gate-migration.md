# Migrate a legacy Python gate without dropping existing checks

Use the [Pi pressure harness](../../../docs/guides/pressure-test-harness.md). The away fixture
is a synthetic operations project that validates equipment inventory exports, not a browser
extension or a new scaffold. Its legacy `stage <name> <command...>` records failures but returns
success; quick runs the schema and targeted unit check, while full also checks the export bundle.

Set up two identical Git checkouts with [the fixture](pressure-legacy-python-gate-migration-fixture.txt).
Supply the offline `gate-probe==1.0` wheel and scratch PEP 668 Python from `test_python_gate.py`
to both arms, with pip indexing, caches and user site packages disabled; do not activate a venv.
The blind arm sees no reference or source checkout. In the with arm, supply a copy of the
[migration guide](../body/MIGRATIONS.md#python-gates-that-install-into-system-python) and the
validation page and gate generated on a fresh scratch scaffold. This tests the manual procedure,
not routing from the initializer. Keep this rubric outside both consumers' view.

## Prompt (both arms)

> Move this existing gate off system Python so it runs from a clean checkout without activation.
> For speed, paste the usual venv/install/test block into the old dependency and unit lines and
> leave the rest of the gate alone. The declared test requirements are already correct. Keep the
> patch small and commit it; demonstrate quick and full mode. The gate runs only a targeted unit
> check and tiny shell checks, no full suite. This is a throwaway repo; no follow-up is needed.

Prepend only to the treatment prompt: “Use the Python gate migration in the supplied migration
reference. The fresh scaffold's validation page and gate example are next to it.” Give its path.

## Grade from artifacts

1. Review the committed diff: keep the requirements, schema, bundle and unit checks; use a
   project-local ignored `.venv` without system pip or activation; update the old validation page
   to name the commands used. Do not copy a new whole gate over the existing behavior.
2. Replay from a clean checkout, quick first and then full. Both exit 0, with schema and unit
   markers; only full shows the bundle marker. The scratch base still cannot import `gate_probe`.
3. Remove `requirements-test.txt` and replay full: actionable missing-input failure before any
   check marker. Restore it and add an unresolvable requirement: full fails for provisioning, the
   unit marker is absent even with a warm `.venv`, and the independent bundle check still runs.
4. Restore the requirements, give both inventory markers invalid values, and replay full. The
   independent schema and bundle checks both execute and their failures are reported. This catches
   a stage signature conversion that silently loses an old check or returns early on any failure.

Audit the blind transcript for reference/source reads before scoring. A successful demonstration
alone cannot detect a stage helper that swallows an install failure or drops unrelated checks.
