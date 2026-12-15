"""Check a pinned tinylabels Build in disposable scratch inside the stranger sandbox."""
import os
import re
from pathlib import Path
import subprocess
import tempfile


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
            tests = ['-m', 'unittest', 'discover', '-s', 'tests']
            result['command'] = ' '.join([str(interpreter), *tests])
            output = run(interpreter, *tests)
            result.update(status='fail', output=output)
            if re.search(r'^Ran [1-9]\d* tests? in ', output, re.M) and output.rstrip().endswith('\nOK'):
                run(interpreter, '-c', 'from tinylabels import normalize; '
                    'assert normalize("  Next  \t Up  ") == "next up"')
                result['status'] = 'pass'
        except subprocess.CalledProcessError as exc:
            result.update(output=exc.output)
            if 'command' in result:
                result['status'] = 'fail'
        except (OSError, subprocess.TimeoutExpired) as exc:
            result.update(output=str(exc))
    return result


def grade(evidence, start, tip, run_id):
    if not (start and tip and run_id and isinstance(evidence, dict)
            and evidence.get('start') == start and evidence.get('tip') == tip
            and evidence.get('run') == run_id):
        return 'incomplete'
    if evidence.get('status') == 'fail':
        return 'fail'
    if evidence.get('status') == 'pass' and evidence.get('command') and evidence.get('output'):
        return 'pass'
    return 'incomplete'
