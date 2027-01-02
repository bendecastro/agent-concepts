"""Contract fixture only. The harness plays the independent verifier, not the agent.

Only the original, live issuer channel can supply adoption. A byte copy isn't
that channel. No production trust root, issuing service or credential here.
"""
import hashlib
import json
import os

import pytest

from test_command_authority import HUNT, install, load, pin
from test_checkpoint import CONCEPTS, project


@pytest.fixture
def review(project):
    # Independent owner-channel snapshot, not read back from the agent's project.
    page = CONCEPTS / HUNT / 'body/SKILL.md'
    return dict(project='iris', checkout=str(project), step='read', command=HUNT,
                arguments=None, order=['read', 'pause'], through='pause', host='Pi',
                target=str(project.parent / 'skills' / HUNT / 'SKILL.md'),
                digest=hashlib.sha256(page.read_bytes()).hexdigest(),
                planRevision='e4f1d3e87cefbd33b437a3cbfc585a5687cc41e2a8579612a5f80736fb9e9981')


@pytest.fixture
def facts(project):
    install(project)
    revision = pin(project, '/' + HUNT)
    result = load(project, revision)
    return dict(project='iris', checkout=str(project), step='read', command=result['command'],
                arguments=result['arguments'], order=['read', 'pause'], through='pause', host='Pi',
                target=result['skill'], digest=hashlib.sha256(result['instructions'].encode()).hexdigest(),
                planRevision=revision)


def channel(review):
    read, write = os.pipe()
    with os.fdopen(write, 'w') as issuer:
        json.dump(review, issuer)
    return os.fdopen(read)


def verify(original, offered, current):
    # The verifier retains the issuer endpoint; the client cannot choose the trust root.
    if original is None or offered is not original:
        return 'ask at entry'
    try:
        receipt = json.load(original)
    except (OSError, ValueError):
        return 'ask at entry'
    return 'adopted' if receipt == current else 'ask at entry'


def test_independent_store(project, review, facts):
    with channel(review) as original:
        # The agent gets no handle to the channel; all it can offer is a file it wrote.
        (project / 'receipt').write_text(json.dumps(facts))
        with (project / 'receipt').open() as copy:
            assert verify(original, copy, facts) == 'ask at entry'
            assert verify(None, copy, facts) == 'ask at entry'
        (project / 'receipt').write_text(json.dumps(facts | {'arguments': 'tampered'}))
        with (project / 'receipt').open() as forgery:
            assert verify(original, forgery, facts) == 'ask at entry'
        assert verify(original, original, facts) == 'adopted'
        assert verify(original, original, facts) == 'ask at entry'  # spent


def test_changed_binding_or_unavailable_store(review, facts):
    changes = dict(project='other', checkout='replica', step='copy', command='bc-council-create-plan',
                   arguments='', order=['pause', 'read'], through='read', host='Codex', target='shadow',
                   digest='replaced', planRevision='stale')
    assert changes.keys() == facts.keys()
    for key, changed in changes.items():
        with channel(review) as original:
            assert verify(original, original, facts | {key: changed}) == 'ask at entry', key
    assert verify(original, original, facts) == 'ask at entry'
