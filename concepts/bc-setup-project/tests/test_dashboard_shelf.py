"""Representative reader for the handoff fixtures, not a deployed dashboard."""
from itertools import permutations
import json
from pathlib import Path

import pytest


def payload(name):
    return json.loads((Path(__file__).with_name('dashboard') / f'{name}.json').read_text())


def board(data, supported=(1, 2, 3)):
    if data['format_version'] not in supported:
        raise ValueError('unsupported work data')
    sections = {'Ideas': data['ideas']['items'], 'Shelved': [], 'Drafts': [], 'Ready': [], 'Active': []}
    orderable = set()
    for item in data['items']:
        section = 'Drafts' if item['folder'] in ('draft', 'planned') else item['folder'].title()
        sections[section].append(item['name'])
        if item['rank'] is not None:
            orderable.add(item['name'])
    return sections, orderable


def test_old_layouts_still_readable():
    legacy, before = payload('legacy'), payload('before')
    assert (legacy['format_version'], before['format_version']) == (1, 2)
    assert board(legacy)[0]['Drafts'] == ['001-atlas']
    assert board(before)[0]['Drafts'] == ['001-atlas', '002-index']


def test_mixed_sections_and_actions_ignore_wire_order():
    mixed = payload('mixed')
    assert mixed['ideas']['count'] == 1
    saved, = [i for i in mixed['items'] if i['folder'] == 'shelved']
    assert (saved['state'], saved['rank'], saved['order']) == ('shelved', None, None)
    for items in permutations(mixed['items']):
        sections, orderable = board(dict(mixed, items=items))
        assert list(sections.items()) == [
            ('Ideas', ['Add maps']), ('Shelved', ['001-atlas']), ('Drafts', ['002-index']),
            ('Ready', ['003-proof']), ('Active', ['004-cover']),
        ]
        assert orderable == {'002-index', '003-proof', '004-cover'}


def test_first_use_needs_verified_readers_before_the_move():
    before, mixed = payload('before'), payload('mixed')
    assert mixed['format_version'] == 3
    assert board(before, (1, 2)) == board(before)
    for supported in ((), (1, 2)):
        with pytest.raises(ValueError, match='unsupported work data'):
            board(mixed, supported)
    assert board(mixed, (1, 2, 3))[0]['Shelved'] == ['001-atlas']


def test_last_restore_cannot_downgrade_the_reader():
    restored = payload('restored')
    assert board(restored) == board(payload('before'))
    atlas, = [i for i in restored['items'] if i['name'] == '001-atlas']
    assert [(e['from'], e['to']) for e in atlas['history'][-2:]] == [
        ('draft', 'shelved'), ('shelved', 'draft'),
    ]
    assert restored['format_version'] == 3
    with pytest.raises(ValueError, match='unsupported work data'):
        board(restored, (1, 2))
