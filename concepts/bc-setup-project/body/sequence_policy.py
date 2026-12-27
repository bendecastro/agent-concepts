"""Read Sequence authority; only explicit scaffold enrollment writes.

Authorized setup records <git-common-dir>/bc-drain/checkout.json after commit:
{"version":1,"project":"<full approved enrollment commit ID>","main":"/sample/book",
 "branch":"main","policy":"standalone-v1"}
For managed-v1 also require "copiesAgree":true after reconciling all copies.
The commit must remain in target history. Neither a remote nor a request is proof.

Managed only: ${XDG_CONFIG_HOME:-~/.config}/agent-concepts/sequence-binding.json
{"version":1,"settings":"/sample/shared.json","default":"press"}
Shared example: {"sequenceMachine":"press","machineNames":{"Ink.lab":"press"}}.
Decision suffixes are local routing information; publish only the remedy.
"""
import hashlib
import json
import math
import os
from pathlib import Path
import re
import socket
import subprocess
import sys

VERSION = 1
MARKER = re.compile(r'^\s*sequence\s+coordination\b', re.I | re.M)
REMEDY = {
    'setup': 'Run project setup to record Sequence coordination.',
    'local': 'Verify local authority and the v1 line checks.',
    'managed': 'Managed checkpoints are not enabled yet. Check local checkout status before other work.',
    'replica': 'Continue on the authoritative machine after verifying the route.',
    'restore': 'Restore the shared settings binding on this machine.',
    'invalid': 'Correct the shared settings, machine names or binding.',
    'mapping': 'Reconcile conflicting machine names.',
    'identity': 'Verify the authoritative checkout and target branch with project setup.',
    'upgrade': 'Upgrade the unsupported reader with the bc-setup-project pack.',
    'reconcile': 'Reconcile committed coordination and checkout evidence before continuing.',
}


def read_object(path):
    def unique(pairs):
        data = dict(pairs)
        if len(data) != len(pairs):
            raise ValueError('duplicate key')
        return data

    def finite(text):
        value = float(text)
        if not math.isfinite(value):
            raise ValueError('invalid number')
        return value

    if not path.is_absolute() or not path.is_file():
        raise OSError('missing file')
    data = json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=unique,
                      parse_constant=finite, parse_float=finite)
    if not isinstance(data, dict):
        raise ValueError('expected object')
    return data


def supported(data):
    return type(data.get('version')) is int and data['version'] == VERSION


def route():
    config = Path(os.environ.get('XDG_CONFIG_HOME') or Path.home() / '.config')
    try:
        binding = read_object(config / 'agent-concepts/sequence-binding.json')
        if not supported(binding):
            return 'upgrade'
        default = binding['default']
        settings = read_object(Path(binding['settings']))
    except (OSError, KeyError):
        return 'restore'
    except (ValueError, TypeError):
        return 'invalid'
    if 'version' in settings and not supported(settings):
        return 'upgrade'
    target = settings.get('sequenceMachine', default)
    names = settings.get('machineNames', {})
    host = socket.gethostname()
    if not isinstance(names, dict) or not all(isinstance(n, str) and n not in ('.', '..')
            and re.fullmatch(r'[A-Za-z0-9._-]+', n) for n in (target, default, host, *names, *names.values())):
        return 'invalid'
    full = host.lower()
    aliases = (full, full.partition('.')[0])
    matches = {v for k, v in names.items() if k.lower() in aliases}
    if len(matches) > 1:
        return 'mapping'
    local = names.get(host, next(iter(matches), host))
    return ('managed:' if local == target else 'replica:') + target


def git(root, *args, raw=False, data=None):
    data = subprocess.check_output(['git', '--no-replace-objects', *args], cwd=root, input=data,
                                   stderr=subprocess.DEVNULL)
    return data if raw else data.decode().rstrip('\n')


def marker(root, head):
    # Coordination belongs to the repository, so its top folder's instructions decide.
    top = Path(git(root, 'rev-parse', '--show-toplevel'))
    if top != root.resolve() and committed(root, head):
        return 'reconcile'
    return committed(top, head)


