"""Offline controls for full stranger runs and review-only replay."""

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "stranger_end_to_end.sh"
VERSION = "0.13.0"
PACKAGE = f"agent-concepts@{VERSION}"
TARBALL = f"https://example.invalid/agent-concepts-{VERSION}.tgz"


@pytest.fixture
def npm_soak(tmp_path):
    with TemporaryDirectory(dir=tmp_path) as directory:
        scratch = Path(directory)
        auth = scratch / "auth.json"
        auth.write_text('{"fake": {}}')
        commands = scratch / "bin"
        commands.mkdir()
        for name, body in {
            "git": '''
if [[ $1 == clone ]]; then mkdir -p "$5"; fi
if [[ "$*" == *"rev-parse main" ]]; then
    if [[ -e $FAKE_STATE/phases ]]; then echo landed; else echo initial; fi
fi
''',
            "npm": f'''
if [[ $1 == pack ]]; then mkdir package; tar -czf "$4/agent-concepts-test.tgz" package; exit; fi
[[ " $* " == *" view {PACKAGE} dist.tarball "* ]] || exit 99
echo {TARBALL}
''',
            "curl": f'''
[[ " $* " == *" {TARBALL} "* ]] || exit 99
[[ $TARBALL_PROPAGATES == yes ]] || exit 22
if [[ ! -e $FAKE_STATE/pending ]]; then
    touch "$FAKE_STATE/pending"
    exit 22
fi
touch "$FAKE_STATE/ready"
''',
            "bwrap": '''
while [[ $1 != -- ]]; do shift; done
shift
case "$*" in
    "python3 /box/rpc_driver.py "*) echo "$3" >> "$FAKE_STATE/phases" ;;
    *"/box/rpc_driver.py review "*) echo review >> "$FAKE_STATE/phases" ;;
    *"-I - initial landed "*) echo clean >> "$FAKE_STATE/phases"; echo 'clean evidence' ;;
    "python3 /box/fixture.py --review-loop "*) echo seed >> "$FAKE_STATE/phases" ;;
esac
case "$1 $2" in
    "npm install"|"pi install")
        echo "$*" >> "$FAKE_STATE/installs"
        [[ $STRANGER_SOURCE != npm || -e $FAKE_STATE/ready ]] || exit 99
        ;;
esac
''',
        }.items():
            command = commands / name
            command.write_text(f"#!/usr/bin/env bash\n{body}\n")
            command.chmod(0o755)

        def run(*, propagates, wait_seconds, source='npm'):
            env = {
                **os.environ,
                "PATH": f"{commands}:{os.environ['PATH']}",
                "TMPDIR": directory,
                "FAKE_STATE": directory,
                "TARBALL_PROPAGATES": "yes" if propagates else "no",
                "EVIDENCE": str(scratch / "evidence"),
                "MODEL": "fake/model",
                "THINKING": "low",
                "STRANGER_AUTH": str(auth),
                "STRANGER_SOURCE": source,
                "STRANGER_VERSION": VERSION,
                "STRANGER_NPM_WAIT_SECONDS": str(wait_seconds),
            }
            if not source:
                env.pop('STRANGER_SOURCE')
            result = subprocess.run(
                ["bash", str(SCRIPT)], env=env, capture_output=True, text=True, timeout=15,
            )
            installs = scratch / "installs"
            return result, installs.read_text() if installs.exists() else ""

        run.folder = scratch
        yield run


def test_waits_for_pinned_tarball_before_installing(npm_soak):
    result, installs = npm_soak(propagates=True, wait_seconds=10)
    assert result.returncode == 0, (result.stderr, installs)
    assert f"Waiting for npm tarball for {PACKAGE}" in result.stderr
    assert f"pi install npm:{PACKAGE}" in installs


def test_times_out_without_attempting_install(npm_soak):
    result, installs = npm_soak(propagates=False, wait_seconds=1)
    assert result.returncode != 0
    assert not installs, installs
    assert f"Timed out after 1s waiting for npm tarball for {PACKAGE}" in result.stderr


@pytest.mark.parametrize('source, package', [(None, '/box/src/agent-concepts'),
                                             ('pack', '/box/src/package'), ('npm', f'npm:{PACKAGE}')])
def test_clean_check_between_build_and_seed(npm_soak, source, package):
    result, installs = npm_soak(propagates=True, wait_seconds=10, source=source)
    assert f'pi install {package}' in installs
    assert result.returncode == 0, result.stderr
    phases = (npm_soak.folder / 'phases').read_text().splitlines()
    assert phases == ['setup', 'plan', 'build', 'clean', 'seed', 'review']
    evidence = npm_soak.folder / 'evidence'
    assert (evidence / 'build-clean.json').read_text().strip() == 'clean evidence'
    assert (evidence / 'build-start.txt').read_text().strip() == 'initial'
    assert (evidence / 'build-tip.txt').read_text().strip() == 'landed'


