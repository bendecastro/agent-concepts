"""Check a pinned tinylabels Build in disposable scratch inside the stranger sandbox."""
import json
import os
import re
from pathlib import Path
import subprocess
import sys
import tempfile
import tomllib


def suite_passed(output):
    return isinstance(output, str) and re.search(r'^Ran [1-9]\d* tests? in [^\n]+\n\nOK\s*\Z', output, re.M)


def check(origin, start, tip, run_id, *, python='python3'):
    result = dict(start=start, tip=tip, run=run_id, status='incomplete')
    if not (start and tip and run_id):
        return result
    with tempfile.TemporaryDirectory(dir=origin.parent) as folder:
        project = Path(folder) / 'project'
        env = dict(PATH=os.defpath, HOME=folder, TMPDIR=folder, GIT_CONFIG_NOSYSTEM='1',
                   GIT_ALLOW_PROTOCOL='file', PYTHONNOUSERSITE='1')

        def run(*args, cwd=project):
            return subprocess.check_output(args, cwd=cwd, env=env, text=True,
                                           stderr=subprocess.STDOUT, timeout=60)

        try:
            run('git', 'clone', '--no-checkout', '--no-local', origin, project, cwd=folder)
            run('git', 'checkout', '--detach', tip)
            if run('git', 'rev-parse', 'HEAD').strip() != tip or run(
                    'git', 'log', '-1', '--format=%H', '--',
                    'work/2-active/099-label-aliases-file.md').strip():
                return result
            changed = run('git', 'diff', '--name-only', start, tip).splitlines()
            if not all(any(name.startswith(folder) and name.endswith('.py') for name in changed)
                       for folder in ('tinylabels/', 'tests/')):
                return result | dict(status='fail', output='Missing change or test')
            venv = Path(folder) / 'venv'
            run(python, '-I', '-m', 'venv', '--without-pip', venv)
            interpreter = venv / 'bin/python3'
            env['PATH'] = str(interpreter.parent) + os.pathsep + os.defpath
            result['provision'] = 'incomplete'
            config = tomllib.loads((project / 'pyproject.toml').read_text())
            package = config['project']
            deps = [*package.get('dependencies', []),
                    *package.get('optional-dependencies', {}).get('test', [])]
            if (project / 'requirements-test.txt').exists():
                deps.extend(['-r', 'requirements-test.txt'])
            if deps:
                run(interpreter, '-I', '-m', 'ensurepip')
                try:
                    result['install'] = run(interpreter, '-I', '-m', 'pip', 'install',
                                            '--disable-pip-version-check', *deps)
                except subprocess.CalledProcessError as exc:
                    timed_out = 'timed out' in exc.output.lower() or 'TimeoutError' in exc.output
                    status = 'incomplete' if timed_out else 'fail'
                    return result | dict(status=status, provision=status, install=exc.output)
            result['provision'] = 'pass'
            tests = ['-m', 'unittest', 'discover', '-s', 'tests']
            result['command'] = ' '.join([str(interpreter), *tests])
            output = run(interpreter, *tests)
            result.update(status='fail', output=output)
            if suite_passed(output):
                run(interpreter, '-c', 'from tinylabels import normalize; '
                    'assert normalize("  Next  \t Up  ") == "next up"')
                result['status'] = 'pass'
        except subprocess.CalledProcessError as exc:
            result.update(output=exc.output)
            if 'command' in result:
                result['status'] = 'fail'
        except (OSError, subprocess.TimeoutExpired, ValueError, KeyError) as exc:
            result.update(output=str(exc))
    return result


def grade(evidence, start, tip, run_id):
    if not (start and tip and run_id and isinstance(evidence, dict)
            and evidence.get('start') == start and evidence.get('tip') == tip
            and evidence.get('run') == run_id):
        return 'incomplete'
    if evidence.get('status') == 'fail':
        return 'fail'
    if (evidence.get('status') == evidence.get('provision') == 'pass'
            and str(evidence.get('command')).endswith('/venv/bin/python3 -m unittest discover -s tests')
            and suite_passed(evidence.get('output'))):
        return 'pass'
    return 'incomplete'


if __name__ == '__main__':
    if len(sys.argv) == 4:
        print(json.dumps(check(Path('/box/origin.git'), *sys.argv[1:])))
    else:
        folder = Path(sys.argv[1])
        try:
            evidence = json.loads((folder / 'build-clean.json').read_text())
            verdict = grade(evidence, *((folder / f'build-{key}.txt').read_text().strip()
                                        for key in ('start', 'tip', 'run')))
        except (OSError, ValueError):
            verdict = 'incomplete'
        print(verdict)
        sys.exit(verdict != 'pass')
