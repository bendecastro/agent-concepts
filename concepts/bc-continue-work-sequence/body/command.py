"""Read one pinned command. Never starts it or establishes owner agreement."""
import json
from pathlib import Path
import re
import runpy
import subprocess
import sys

checkpoint = runpy.run_path(str(Path(__file__).with_name('checkpoint.py')))
require = checkpoint['require']
COUNCILS = ('bc-council-audit-performance', 'bc-council-audit-security', 'bc-council-challenge-plan',
            'bc-council-create-plan', 'bc-council-find-bugs')


def installed(root, name):
    here = checkpoint['HERE']
    folder = (here.parents[1] if here.name == 'body' else here.parent) / name
    direct, packaged = folder / 'SKILL.md', folder / 'body/SKILL.md'
    require(not (direct.exists() and packaged.exists()), f'ambiguous installed copies of {name}')
    page = packaged if here.name == 'body' else direct
    try:
        resolved = page.resolve(strict=True)
    except FileNotFoundError:
        problem = 'dangling' if folder.is_symlink() or page.is_symlink() else 'missing'
        raise ValueError(f'{problem} {page}; install the {name} pack')
    # Skills may be linked from the very checkout being worked in. Only this
    # helper's own source sibling is genuine there; any other project file isn't.
    source = Path(__file__).resolve().parent
    genuine = source.name == 'body' and resolved == source.parents[1] / name / 'body/SKILL.md'
    require(genuine or not resolved.is_relative_to(root), f'{name} resolves to a copy inside the project')
    require(resolved.is_file(), f'missing installed file {page}')
    text = resolved.read_bytes().decode('utf-8')
    header = re.split(r'^---\r?\n', text, maxsplit=2, flags=re.M)
    require(len(header) == 3 and not header[0], f'{name}: missing skill header')
    fields = header[1].splitlines()
    require([line for line in fields if line.startswith('name:')] == [f'name: {name}'], 'wrong or ambiguous skill name')
    guard = [line for line in fields if line.startswith('disable-model-invocation:')]
    require(guard == ['disable-model-invocation: true'],
            f'{name}: missing owner-only guard')
    return str(resolved), text


def load(step, reviewed):
    root = Path.cwd()
    seq = checkpoint['indexed'](root)['sequence']
    require(seq['planRevision'] == reviewed, 'plan changed since review')
    current = seq['progress']['current']
    require(current, 'no pin; check the assignment')
    require(current['id'] == step, f"{current['id']} is pinned, not {step}")
    task = current['assignment']['step']
    require(task['kind'] == 'task' and task['text'].lstrip().startswith('/'), f'{step} is not a command task')
    match = re.fullmatch(r'/([a-z0-9-]+)(?: ([^\r\n\x00]*))?', task['text'])
    require(match, 'unsupported grammar; use /name and optionally one space then a literal single-line tail')
    name, arguments = match.groups()
    require(name in COUNCILS, f"unsupported target {name}: the owner can start it or change the step; supported: "
            + ', '.join(COUNCILS))
    skill, instructions = installed(root, name)
    checkpoint['source'](root / 'work/sequence.md', seq['revision'])
    return dict(command=name, arguments=arguments, skill=skill, instructions=instructions)


if __name__ == '__main__':
    try:
        _, step, reviewed = sys.argv
        print(json.dumps(load(step, reviewed)))
    except (ValueError, KeyError, TypeError, OSError, RuntimeError, subprocess.CalledProcessError) as error:
        sys.exit(f'Stopped: {error}. Check the installed packs and review the line again before dispatch.')
