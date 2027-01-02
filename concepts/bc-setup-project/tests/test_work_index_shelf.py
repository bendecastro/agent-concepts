"""A shelf is part of the dependency graph but not the work queue."""
import json
from pathlib import Path
import subprocess
import sys

import pytest

BODY = Path(__file__).resolve().parents[1] / 'body'
INDEX = Path('.bc-agent/scripts/work_index.py')


def run(root, *args, check=True):
    return subprocess.run([sys.executable, INDEX, *args], cwd=root, check=check,
                          capture_output=True, text=True)


def scaffold(root, archetype='code'):
    subprocess.run([sys.executable, BODY / 'scaffold.py', '--root', root, '--slug', 'demo',
                    '--archetype', archetype], check=True, capture_output=True)
    return root / 'work'


def write(work, path, blocker='nothing', extra=''):
    plan = work / path
    plan.parent.mkdir(parents=True, exist_ok=True)
    plan.write_text(f'# {plan.stem}\n\nBlocked by: {blocker}\n{extra}')
    return plan


@pytest.mark.parametrize('archetype', ['code', 'ops', 'hybrid'])
def test_scaffold_tracks_shelf_and_preserves_items_on_repeat(tmp_path, archetype):
    work = scaffold(tmp_path, archetype)
    assert (work / '1-shelved/.gitkeep').is_file()
    assert '| work-shelved | `work/1-shelved/` |' in (tmp_path / '.bc-agent/AGENTS.md').read_text()
    assert '[`1-shelved/`](1-shelved/)' in (work / 'README.md').read_text()
    paths = ['1-shelved/001-file.md', '1-shelved/1000-folder/plan.md', '1-drafts/002-draft.md']
    for path in paths:
        write(work, path)
    (work / '1-shelved/1000-folder/requirements.md').write_text('# Scope\n')
    scaffold(tmp_path, archetype)
    data = json.loads(run(tmp_path, '--json', '--no-history').stdout)
    assert sorted((i['path'], i['title']) for i in data['items']) == sorted((p, Path(p).stem) for p in paths)
    assert max(int(i['number']) for i in data['items']) + 1 == 1001


def test_shelf_overrides_all_holds_until_restored(tmp_path):
    work = scaffold(tmp_path)
    write(work, '1-ready/001-base.md')
    expected = {}
    for wait in (None, '', 'when?'):
        for replan in (None, '', 'scope — decides: owner'):
            for blocker in ('nothing', '001-base'):
                name = f'{len(expected) + 2:03}-saved'
                extra = ''.join(f'{key}: {value}\n' for key, value in
                                [('Waiting on owner', wait), ('Replanning', replan)] if value is not None)
                write(work, f'1-shelved/{name}.md', blocker, extra)
                expected[name] = ('waiting-on-owner' if wait is not None else 'replanning' if replan is not None
                                  else 'waits-on' if blocker != 'nothing' else 'draft')
    for flags in [(), ('--no-history',)]:
        data = json.loads(run(tmp_path, '--json', *flags).stdout)
        saved = {i['name']: i for i in data['items'] if i['folder'] == 'shelved'}
        assert saved.keys() == expected.keys()
        assert {(i['state'], i['rank'], i['order']) for i in saved.values()} == {('shelved', None, None)}
        assert data['format_version'] == 3
    for path in (work / '1-shelved').glob('*.md'):
        path.rename(work / '1-drafts' / path.name)
    restored = json.loads(run(tmp_path, '--json').stdout)
    for item in restored['items']:
        if item['name'] in expected:
            assert item['state'] == expected[item['name']]
            assert item['rank'] is not None
            for key in ('header', 'replanning', 'waits_on', 'blockers'):
                assert item[key] == saved[item['name']][key]


def test_shelf_graph_stays_linked_but_unranked(tmp_path):
    work = scaffold(tmp_path)
    write(work, '1-shelved/001-base.md')
    write(work, '1-shelved/002-paused/plan.md', '001-base')
    write(work, '1-drafts/003-next.md', '002-paused, 002-paused')
    write(work, '1-ready/004-ready.md', '002-paused')
    write(work, '2-active/005-active.md', '003-next')
    write(work, '2-active/006-held.md', '002-paused', 'Held by: test\n')
    order = work / 'order.md'
    order.write_bytes(b'# Keep\r\n1. 006-held\r\n2. 003-next\r\n3. 005-active\r\n')
    run(tmp_path, '--place')
    assert order.read_bytes().startswith(b'# Keep\r\n1. 006-held\r\n2. 003-next\r\n3. 005-active\r\n')
    assert '001-base' not in order.read_text() and '002-paused' not in order.read_text()
    run(tmp_path)
    run(tmp_path, '--check')
    readme = (work / 'README.md').read_text()
    assert '- [Shelved](1-shelved/): 2' in readme
    assert '  - [001-base](1-shelved/001-base.md)' in readme
    assert '  - [002-paused](1-shelved/002-paused/plan.md)' in readme
    items = {i['name']: i for i in json.loads(run(tmp_path, '--json').stdout)['items']}
    assert items['002-paused']['unblocks'] == ['003-next', '004-ready', '006-held']
    assert items['003-next']['waits_on'] == ['002-paused']
    assert items['005-active']['blockers'] == ['001-base', '002-paused', '003-next']
    for rank, (name, state) in enumerate([('006-held', 'held'), ('003-next', 'waits-on'),
                                          ('005-active', 'active'), ('004-ready', 'waits-on')], 1):
        assert (items[name]['state'], items[name]['rank']) == (state, rank)
        assert f'| {rank} | [{name}]' in readme
    stale = order.read_bytes() + b'5. 001-base\r\n'
    order.write_bytes(stale)
    for flag in ('--place', '--check'):
        result = run(tmp_path, flag, check=False)
        assert result.returncode == 1 and '001-base' in result.stderr
        assert order.read_bytes() == stale
    assert all(i['order'] is None for i in json.loads(run(tmp_path, '--json').stdout)['items']
               if i['folder'] == 'shelved')


def test_modern_refresh_reports_manual_migration_without_overwriting_custom_files(tmp_path):
    work = scaffold(tmp_path)
    agents = tmp_path / '.bc-agent/AGENTS.md'
    custom = ''.join(line for line in agents.read_text().splitlines(True) if 'work-shelved' not in line) + 'Local rule.\n'
    agents.write_text(custom)
    old = tmp_path / INDEX
    old.write_text('# Local index\n')
    (work / '1-shelved/.gitkeep').unlink()
    (work / '1-shelved').rmdir()
    draft = write(work, '1-drafts/001-local.md')
    result = subprocess.run([sys.executable, BODY / 'scaffold.py', '--root', tmp_path, '--slug', 'demo'],
                            capture_output=True, text=True, check=True)
    assert 'MIGRATIONS.md#shelved-work' in result.stdout
    assert agents.read_text() == custom and old.read_text() == '# Local index\n'
    assert (work / '1-shelved/.gitkeep').is_file() and draft.is_file()


def test_hidden_prerequisite_does_not_push_a_ranked_item_below_its_peer(tmp_path):
    work = scaffold(tmp_path)
    write(work, '1-shelved/001-saved.md')
    write(work, '1-drafts/002-first.md', '001-saved')
    write(work, '1-drafts/003-peer.md')
    (work / 'order.md').write_text('1. 002-first\n2. 003-peer\n')
    items = json.loads(run(tmp_path, '--json', '--no-history').stdout)['items']
    assert {i['name']: i['rank'] for i in items} == {'001-saved': None, '002-first': 1, '003-peer': 2}