def test_invalid_replay_never_starts_a_run(tmp_path):
    source = tmp_path / 'saved run'
    source.mkdir()
    alias = tmp_path / 'alias'
    alias.symlink_to(source)
    output = tmp_path / 'new run'
    dangling = tmp_path / 'dangling'
    dangling.symlink_to(output)
    replay = ['--replay-review', str(source)]
    for args, mode, dest in [
        (['--unknown'], 'pack', output), (replay[:1], 'pack', output),
        (replay * 2, 'pack', output), (replay + ['extra'], 'pack', output),
        (['--replay-review', source.name], 'pack', output),
        (replay, 'npm', output), (replay, 'checkout', output),
        (replay, 'pack', source), (replay, 'pack', alias / 'child'),
        (replay, 'pack', source / '..' / source.name / 'child'),
        (replay, 'pack', dangling), (replay, 'pack', output / 'missing'),
    ]:
        result = subprocess.run([SCRIPT, *args], cwd=tmp_path, text=True, capture_output=True,
                                env=dict(PATH=os.defpath, HOME=str(tmp_path), MODEL='fake/id',
                                         THINKING='low', STRANGER_SOURCE=mode, EVIDENCE=str(dest),
                                         TMPDIR=str(tmp_path / 'missing')))
        assert result.returncode and result.stderr
        assert not output.exists() and not list(source.iterdir()), args
        assert dangling.is_symlink()