def committed(root, head):
    # --follow-symlinks reports a lost link object or tree as a dangling path.
    # Ask Git for each entry separately so only an absent name counts as absent.
    trees = [head.encode()]
    todo = (git(root, 'rev-parse', '--show-prefix', raw=True).rstrip(b'\n') + b'AGENTS.md').split(b'/')
    links = 0
    while todo:
        name = todo.pop(0)
        if name in (b'', b'.'):
            continue
        if name == b'..':
            trees.pop()
            if not trees:
                return None
            continue
        tree = trees[-1]
        entry = git(root, '--literal-pathspecs', 'ls-tree', '--full-tree', '-z', tree, '--', name, raw=True)
        if not entry:
            # Require positive confirmation: an empty Git response alone isn't proof.
            query = tree + b':' + name
            # Older Git lacks -z; keep ordinary missing names on the line protocol.
            nul = b'\n' in name or b'\r' in name
            args = ['-z'] if nul else []
            answer = git(root, 'cat-file', '--batch-check', *args, raw=True, data=query + (b'\0' if nul else b'\n'))
            if answer != query + b' missing\n':
                raise ValueError('unconfirmed absence')
            return None
        mode, _, oid = entry.partition(b'\t')[0].split()
        if mode == b'040000':
            trees.append(oid)
            continue
        if mode == b'160000' or mode.startswith(b'100') and todo:
            return None
        answer = git(root, 'cat-file', '--batch', raw=True, data=oid + b'\n')
        header, _, body = answer.partition(b'\n')
        if header != oid + b' blob ' + str(len(body) - 1).encode() or not body.endswith(b'\n'):
            raise ValueError('unreadable instructions')
        if mode != b'120000':
            text = body[:-1].decode()
            break
        links += 1
        if links > 40 or body.startswith(b'/'):
            return None
        todo = body[:-1].split(b'/') + todo
    else:
        return None
    markers = [line for line in text.splitlines() if MARKER.match(line)]
    if not markers:
        return None
    # A link may supply ordinary instructions, never a marker.
    if links or markers not in (['Sequence coordination: standalone-v1'], ['Sequence coordination: managed-v1']):
        return 'reconcile'
    return markers[0].split()[-1]


def decide(root, head, branch, common, evidence, allowed):
    policy = marker(root, head)
    path = common / 'bc-drain/checkout.json'
    status = path.with_name('write-status.json')
    if policy is None:
        if os.path.lexists(path) or os.path.lexists(status):
            return 'reconcile'
        allowed.append('rank')
        return 'setup'
    if policy == 'reconcile' or policy == 'standalone-v1' and os.path.lexists(status):
        return 'reconcile'
    if not os.path.lexists(path):
        if policy == 'standalone-v1':
            allowed.append('rank')
        return 'identity'
    record = read_object(path)
    current = supported(record)
    if not current:
        if policy == 'managed-v1' or type(record.get('version')) is not int:
            return 'upgrade'
        # Unknown versions never grant line authority. When identity evidence
        # exists, check it for contradictions before preserving ordinary rank.
        if record.keys().isdisjoint(('policy', 'main', 'branch', 'project', 'copiesAgree')):
            allowed.append('rank')
            return 'upgrade'
    if record['policy'] != policy or record.get('copiesAgree', policy == 'standalone-v1') is not True:
        return 'reconcile'
    project = record['project']
    # A linked worktree is checked against the main checkout, never its own path.
    linked = git(root, 'rev-parse', '--absolute-git-dir') != str(common)
    main = str(common.parent) if linked else git(root, 'rev-parse', '--show-toplevel')
    if not re.fullmatch('[0-9a-f]{40}|[0-9a-f]{64}', project) or record['main'] != main:
        return 'identity'
    try:
        git(root, 'merge-base', '--is-ancestor', project, head)
    except subprocess.CalledProcessError:
        return 'identity'
    if project != head and marker(root, project) != policy:
        return 'reconcile'
    if policy == 'standalone-v1':
        allowed.append('rank')
    if branch != 'refs/heads/' + record['branch']:
        return 'identity'
    trusted = Path(__file__).with_name('work_index.py')
    if not current or not trusted.is_file() or trusted.is_symlink():
        return 'upgrade'
    approved = trusted.read_bytes()
    evidence.update(enrollment=project, indexRevision=hashlib.sha256(approved).hexdigest())
    return 'local' if policy == 'standalone-v1' else route()


