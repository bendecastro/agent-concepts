"""Run the scaffold's first Python test dependency recipe on a scratch-only PEP 668 base."""
import os
import pytest
from pathlib import Path
import shutil
import subprocess
import sys
import sysconfig
from zipfile import ZipFile


SCAFFOLD = Path(__file__).resolve().parents[1] / "body/scaffold.py"


def isolated_python(prefix, env):
    # Relocate CPython without exposing its system site-packages or modifying its stdlib.
    python = prefix / "bin/python3"
    python.parent.mkdir(parents=True)
    shutil.copy2(sys._base_executable, python)
    source = Path(sysconfig.get_path("stdlib"))
    stdlib = prefix / sys.platlibdir / source.name
    stdlib.mkdir(parents=True)
    for path in source.iterdir():
        if path.name not in {"site-packages", "EXTERNALLY-MANAGED", "__pycache__"}:
            (stdlib / path.name).symlink_to(path)
    # Fail closed before any pip invocation if this interpreter cannot be relocated.
    probe = subprocess.run([python, "-c", "import sys, sysconfig; "
                            "assert sys.prefix == sys.base_prefix == sys.argv[1]; "
                            "assert sysconfig.get_path('stdlib') == sys.argv[2]", str(prefix), str(stdlib)],
                           env=env, capture_output=True, text=True)
    if probe.returncode:
        # Some builds (framework or $ORIGIN-runpath interpreters) cannot be relocated this way.
        pytest.skip(f"cannot relocate this interpreter: {probe.stderr.strip()[-200:]}")
    bootstrap = subprocess.run([python, "-m", "ensurepip", "--default-pip"], env=env, capture_output=True, text=True)
    if bootstrap.returncode:
        # Distribution builds (Debian) bundle pip's wheels outside the stdlib, so a relocated copy cannot bootstrap pip.
        pytest.skip(f"cannot bootstrap pip in the relocated interpreter: {bootstrap.stderr.strip()[-200:]}")
    marker = stdlib / "EXTERNALLY-MANAGED"
    marker.write_text("[externally-managed]\nError=This Python belongs to the test fixture.\n")
    return python, marker


def local_test_wheel(wheelhouse):
    wheelhouse.mkdir()
    name = "gate_probe-1.0.dist-info"
    with ZipFile(wheelhouse / "gate_probe-1.0-py3-none-any.whl", "w") as wheel:
        files = {
            "gate_probe.py": "VALUE = 'installed dev dependency'\n",
            f"{name}/METADATA": "Metadata-Version: 2.1\nName: gate-probe\nVersion: 1.0\n",
            f"{name}/WHEEL": "Wheel-Version: 1.0\nRoot-Is-Purelib: true\nTag: py3-none-any\n",
        }
        for path, text in files.items():
            wheel.writestr(path, text)
        wheel.writestr(f"{name}/RECORD", "".join(f"{path},,\n" for path in (*files, f"{name}/RECORD")))


def test_scaffold_python_gate_installs_only_into_its_own_venv(tmp_path, request):
    fixture = tmp_path / "python-gate"
    fixture.mkdir()
    request.addfinalizer(lambda: shutil.rmtree(fixture))
    root = fixture / "project"
    root.mkdir()
    subprocess.run([sys.executable, SCAFFOLD, "--root", root, "--slug", "demo", "--archetype", "code"], check=True)
    validation = (root / ".bc-agent/conventions/validation.md").read_text()
    following = validation.split("## First Python test dependency\n", 1)[1]
    recipe = following.split("```sh\n", 1)[1].split("```", 1)[0]
    gate = root / "scripts/gate"
    stub = gate.read_text()
    assert "#first-python-test-dependency" in stub
    todo = next(line for line in stub.splitlines() if line.startswith("stage todo "))
    gate.write_text(stub.replace(todo, recipe.rstrip()))
    (root / "requirements-test.txt").write_text("gate-probe==1.0\n")
    (root / "test_gate_probe.py").write_text("""import unittest
import sys
from pathlib import Path
import gate_probe

class TestGateProbe(unittest.TestCase):
    def test_dependency_and_interpreter(self):
        self.assertEqual(gate_probe.VALUE, 'installed dev dependency')
        self.assertEqual(Path(sys.prefix), Path.cwd() / '.venv')
        self.assertNotEqual(sys.prefix, sys.base_prefix)
        print('ran isolated unit test')
""")
    env = {key: value for key, value in os.environ.items()
           if not key.startswith(("PIP_", "PYTHON", "UV_")) and key != "VIRTUAL_ENV"}
    env.update(PYTHONDONTWRITEBYTECODE="1", PYTHONNOUSERSITE="1", PIP_CONFIG_FILE=os.devnull,
               PIP_NO_INDEX="1", PIP_NO_CACHE_DIR="1", PIP_FIND_LINKS=str(fixture / "wheelhouse"))
    python, marker = isolated_python(fixture / "managed", env)
    local_test_wheel(fixture / "wheelhouse")
    env["PATH"] = str(python.parent) + os.pathsep + env["PATH"]

    def run(*args, **changes):
        return subprocess.run(args, cwd=root, env={**env, **changes}, capture_output=True, text=True)

    old = run(python, "-m", "pip", "install", "-r", "requirements-test.txt")
    assert old.returncode != 0 and "externally-managed-environment" in old.stderr
    full = run(gate)
    assert full.returncode == 0, full.stdout + full.stderr
    assert "ran isolated unit test" in full.stdout
    venv_config = root / ".venv/pyvenv.cfg"
    venv_mtime = venv_config.stat().st_mtime_ns
    quick = run(gate, "quick")
    assert quick.returncode == 0, quick.stdout + quick.stderr
    assert "ran isolated unit test" in quick.stdout
    assert venv_config.stat().st_mtime_ns == venv_mtime
    assert marker.read_text() == "[externally-managed]\nError=This Python belongs to the test fixture.\n"
    base_import = run(python, "-c", "import gate_probe")
    assert base_import.returncode != 0 and "No module named 'gate_probe'" in base_import.stderr

    (root / "requirements-test.txt").write_text("gate-probe==2.0\n")
    failed_install = run(gate, "quick")
    assert failed_install.returncode != 0
    assert 'test-dependencies: could not install declared test dependencies' in failed_install.stderr
    assert '== unit' not in failed_install.stdout
    assert "ran isolated unit test" not in failed_install.stdout

    shutil.rmtree(root / ".venv")
    missing_venv = fixture / "missing-venv"
    missing_venv.mkdir()
    (missing_venv / "python3").write_text("#!/bin/sh\nexit 1\n")
    (missing_venv / "python3").chmod(0o755)
    failed_venv = run(gate, PATH=str(missing_venv) + os.pathsep + env["PATH"])
    assert failed_venv.returncode != 0 and "venv/ensurepip" in failed_venv.stderr
    assert "ran isolated unit test" not in failed_venv.stdout