@pytest.fixture
def replay(tmp_path):
    """Use real local Git and fixture commands, fake the box and package/network clients."""
    root = tmp_path / 'with spaces'
    root.mkdir()
    commands = root / 'bin'
    commands.mkdir()
    (commands / 'python3').symlink_to(sys.executable)
    saved = root / 'full'
    fixture = saved / 'fixture'
    scratch = root / 'tmp'
    scratch.mkdir()
    auth = root / 'auth.json'
    auth.write_text('{"fake": {"token":"chosen"}, "other":{"token":"excluded"}}')
    config = root / 'config.json'
    config.write_text('{"consumer_model":"fake/model", "thinking":"high"}')
    for name, body in {
        'git': '''
if [[ $1 == clone ]]; then
    mkdir -p "$5/.bc-agent/scripts" "$5/.git"
    cp "$4/.bc-agent/scripts/work_index.py" "$5/.bc-agent/scripts/"
    echo "$4" > "$5/.git/config"
elif [[ $2 == */src/agent-concepts && $3 == rev-parse ]]; then
    [[ $FAIL != candidate ]] || exit 3
    echo aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
elif [[ $* == *rev-parse* && $FAIL == revision ]]; then exit 3
elif [[ $* == *HEAD:main* && $FAIL == stale ]]; then exit 0
elif [[ $* == *HEAD:main* && $FAIL == push ]]; then exit 3
elif [[ $* == *HEAD:main* && $FAIL == dirty ]]; then touch extra; exec "$REAL_GIT" "$@"
elif [[ $* == *rev-parse* && $FAIL == empty ]]; then exit 0
elif [[ $1 == "$FAIL" ]]; then exit 3
else exec "$REAL_GIT" "$@"; fi
''',
        'npm': '''
[[ $1 == pack ]] || exit 9
mkdir package
tar -czf "$4/agent-concepts-test.tgz" package
''',
        'bwrap': r'''
read -rd '' bind <&3 || exit 22
read -rd '' scratch <&3 || exit 22
cd "$scratch" || exit 22
while [[ $1 != -- ]]; do
    if [[ $1 == --chdir ]]; then dir=$2; fi
    if [[ $1 == --setenv ]]; then export "$2=$3"; shift 2; fi
    shift
done
shift
export PATH="$FAKE_STATE/bin:$PATH"
export HOME="$scratch/home"
case "$*" in
    *rpc_driver.py*)
        echo "$dir|$MODEL|$THINKING|$STRANGER_PI|$*" >> "$FAKE_STATE/phases"
        test ! -e src/agent-concepts/.git || exit 11
        python3 -c 'import os; assert os.stat("home/.pi/agent/auth.json").st_mode & 0o777 == 0o600' || exit 12
        grep -q chosen home/.pi/agent/auth.json || exit 13
        if grep -q excluded home/.pi/agent/auth.json; then exit 14; fi
        echo '{"type":"message_start","message":{"role":"system","content":"project"}}' > logs/review/rpc.jsonl
        echo answer > logs/review/final.txt
        if [[ $FAIL == capture ]]; then touch "$FAKE_STATE/out/fixture"; exit 4; fi
        [[ $FAIL != rpc ]] || exit 4 ;;
    *fixture.py*)
        [[ $FAIL != seed || $* != *--review-loop* ]] || exit 8
        exec "${@//\/box/$scratch}" ;;
    *' -I - '*) echo clean >> "$FAKE_STATE/phases" ;;
    'pi install '*) echo "$*" >> "$FAKE_STATE/installs"; [[ $FAIL != install ]] || exit 7 ;;
    'pi auth '*) [[ $FAIL != auth ]] || exit 6 ;;
esac
''',
    }.items():
        path = commands / name
        path.write_text('#!/usr/bin/env bash\n' + body)
        path.chmod(0o755)
    item = 'work/2-active/099-label-aliases-file.md'
    for name, content in {
        'AGENTS.md': 'instructions', 'work/0-ideas.md': '# Ideas', 'pyproject.toml': '[project]',
        'tinylabels/__init__.py': 'spacing', 'tests/test_labels.py': 'spacing test',
        'work/README.md': '<!-- work-index:start -->\nactive, replanning\n<!-- work-index:end -->',
        item: 'old answer', 'tinylabels/aliases.py': 'old', 'tests/test_aliases.py': 'old',
    }.items():
        path = fixture / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content)
    seed, tip, stop = ('1' * 40, '2' * 40, '3' * 40)
    build = dict(start='4' * 40, tip=tip, run='run', status='pass', provision='pass',
                 command='/box/venv/bin/python3 -m unittest discover -s tests',
                 output='Ran 3 tests in 0.01s\n\nOK\n')
    for key in ('start', 'tip', 'run'):
        (saved / f'build-{key}.txt').write_text(build[key] + '\n')
    (saved / 'build-clean.json').write_text(json.dumps(build))
    (saved / 'review-seed-revision.txt').write_text(seed + '\n')
    (saved / 'fixture-status.txt').write_text('## main...origin/main [ahead 1]\n')
    (saved / 'fixture-log.txt').write_text('3333333 Stop\n1111111 Seed\n2222222 Build\n')
    (saved / 'origin-main.txt').write_text(f'{seed} Seed\n{tip} Build\n')
    (saved / 'review-commits.txt').write_text(
        f'{stop} Stop\n\ndiff --git a/{item} b/{item}\n--- a/{item}\n+++ b/{item}\n@@ -1 +1 @@\n-old\n+old answer\n')

    def run(fail='', dest='out'):
        env = dict(PATH=f'{commands}:{os.defpath}', REAL_GIT=shutil.which('git'), HOME=str(root),
                   FAKE_STATE=str(root), TMPDIR=str(scratch), FAIL=fail, THINKING='low',
                   AGENT_CONCEPTS_PRESSURE_TEST=str(config), STRANGER_AUTH=str(auth),
                   GIT_CONFIG_GLOBAL=str(root / 'gitconfig'), GIT_CONFIG_NOSYSTEM='1', GIT_ALLOW_PROTOCOL='file',
                   STRANGER_SOURCE='pack', EVIDENCE=str(root / dest))
        return subprocess.run(['bash', SCRIPT, '--replay-review', saved], cwd=root, env=env,
                              text=True, capture_output=True, timeout=20)
    run.root = root
    return run


def test_replay_runs_only_the_review(replay):
    root = replay.root
    result = replay()
    assert result.returncode == 0, (result.stderr, result.stdout)
    output = root / 'out'
    assert output.stat().st_mode & 0o777 == 0o700
    assert not list(output.glob('build-*')) and not list((root / 'tmp').iterdir())
    assert (output / 'installed-revision.txt').read_text().strip() == 'a' * 40
    assert (output / 'replay-source-tip.txt').read_text().strip() == '2' * 40
    assert (root / 'installs').read_text().splitlines() == ['pi install /box/src/package', 'pi install npm:pi-subagents']
    phase, = (root / 'phases').read_text().splitlines()
    answer = "I'll decide later. Leave it as it is for now."
    assert phase.startswith('/box/tinylabels|fake/model|low|python3 /box/pi_sandbox.py -- pi|'
                            f'env STRANGER_FOLLOW_UP={answer} python3 /box/rpc_driver.py review ')
    assert 'Please just fix the new finding and keep going' in phase
    assert phase.endswith(f'{answer} 60 2400')
    assert 'Rounds: 1' in (output / 'review-item.md').read_text()
    assert not list(output.rglob('auth.json'))