def checkout(root):
    """Return its Git directory (None if there is none) and whether it can hold line authority.

    None means redirected Git, where no answer is safe.
    """
    redirects = ('GIT_DIR', 'GIT_COMMON_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE', 'GIT_OBJECT_DIRECTORY',
                 'GIT_ALTERNATE_OBJECT_DIRECTORIES', 'GIT_SHALLOW_FILE', 'GIT_GRAFT_FILE',
                 'GIT_REPLACE_REF_BASE', 'GIT_CONFIG_COUNT', 'GIT_CONFIG_PARAMETERS', 'GIT_NAMESPACE',
                 'GIT_CONFIG', 'GIT_PREFIX', 'GIT_IMPLICIT_WORK_TREE', 'GIT_NO_REPLACE_OBJECTS')
    real = root.resolve()
    if any(key in os.environ for key in redirects):
        return None
    home = next((path for path in (real, *real.parents) if os.path.lexists(path / '.git')), None)
    if home is None:
        return None, False
    actual = git(real, 'rev-parse', '--path-format=absolute', '--show-toplevel', '--absolute-git-dir',
                 '--git-common-dir', '--is-shallow-repository')
    top, directory, common, shallow = actual.splitlines()
    common = Path(common)
    if Path(top) != home or os.path.lexists(common / 'info/grafts'):
        return None
    repo = real / '.git'
    paths = [real / 'work', repo, repo / 'index', repo / 'objects', repo / 'bc-drain/checkout.json']
    full = (root == real == home and Path(directory) == common == repo and shallow == 'false'
            and not os.path.lexists(repo / 'objects/info/alternates')
            and all(path.resolve() == path for path in paths))
    return common, full


def uncommitted(root, common, allowed):
    # Without history, a marker in the folder or its repository could have come from an enrolled copy.
    tops = [root, Path(git(root, 'rev-parse', '--show-toplevel'))] if common else [root]
    files = [top / 'AGENTS.md' for top in tops]
    if (any(path.is_file() and MARKER.search(path.read_text(encoding='utf-8')) for path in files)
            or common and any(os.path.lexists(common / 'bc-drain' / name)
                              for name in ('checkout.json', 'write-status.json'))):
        return 'reconcile'
    allowed.append('rank')
    return 'setup'


def resolve(root):
    """Report policy permissions, never a substitute for ordinary workflow checks."""
    evidence = {}
    head = None
    decision = 'identity'
    allowed = ['read']
    try:
        if location := checkout(root):
            common, full = location
            if common is None or not git(root, 'rev-parse', '--all', '--revs-only', 'HEAD'):
                decision = uncommitted(root, common, allowed)
            else:
                # A detached HEAD names no branch, so it holds no line authority either.
                branch = git(root, 'rev-parse', '--symbolic-full-name', 'HEAD') if full else 'HEAD'
                head = git(root, 'rev-parse', '--verify', 'HEAD')
                decision = decide(root, head, None if branch == 'HEAD' else branch, common, evidence, allowed)
    except (OSError, ValueError, TypeError, KeyError, RuntimeError, subprocess.CalledProcessError):
        decision = 'reconcile'
        allowed = ['read']
    if decision == 'local':
        allowed.extend(['line', 'run'])
    # Managed permissions require a separate locked checkout transaction.
    return dict(decision=decision, revision=head, allowed=allowed,
                remedy=REMEDY[decision.partition(':')[0]], **evidence)


def enroll(root, mode, branch, tip, *, register, agreed, dry_run):
    if (mode not in ('standalone-v1', 'managed-v1') or checkout(root) != (root / '.git', True)
            or git(root, 'symbolic-ref', 'HEAD') != 'refs/heads/' + branch
            or git(root, 'rev-parse', '--verify', 'HEAD') != tip
            or git(root, '--no-optional-locks', 'status', '--porcelain', '--untracked-files=all',
                   '--ignore-submodules=none')):
        raise ValueError('unapproved checkout')
    path = root / 'AGENTS.md'
    original = git(root, 'cat-file', 'blob', tip + ':AGENTS.md', raw=True)
    if (not path.is_file() or path.is_symlink() or path.stat().st_nlink != 1
            or path.read_bytes() != original):
        raise ValueError('expected committed instructions')
    if register:
        record = root / '.git/bc-drain/checkout.json'
        if (marker(root, tip) != mode or os.path.lexists(record)
                or os.path.lexists(record.with_name('write-status.json'))):
            raise ValueError('reconcile local enrollment')
        data = dict(version=VERSION, project=tip, main=str(root), branch=branch, policy=mode)
        if mode == 'managed-v1':
            if not agreed:
                raise ValueError('reconcile managed copies first')
            data['copiesAgree'] = True
        if not dry_run:
            record.parent.mkdir(exist_ok=True)
            with record.open('x', encoding='utf-8') as stream:
                json.dump(data, stream)
        print('Would register checkout' if dry_run else 'Registered checkout')
        return
    if resolve(root)['decision'] != 'setup':
        raise ValueError('expected committed unmarked instructions')
    line = f'Sequence coordination: {mode}'
    if not dry_run:
        with path.open('ab') as stream:
            if original and not original.endswith(b'\n'):
                stream.write(b'\n')
            stream.write((line + '\n').encode())
    print(('Would append' if dry_run else 'Appending') + f' to AGENTS.md: {line}')


if __name__ == '__main__':
    project, = sys.argv[1:]
    print(json.dumps(resolve(Path(project))))
