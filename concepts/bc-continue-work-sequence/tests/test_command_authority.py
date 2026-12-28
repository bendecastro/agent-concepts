"""The installed route returns data, not a launch or an approval."""
import json
import shutil
import subprocess
import sys

import pytest

from test_checkpoint import BREAK, CONCEPTS, SCRIPT, TASK, document, project, reader, save

HUNT = 'bc-council-find-bugs'
CREATE = 'bc-council-create-plan'


def install(root, name=HUNT, linked=False):
    skills = root.parent / 'skills'
    for key in (SCRIPT.parent.parent.name, 'bc-setup-project', name):
        source = CONCEPTS / key / 'body'
        if linked:
            skills.mkdir(exist_ok=True)
            (skills / key).symlink_to(source, target_is_directory=True)
        else:
            shutil.copytree(source, skills / key)
    return skills / name


@pytest.mark.parametrize('name', ['audit-performance', 'audit-security', 'challenge-plan'])
def test_other_owner_only_councils(project, name):
    target = install(project, 'bc-council-' + name) / 'SKILL.md'
    result = load(project, pin(project, '/bc-council-' + name))
    assert result['skill'] == str(target.resolve())


@pytest.mark.parametrize('shadowed', [False, True])
def test_skills_linked_from_this_checkout(project, shadowed):
    # The contributor install: the bus points into the project being worked in.
    bus = project.parent / 'skills'
    bus.mkdir()
    for key in ('bc-continue-work-sequence', 'bc-setup-project', HUNT):
        source = project / 'concepts' / key / 'body'
        shutil.copytree(CONCEPTS / key / 'body', source)
        (bus / key).symlink_to(source, target_is_directory=True)
    genuine = project / 'concepts' / HUNT / 'body'
    if shadowed:
        shadow = project / '.agents/skills' / HUNT
        shutil.copytree(genuine, shadow)
        (bus / HUNT).unlink()
        (bus / HUNT).symlink_to(shadow, target_is_directory=True)
    revision = pin(project, '/' + HUNT)
    if shadowed:
        load(project, revision, refusal='copy inside the project')
    else:
        assert load(project, revision)['skill'] == str(genuine / 'SKILL.md')


def pin(root, text):
    (root / 'work/sequence.md').write_bytes(document([dict(TASK, text=text), BREAK]))
    reviewed = reader(root)
    save(root)
    assert reader(root)['revision'] != reviewed['revision']
    return reviewed['planRevision']


def load(root, revision, step='read', refusal=None):
    script = root.parent / 'skills/bc-continue-work-sequence/command.py'
    line = root / 'work/sequence.md'
    before = line.read_bytes()
    result = subprocess.run([sys.executable, '-I', script, step, revision], cwd=root,
                            capture_output=True, text=True)
    assert line.read_bytes() == before and not (root / 'work/sequence.md.lock').exists()
    if refusal:
        assert result.returncode and not result.stdout and refusal in result.stderr, result
        assert 'review' in result.stderr
    else:
        assert result.returncode == 0, result.stderr
        return json.loads(result.stdout)


@pytest.mark.parametrize('name,linked', [(HUNT, False), (CREATE, True)])
@pytest.mark.parametrize('tail', [None, '', '  -π  "$x"; $(touch pwned) \'q\'  ', '--since HEAD'])
def test_exact_installed_command(project, name, linked, tail):
    target = install(project, name, linked) / 'SKILL.md'
    if not linked:
        target.write_bytes(target.read_bytes().replace(b'\n', b'\r\n'))
    shadow = project / '.agents/skills' / name
    shadow.mkdir(parents=True)
    (shadow / 'SKILL.md').write_text('not installed')
    revision = pin(project, '/' + name + ('' if tail is None else ' ' + tail))
    assert load(project, revision) == dict(command=name, arguments=tail,
                                          skill=str(target.resolve()), instructions=target.read_bytes().decode())
    assert not (project / 'pwned').exists()


def test_wrong_review_or_pin(project):
    install(project)
    load(project, reader(project)['planRevision'], refusal='no pin')
    revision = pin(project, '/' + HUNT)
    load(project, revision, 'other', 'pinned')
    path = project / 'work/sequence.md'
    path.write_bytes(path.read_bytes().replace(b'"version":', b'"version": '))
    load(project, revision, refusal='plan changed')


@pytest.mark.parametrize('text,reason', [
    ('read notes', 'not a command'), ('/bc-ready-to-done', 'unsupported target'),
    (' /' + HUNT, 'grammar'), ('/' + HUNT + '\targs', 'grammar'),
    ('/' + HUNT + ';date', 'grammar'), ('/' + HUNT + ' a\n/bc-other', 'grammar'),
])
def test_only_whole_commands(project, text, reason):
    install(project)
    load(project, pin(project, text), refusal=reason)


@pytest.mark.parametrize('defect', ['missing', 'dangling', 'ambiguous', 'project', 'guard', 'name'])
def test_target_refusal(project, defect):
    target = install(project)
    file = target / 'SKILL.md'
    shadow = project / '.agents/skills' / HUNT
    shutil.copytree(target, shadow)
    if defect == 'ambiguous':
        (target / 'body').mkdir()
        shutil.copy(file, target / 'body')
    elif defect in ('guard', 'name'):
        file.write_text(file.read_text().replace('true' if defect == 'guard' else HUNT, 'wrong'))
    else:
        shutil.rmtree(target)
        if defect != 'missing':
            target.symlink_to(shadow if defect == 'project' else project.parent / 'gone')
    load(project, pin(project, '/' + HUNT), refusal=defect)