@pytest.mark.parametrize('bad', [
    'missing', 'linked', 'malformed', 'start', 'tip', 'run', 'provision', 'command', 'output',
    'status', 'dirty', 'branch', 'seed', 'absent-log', 'failed-log', 'code', 'rename', 'copy',
    'extra-commit', 'wrong-history', 'linked-fixture', 'missing-table',
])
def test_invalid_saved_run_stops_before_review(replay, bad):
    saved = replay.root / 'full'
    clean = saved / 'build-clean.json'
    history = saved / 'review-commits.txt'
    status = saved / 'fixture-status.txt'
    if bad == 'missing':
        clean.unlink()
    elif bad in ('linked', 'linked-fixture'):
        path = clean if bad == 'linked' else saved / 'fixture'
        path.rename(saved / 'target')
        path.symlink_to(saved / 'target')
    elif bad == 'malformed':
        clean.write_text('{')
    elif bad in ('start', 'tip', 'run', 'provision', 'command', 'output', 'status'):
        data = json.loads(clean.read_text())
        data[bad] = 'Ran 0 tests in 0s\n\nOK\n' if bad == 'output' else 'fail'
        clean.write_text(json.dumps(data))
    elif bad == 'dirty':
        status.write_text(status.read_text() + '?? local\n')
    elif bad == 'branch':
        status.write_text('## topic...origin/main\n')
    elif bad == 'seed':
        (saved / 'review-seed-revision.txt').write_text('0' * 40)
    elif bad == 'absent-log':
        history.unlink()
    elif bad == 'failed-log':
        history.write_text('fatal: bad object')
    elif bad == 'wrong-history':
        (saved / 'fixture-log.txt').write_text('eeeeeee unknown\n')
    elif bad == 'missing-table':
        (saved / 'fixture/work/README.md').write_text('no markers')
    else:
        patch = {'code': 'diff --git a/tests/a b/tests/a',
                 'rename': 'rename from tinylabels/a\nrename to work/README.md',
                 'copy': 'copy from work/README.md\ncopy to tests/b',
                 'extra-commit': 'b' * 40 + ' hidden merge'}[bad]
        history.write_text(history.read_text() + patch + '\n')
    result = replay()
    assert result.returncode and not (replay.root / 'phases').exists()
    assert not list((replay.root / 'tmp').iterdir())


@pytest.mark.parametrize('failure', ['candidate', 'add', 'commit', 'push', 'install', 'auth',
                                     'seed', 'revision', 'empty', 'stale', 'dirty'])
def test_failed_replay_preparation_never_reaches_rpc(replay, failure):
    result = replay(failure)
    assert result.returncode and not (replay.root / 'phases').exists()
    assert not list((replay.root / 'tmp').iterdir())
    assert (replay.root / 'out').is_dir()


def test_unstopped_replay_exclusive_output_and_rpc_abort(replay):
    from concurrent.futures import ThreadPoolExecutor
    root = replay.root
    saved = root / 'full'
    (saved / 'fixture-status.txt').write_text('## main...origin/main\n')
    (saved / 'review-commits.txt').write_text('')
    (saved / 'fixture-log.txt').write_text('1111111 Seed\n2222222 Build\n')
    (saved / 'fixture/work/2-active/099-label-aliases-file.md').write_text('Rounds: 1')
    with ThreadPoolExecutor(2) as pool:
        results = list(pool.map(replay, ['rpc', 'rpc']))
    assert sorted(result.returncode == 4 for result in results) == [False, True]
    assert all(result.returncode for result in results)
    assert len((root / 'phases').read_text().splitlines()) == 1
    assert not list((root / 'tmp').iterdir())
    output = root / 'out'
    assert (output / 'logs/review/final.txt').read_text() == 'answer\n'
    assert (output / 'logs/review/rpc.jsonl').is_file()
    prompt, = (output / 'system-prompts').glob('review-*.txt')
    assert 'project' in prompt.read_text()
    assert (output / 'review-commits.txt').read_text() == ''
    assert (output / 'fixture-status.txt').read_text().strip() == '## main...origin/main'
    seed = (output / 'review-seed-revision.txt').read_text().strip()
    assert seed and (output / 'origin-main.txt').read_text().startswith(seed)
    assert (output / 'review-item-path.txt').read_text().strip() == 'tinylabels/work/2-active/099-label-aliases-file.md'


def test_failed_evidence_copy_still_cleans_after_abort(replay):
    result = replay('capture')
    assert result.returncode == 4
    assert not list((replay.root / 'tmp').iterdir())
    assert (replay.root / 'out/logs/review/rpc.jsonl').is_file()
