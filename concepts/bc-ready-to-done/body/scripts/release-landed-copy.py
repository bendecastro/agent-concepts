"""Check or remove landed copies, one or a list. Requires Git 2.39 or newer."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import time

# Agent choices, unproven: 5 s between removals, wait while 20% or more of recent
# time was lost to the disk, give up on one removal after 5 minutes.
PRESSURE = Path('/proc/pressure/io')
PAUSE, PRESSURE_LIMIT, LONGEST_WAIT = 5, 20, 300

BATCH_HELP = '''\
Preview a list of copies, or act on a list you previewed. Without an action
flag nothing changes: every row is explained and the list gets a digest. The
digest only names that exact list. It does not authorize anything.

Standard input is one JSON array with one object per copy. Nothing is saved.
  every row      run (the run that made the copy, from its own record),
                 path (absolute)
  to keep it     keep (the reason), and no other field
  otherwise      role ("builder" or "clean"), branch, tip (full ID), landed
                 (full ID of its landing), terminal (true or false)
  role clean     owned (true when the record says this run made the copy).
                 Any other committed copy. Never use it for a builder.
  role builder   base, patch, sha256, protect (list of copy-relative paths,
                 [] for none), and one of these two:
                   uninterrupted: true   landed in this run, which never
                     stopped; no snapshot was tried. tip is the base.
                   builder_tree, packet_tree   the full recorded snapshot.
                     tip is the snapshot. ignored (a count) is optional.
A missing proof field keeps the copy. Any other mistake refuses the input.'''

BATCH_NOTES = '''\
terminal, owned, uninterrupted, the role, the source run, and that nobody is
using a copy are your word. So are, with --project, the owner's presence and
consent to this exact list. Git cannot show them and this command does not
check them.

Order: preview; --take-snapshots if the phase is snapshot; record every
record= line yourself; preview again with those records; --remove.
Each record= line is the row to supply next time.

Removals are paced for the disk: a pause between copies, and a wait while disk
pressure is high. Exit status is 0 when the list was handled, keeps included,
and nonzero after refused input, a stale digest or a stop part way.'''


def arguments():
    parser = argparse.ArgumentParser(
        description=__doc__, allow_abbrev=False,
        epilog='check: compare the builder and reviewed patch without staging. '
               'remove --terminal-recorded: recheck the recorded snapshot before deletion. '
               'batch: preview, snapshot or remove a list of copies. '
               'Use check --help, remove --help or batch --help for required inputs.')
    modes = parser.add_subparsers(dest='mode', required=True)
    for mode in ('check', 'remove'):
        p = modes.add_parser(mode, allow_abbrev=False)
        for name in ('target', 'builder', 'patch'):
            p.add_argument('--' + name, type=Path, required=True)
        for name in ('target-branch', 'branch', 'base', 'landed', 'sha256'):
            p.add_argument('--' + name, required=True)
        protection = p.add_mutually_exclusive_group(required=True)
        protection.add_argument('--protect', action='append', default=[], metavar='RELATIVE_PATH')
        protection.add_argument('--no-protected-output', action='store_true')
        if mode == 'remove':
            for name in ('snapshot', 'builder-tree', 'packet-tree'):
                p.add_argument('--' + name, required=True)
            p.add_argument('--terminal-recorded', action='store_true', required=True)
    p = modes.add_parser('batch', allow_abbrev=False, description=BATCH_HELP, epilog=BATCH_NOTES,
                         formatter_class=argparse.RawDescriptionHelpFormatter)
    for name in ('target', 'drain-root'):
        p.add_argument('--' + name, type=Path, required=True)
    for name in ('target-branch', 'run-id'):
        p.add_argument('--' + name, required=True)
    p.add_argument('--project', action='store_true',
                   help='accept rows from earlier runs, name unlisted copies, take no snapshots; '
                        'only with the owner present and consenting, which is not checked')
    action = p.add_mutually_exclusive_group()
    action.add_argument('--take-snapshots', metavar='DIGEST', help='commit each listed builder; remove nothing')
    action.add_argument('--remove', metavar='DIGEST', help='remove each listed copy, then its branch')
    seen = set()
    for arg in sys.argv[1:]:
        flag = arg.partition('=')[0]
        if flag.startswith('--') and flag != '--protect':
            if flag in seen:
                parser.error(f'duplicate option: {flag}')
            seen.add(flag)
    args = parser.parse_args()
    if args.mode == 'batch' and args.project and args.take_snapshots is not None:
        parser.error('--project takes no snapshots')
    return args


def git(root, *args, index=None, data=b'', prefix=()):
    env = dict(os.environ, GIT_OPTIONAL_LOCKS='0', GIT_NO_REPLACE_OBJECTS='1')
    # Also inherited by the status subprocess of worktree remove.
    env.update(GIT_CONFIG_COUNT='3', GIT_CONFIG_KEY_0='status.showUntrackedFiles',
               GIT_CONFIG_VALUE_0='all', GIT_CONFIG_KEY_1='core.splitIndex',
               GIT_CONFIG_VALUE_1='false', GIT_CONFIG_KEY_2='core.fsmonitor',
               GIT_CONFIG_VALUE_2='false')
    if index:
        env['GIT_INDEX_FILE'] = str(index)
    result = subprocess.run([*prefix, 'git', *args], cwd=root, input=data, capture_output=True, env=env)
    # Inspection warnings can mean omitted refs or unreadable files. For apply,
    # require success and compare the resulting tree instead of parsing diagnostics.
    # A commit's remaining hooks may also write there; the snapshot is verified afterwards.
    if result.returncode or (result.stderr and args[0] not in ('apply', 'commit')):
        if args[0] == 'merge-base' and result.returncode == 1:
            raise ValueError('landing not an ancestor of target')
        raise ValueError(f'git {args[0]}: {os.fsdecode(result.stderr) or result.returncode}')
    return os.fsdecode(result.stdout).removesuffix('\n')


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def registrations(target):
    rows = git(target, 'worktree', 'list', '--porcelain', '-z')
    require(rows.endswith('\0\0'), 'incomplete checkout list')
    records = [dict(field.partition(' ')[::2] for field in row.split('\0'))
               for row in rows[:-2].split('\0\0')]
    require(all('worktree' in row for row in records), 'malformed checkout list')
    return records


def direct(root, ref, tip):
    value = git(root, 'for-each-ref', '--format=%(refname) %(objectname) %(symref)', ref)
    require(value == f'{ref} {tip} ', f'checkout ref {ref} missing, symbolic or changed')


def unreserved(common, branch):
    # Detached rebase and bisect checkouts can still own the branch.
    worktrees = common / 'worktrees'
    admins = [common]
    if worktrees.exists():
        admins.extend(worktrees.iterdir())
    for admin in admins:
        for marker in ('rebase-merge/head-name', 'rebase-apply/head-name',
                       'rebase-merge/update-refs', 'BISECT_START'):
            try:
                refs = (admin / marker).read_bytes().splitlines()
            except FileNotFoundError:
                continue
            require(os.fsencode('refs/heads/' + branch) not in refs and os.fsencode(branch) not in refs,
                    f'branch reserved by {admin / marker}')


def idle(builder, admin):
    names = set(os.listdir(admin))
    # Reftable (Git 2.45+) stores root refs outside loose files. Ask Git for
    # those too, without enumerating shared branches, tags or remotes.
    # A hand-made root ref Git does not list is invisible in a reftable store.
    if (admin / 'reftable').exists():
        roots = git(builder, 'for-each-ref', '--include-root-refs', '--exclude=refs/',
                    '--format=%(refname)')
        names.update(roots.splitlines())
    private = git(builder, 'for-each-ref', '--format=%(refname)',
                  'refs/bisect/', 'refs/rewritten/', 'refs/worktree/')
    require(not private, 'private worktree ref: ' + ', '.join(private.split('\n')))

    # Git refs.c:is_root_ref_syntax reserves uppercase, hyphen and underscore.
    # Other tools' caches and fsmonitor sockets are not operation markers.
    operations = {'rebase-merge', 'rebase-apply', 'sequencer', 'MERGE_HEAD', 'MERGE_MSG',
                  'MERGE_MODE', 'SQUASH_MSG', 'CHERRY_PICK_HEAD', 'REVERT_HEAD'}
    pending = {n for n in names if n in operations or n.startswith(('BISECT_', 'NOTES_MERGE_'))}
    locks = {n for n in names if n.endswith('.lock')}
    if 'MERGE_RR' in names and (admin / 'MERGE_RR').lstat().st_size:
        pending.add('MERGE_RR')
    if 'MERGE_AUTOSTASH' in names:
        raise ValueError('saved work: MERGE_AUTOSTASH')
    require(not locks, 'Git lock: ' + ', '.join(sorted(locks)))
    require(not pending, 'unfinished operation: ' + ', '.join(sorted(pending)))

    # With no operation left, Git may retain the commit replayed by rebase
    # and ort's generated conflict tree. Neither records a pending resolution.
    known = {'HEAD', 'ORIG_HEAD', 'FETCH_HEAD', 'COMMIT_EDITMSG', 'MERGE_RR'}
    for ref, kind in (('REBASE_HEAD', 'commit'), ('AUTO_MERGE', 'tree')):
        if ref in names:
            require(git(builder, 'cat-file', '-t', ref) == kind, f'unexpected object: {ref}')
            known.add(ref)
    # Git 2.56.1: keep possible refs, editor drafts and interrupted commands.
    # A later Git's new lowercase name for saved work would slip through until reviewed.
    saved = {'addp-hunk-edit.diff', 'history-split.index', 'rebased-patches', 'modules'}
    prefixes = ('index.stash.', 'ref_migration.', 'fast_import_crash_', '.gitsendemail.')
    unknown = {n for n in names - known
               if re.match('[A-Z_-]', n) or n in saved or n.startswith(prefixes)}
    require(not unknown, 'unknown Git state: ' + ', '.join(sorted(unknown)))


def common_folder(root):
    return git(root, 'rev-parse', '--path-format=absolute', '--git-common-dir')


def checkout(t, root, name, rows, common):
    ref = 'refs/heads/' + name
    require(not name.startswith(('-', 'refs/')), 'expected local checkout branch name')
    git(t, 'check-ref-format', ref)
    require(str(root) == git(root, 'rev-parse', '--show-toplevel') and common == common_folder(root),
            f'wrong checkout root {root}')
    matches = [r for r in rows if r.get('worktree') == str(root) or r.get('branch') == ref]
    require(len(matches) == 1, f'missing or ambiguous checkout {root}')
    row = matches[0]
    require(row.get('worktree') == str(root) and row.get('branch') == ref and
            'prunable' not in row and git(root, 'symbolic-ref', '--no-recurse', 'HEAD') == ref,
            f'checkout branch mismatch: {ref}')
    direct(t, ref, row.get('HEAD'))
    return row


def identity(a):
    t, b = a.target, a.builder
    require(t != b and t not in b.parents and b not in t.parents, 'overlapping checkouts')
    rows = registrations(t)
    common = common_folder(t)
    tip = checkout(t, t, a.target_branch, rows, common)['HEAD']
    row = checkout(t, b, a.branch, rows, common)
    require(row is not rows[0] and 'locked' not in row, 'main or locked checkout')
    admin = Path(git(b, 'rev-parse', '--absolute-git-dir'))
    link = os.fsdecode((admin / 'gitdir').read_bytes()).removesuffix('\n')
    require(admin.parent == Path(common) / 'worktrees' and
            (admin / link).resolve(strict=True) == b / '.git' and
            not (b / '.git').is_symlink(), 'wrong linked checkout')
    idle(b, admin)
    expected = a.base if a.mode == 'check' else a.snapshot
    require(row['HEAD'] == expected, 'builder checkout tip differs from recorded tip')
    unreserved(Path(common), a.branch)
    return tip, Path(common)


def supported(b):
    sparse = git(b, 'config', '--bool', '--default=false', '--get', 'core.sparseCheckout')
    require(sparse == 'false', 'unsupported sparse checkout')
    for entry in git(b, 'ls-files', '-v', '--stage', '-z').split('\0')[:-1]:
        require(entry.startswith(('H 100', 'H 120000')), 'unsupported index flags or gitlink')

    def fail(error):
        raise error

    paths = set()
    for folder, dirs, names in os.walk(b, onerror=fail):
        root = Path(folder)
        paths.update(root / name for name in dirs + names)
        if root == b:
            names.remove('.git')
        require('.git' not in dirs + names and not ('HEAD' in names and 'objects' in dirs),
                f'unsupported nested repository: {root}')
        for name in names:
            mode = (root / name).lstat().st_mode
            require(stat.S_ISREG(mode) or stat.S_ISLNK(mode), f'unsupported file: {name!r}')
    return paths


def faithful(b, index):
    # A clean filter or core.filemode=false can conceal different working bytes or modes.
    for entry in git(b, 'ls-files', '--stage', '-z', index=index).split('\0')[:-1]:
        info, name = entry.split('\t', 1)
        mode, oid, _ = info.split()
        path = b / name
        if path.is_symlink():
            require(mode == '120000', 'unsupported link conversion')
            continue
        st = path.stat()
        require(mode == ('100755' if st.st_mode & stat.S_IXUSR else '100644'),
                f'unsupported mode conversion: {name!r}')
        digest = hashlib.new('sha1' if len(oid) == 40 else 'sha256')
        digest.update(f'blob {st.st_size}\0'.encode())
        with path.open('rb') as stream:
            while chunk := stream.read(1024 * 1024):
                digest.update(chunk)
        require(digest.hexdigest() == oid, f'unsupported content conversion: {name!r}')


def environment():
    # Ask outside the inherited repository/config context, even for malformed overrides.
    env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
    local = subprocess.run(['git', 'rev-parse', '--local-env-vars'], env=env,
                           text=True, capture_output=True)
    require(local.returncode == 0, 'cannot identify Git overrides')
    for key in local.stdout.splitlines() + ['GIT_NAMESPACE', 'GIT_CONFIG_GLOBAL', 'GIT_CONFIG_SYSTEM']:
        require(key not in os.environ, f'unset Git override {key}')
    version = re.match(r'git version (\d+)\.(\d+)', git(None, '--version'))
    require(version and tuple(map(int, version.groups())) >= (2, 39), 'Git 2.39 or newer required')


def full_id(oid, tip):
    return len(oid) == len(tip) and re.fullmatch('[0-9a-f]+', oid)


def unstaged(b):
    require(not git(b, 'diff-index', '--cached', '--raw', 'HEAD'), 'staged or unresolved changes')


def verify(a):
    """Prove one copy. Changes no checkout, index, ref or registration."""
    for key in ('target', 'builder'):
        path = getattr(a, key).absolute()
        require(path.resolve() == path and path.is_dir(), f'missing or aliased checkout {path}')
        setattr(a, key, path)
    b = a.builder
    tip, common = identity(a)
    commits = [a.landed, a.snapshot if a.mode == 'clean' else a.base]
    if a.mode == 'remove':
        commits.append(a.snapshot)
    for oid in commits:
        require(full_id(oid, tip), 'expected full commit ID')
        require(git(a.target, 'cat-file', '-t', oid) == 'commit', 'expected commit')
    git(a.target, 'merge-base', '--is-ancestor', a.landed, tip)
    paths = supported(b)
    if a.mode == 'clean':
        a.proof = landed_commits(a, tip)
        return tip, common, paths
    if a.mode == 'check':
        unstaged(b)
    a.proof = compare_trees(a, common)
    if a.mode == 'remove':
        recorded(a, a.proof)
    return tip, common, paths


def release(a):
    environment()
    tip, common, paths = verify(a)
    if a.mode == 'remove':
        remove(a, tip, common, paths)


def landed_commits(a, tip):
    b = a.builder
    # Git removes ignored files without asking, so they keep the copy too.
    require(not git(b, 'status', '--porcelain', '-z', '-uall', '--ignored'),
            'dirty, staged, untracked or ignored files')
    faithful(b, None)
    missing = git(a.target, 'rev-list', f'{tip}..{a.snapshot}').splitlines()
    if not missing:
        return 'ancestor of target'
    cherry = git(a.target, 'cherry', tip, a.snapshot).splitlines()
    # cherry leaves merges out, so every commit must be accounted for.
    require(len(cherry) == len(missing) and all(line.startswith('- ') for line in cherry),
            'commits not proved on target')
    return 'every commit patch-equivalent on target'


def compare_trees(a, common):
    b = a.builder
    packet_path = a.patch.resolve(strict=True)
    roots = (b, a.target, common)
    require(packet_path.is_file() and not any(path.is_relative_to(root) for root in roots
                                              for path in (a.patch.absolute(), packet_path)),
            'need external patch file')
    temp = Path(tempfile.gettempdir()).resolve()
    require(not any(temp.is_relative_to(root) for root in roots),
            'temporary directory inside checkout')
    patch = packet_path.read_bytes()
    digest = hashlib.sha256(patch).hexdigest()
    print(f'base={a.base} landed={a.landed} sha256={digest}')
    require(digest == a.sha256, 'patch hash mismatch')
    with tempfile.TemporaryDirectory() as tmp:
        live, packet = Path(tmp) / 'live', Path(tmp) / 'packet'
        git(b, 'read-tree', 'HEAD', index=live)
        git(b, 'add', '-A', index=live)
        faithful(b, live)
        actual = git(b, 'write-tree', index=live)
        git(b, 'read-tree', a.base, index=packet)
        git(b, 'apply', '--cached', '--whitespace=nowarn', index=packet, data=patch)
        expected = git(b, 'write-tree', index=packet)
    ignored = git(b, 'ls-files', '-z', '--others', '--ignored', '--exclude-standard').split('\0')[:-1]
    a.ignored = len(ignored)
    print(f'builder-tree={actual} packet-tree={expected} ignored={a.ignored}')
    for name in a.protect:
        path = Path(name)
        require(path.parts and not path.is_absolute() and '..' not in path.parts,
                f'unsafe protection path: {name!r}')
        for entry in ignored:
            if Path(entry).is_relative_to(path) or (b / entry).resolve().is_relative_to((b / path).resolve()):
                raise ValueError(f'protected ignored output: {entry!r}')
    require(actual == expected, 'tree mismatch')
    return actual


def recorded(a, actual):
    b = a.builder
    print(f'snapshot={a.snapshot}')
    require(actual == a.builder_tree == a.packet_tree, 'recorded tree mismatch')
    header = git(b, 'cat-file', 'commit', a.snapshot).split('\n\n', 1)[0].split('\n')
    require([line for line in header if line.startswith('parent ')] == ['parent ' + a.base],
            'snapshot parent mismatch')
    require(header[0] == 'tree ' + actual, 'snapshot tree mismatch')
    require(not git(b, 'status', '--porcelain', '-z', '-uall'), 'dirty snapshot')


def remove(a, tip, common, paths, prefix=()):
    b = a.builder
    require(identity(a) == (tip, common), 'target changed')
    ref = 'refs/heads/' + a.branch
    a.attempted = True
    try:
        git(a.target, 'worktree', 'remove', str(b), prefix=prefix)
        rows = registrations(a.target)
        require(not os.path.lexists(b) and all(r.get('worktree') != str(b) for r in rows),
                'builder path or registration remains')
    except (OSError, ValueError, RuntimeError):
        state = 'removed'
        if os.path.lexists(b):
            state = 'intact' if all(map(os.path.lexists, paths)) else 'partial'
        try:
            registered = any(r.get('worktree') == str(b) for r in registrations(a.target))
            registration = 'present' if registered else 'absent'
        except (OSError, ValueError, RuntimeError):
            registration = 'unknown'
        print(f'worktree={state} registration={registration}', flush=True)
        raise
    print('worktree=removed', flush=True)
    require(all(r.get('branch') != ref for r in rows), 'branch checked out elsewhere')
    unreserved(common, a.branch)
    direct(a.target, ref, a.snapshot)
    git(a.target, 'update-ref', '--no-deref', '-d', ref, a.snapshot)
    require(not git(a.target, 'for-each-ref', '--format=%(refname)', ref), 'branch still exists')
    print('branch=deleted')


REQUIRED = dict(run=str, path=str, role=str, branch=str, tip=str, landed=str, terminal=bool)
PROOF = dict(clean=dict(owned=bool),
             builder=dict(base=str, patch=str, sha256=str, protect=list, uninterrupted=bool,
                          builder_tree=str, packet_tree=str, ignored=int))


def unique(pairs):
    # json keeps the last of two equal keys without a word.
    require(len(dict(pairs)) == len(pairs), 'duplicate field in a row')
    return dict(pairs)


def read_rows(a, tip):
    """Refuse the whole input unless every row is well formed and no two conflict."""
    rows = json.loads(sys.stdin.buffer.read(), object_pairs_hook=unique)
    require(type(rows) is list and all(type(row) is dict for row in rows), 'expected a list of rows')
    for number, row in enumerate(rows, 1):
        if 'keep' in row:
            required = allowed = dict(run=str, path=str, keep=str)
        else:
            require(row.get('role') in ('builder', 'clean'), f'row {number}: role must be builder or clean')
            required, allowed = REQUIRED, {**REQUIRED, **PROOF[row['role']]}
        require(required.keys() <= row.keys() <= allowed.keys(),
                f'row {number}: missing or unexpected fields: {sorted(row.keys() ^ required.keys())}')
        for key, value in row.items():
            require(type(value) is allowed[key] and value != '', f'row {number}: bad value for {key}')
        require(all(type(name) is str for name in row.get('protect', [])), f'row {number}: bad value for protect')
        for key in ('tip', 'landed', 'base', 'builder_tree', 'packet_tree'):
            require(key not in row or full_id(row[key], tip), f'row {number}: expected full ID for {key}')
        require(not row.get('uninterrupted') or not {'builder_tree', 'packet_tree'} & row.keys(),
                f'row {number}: a recorded snapshot contradicts uninterrupted')
        require(a.project or row['run'] == a.run_id, f'row {number}: belongs to another run')
        path = Path(row['path'])
        require(path.is_absolute() and str(path.resolve()) == row['path'],
                f'row {number}: path not absolute or aliased')
        require(Path(row.get('patch', path)).is_absolute(), f'row {number}: patch path not absolute')
    for key in ('path', 'branch'):
        values = [row[key] for row in rows if key in row]
        require(len(set(values)) == len(values), f'two rows for one {key}')
    places = {Path(row['path']) for row in rows} | {a.target}
    require(len(places) == len(rows) + 1 and not any(places & set(path.parents) for path in places),
            'overlapping checkouts')
    return rows


def survey(target):
    return (registrations(target),
            # splitlines() would also split a name at characters Git allows in it, such as U+2028.
            git(target, 'for-each-ref', '--format=%(refname) %(objectname) %(symref)').split('\n'))


def remains(row, found):
    """What exists of one copy: its path, its registration and its branch."""
    records, refs = found
    record = next((r for r in records if r['worktree'] == row['path']), None)
    parts = dict(path='present' if os.path.lexists(row['path']) else 'absent',
                 registration='present' if record else 'absent')
    if 'branch' in row:
        tips = [ref.split(' ')[1] for ref in refs if ref.split(' ')[0] == 'refs/heads/' + row['branch']]
        parts['branch-tip'] = tips[0] if tips else 'absent'
    return parts


def show(**fields):
    # JSON strings keep a newline in a name or reason from forging a result line.
    plain = {'path', 'registration', 'branch-tip', 'action', 'role', 'tip', 'target'}
    print(' '.join(f'{key}={value if key in plain else json.dumps(value)}' for key, value in fields.items()))


def examine(a, row, tip, found):
    """Return the action for one row, its proof or keep reason, and what verify() needs to act."""
    if 'keep' in row:
        return 'keep', row['keep'], None
    path = Path(row['path'])
    parts = remains(row, found)
    if 'absent' in (parts['path'], parts['registration']):
        return 'keep', 'path or registration missing; what is left stays', None
    if not row['terminal']:
        return 'keep', 'not terminal', None
    if not path.is_relative_to(a.drain_root):
        return 'keep', 'outside the drain root', None
    copy = argparse.Namespace(target=a.target, target_branch=a.target_branch, builder=path,
                              branch=row['branch'], landed=row['landed'], snapshot=row['tip'],
                              attempted=False)
    action = 'remove'
    if row['role'] == 'clean':
        if not row.get('owned'):
            return 'keep', 'no recorded ownership', None
        copy.mode = 'clean'
    else:
        needed = ['base', 'patch', 'sha256', 'protect']
        copy.mode = 'remove'
        if not {'builder_tree', 'packet_tree'} & row.keys():
            if a.project or not row.get('uninterrupted'):
                return 'keep', 'builder without a full release record', None
            copy.mode, action = 'check', 'snapshot'
        else:
            needed += ['builder_tree', 'packet_tree']
        missing = [key for key in needed if key not in row]
        if missing:
            return 'keep', 'missing proof: ' + ', '.join(missing), None
        if action == 'snapshot' and row['tip'] != row['base']:
            return 'keep', 'tip is not the base: a snapshot nobody recorded', None
        vars(copy).update({key: row[key] for key in needed}, patch=Path(row['patch']))
    try:
        proved = verify(copy)
        require(proved[0] == tip, 'target changed')
    except (OSError, ValueError, RuntimeError) as error:
        return 'keep', str(error), None
    return action, copy.proof, (copy, proved)


def disk_pressure():
    try:
        match = re.search(rb'^full avg10=(\d+(?:\.\d+)?) ', PRESSURE.read_bytes(), re.MULTILINE)
    except OSError:
        return None
    return match and float(match[1])


def pace(first, told):
    """Wait for the disk before one removal. Nothing is removed while pressure stays high."""
    if not first:
        time.sleep(PAUSE)
    waited = 0
    while (reading := disk_pressure()) is not None:
        print(f'disk-pressure={reading:.2f}')
        if reading < PRESSURE_LIMIT:
            return
        require(waited < LONGEST_WAIT, f'disk pressure still {reading:.2f} after {waited} s')
        time.sleep(PAUSE)
        waited += PAUSE
    if 'pressure' not in told:
        print('disk-pressure=not-checked')
        told.add('pressure')


def take_snapshot(row, copy, proved):
    b = copy.builder
    require(identity(copy) == proved[:2], 'target changed')
    unstaged(b)
    git(b, 'add', '-A')
    git(b, 'commit', '--no-verify', '-m', f'Snapshot of the copy landed as {copy.landed}')
    # Prove the commit with the same checks its removal will use.
    copy.snapshot = git(b, 'rev-parse', 'HEAD')
    copy.mode, copy.builder_tree, copy.packet_tree = 'remove', copy.proof, copy.proof
    verify(copy)
    record = {key: value for key, value in row.items() if key != 'uninterrupted'}
    record.update(tip=copy.snapshot, builder_tree=copy.builder_tree, packet_tree=copy.packet_tree,
                  ignored=copy.ignored)
    print('record=' + json.dumps(record))


def stop_monitor(b):
    try:
        git(b, 'fsmonitor--daemon', 'status')
    except ValueError:
        return  # not running, or this Git has none
    git(b, 'fsmonitor--daemon', 'stop')


def act(a, todo, tip):
    """Work through the listed copies in order and stop at the first surprise."""
    done, told, prefix = [], set(), ()
    if a.remove is not None and todo:
        if shutil.which('ionice'):
            prefix = ('ionice', '-c', '3')
        else:
            print('ionice=missing, removals run at normal disk priority')
    for position, (row, action, proof) in enumerate(todo):
        try:
            if action == 'remove':
                pace(not done, told)
            show(acting=row['path'], branch=row['branch'])
            found = survey(a.target)
            for earlier, left in done:
                require(remains(earlier, found) == left, 'a copy handled earlier in this batch changed')
            now, reason, ready = examine(a, row, tip, found)
            require(now != 'keep', reason)
            require(reason == proof, 'proof changed since the preview')
            copy, proved = ready
            if action == 'snapshot':
                take_snapshot(row, copy, proved)
            else:
                stop_monitor(copy.builder)
                show(tip=row['tip'], target=tip, proof=proof)
                remove(copy, *proved, prefix=prefix)
            left = remains(row, survey(a.target))
            show(**left)
            done.append((row, left))
        except (OSError, ValueError, RuntimeError) as error:
            show(stopped=row['path'], reason=str(error))
            for other, *_ in todo[position:]:
                try:
                    left = remains(other, survey(a.target))
                except (OSError, ValueError, RuntimeError):
                    left = dict(registration='unknown')
                show(remaining=other['path'], **left)
            raise


def batch(a):
    sys.stdout.reconfigure(line_buffering=True)  # each result is out before the next step or wait
    environment()
    for key in ('target', 'drain_root'):
        path = getattr(a, key).absolute()
        require(path.resolve() == path, f'aliased path {path}')
        setattr(a, key, path)
    require(a.run_id, 'empty run ID')
    found = survey(a.target)
    records, _ = found
    common = common_folder(a.target)
    tip = checkout(a.target, a.target, a.target_branch, records, common)['HEAD']
    # Git leaves a checkout whose private folder it cannot read out of the list.
    admins = Path(common) / 'worktrees'
    folders = sum(path.is_dir() for path in admins.iterdir()) if admins.exists() else 0
    require(len(records) == folders + 1, 'incomplete checkout list')
    rows = read_rows(a, tip)

    plan = []
    for row in rows:
        show(copy=row['path'], run=row['run'], **remains(row, found))
        if 'branch' in row:
            show(role=row['role'], branch=row['branch'])
        action, reason, _ = examine(a, row, tip, found)
        if action == 'keep':
            show(action=action, reason=reason)
        else:
            show(action=action, tip=row['tip'], target=tip, proof=reason)
        plan.append((row, action, reason))
    listed = {row['path'] for row in rows} | {str(a.target)}
    unlisted = [r for r in records if r['worktree'] not in listed and
                Path(r['worktree']).is_relative_to(a.drain_root)]
    print(f'unlisted={len(unlisted)}')
    if a.project:
        for record in unlisted:
            show(copy=record['worktree'], branch=record.get('branch', 'none'), action='keep',
                 reason='no row supplied')
    require(survey(a.target) == found, 'repository changed during the preview')

    phase = 'snapshot' if any(action == 'snapshot' for _, action, _ in plan) else 'removal'
    facts = [phase, a.project, a.run_id, str(a.target), a.target_branch, tip, str(a.drain_root), found, plan]
    digest = hashlib.sha256(json.dumps(facts, sort_keys=True).encode()).hexdigest()
    print(f'phase={phase}\ndigest={digest}')
    given = a.take_snapshots if a.take_snapshots is not None else a.remove
    if given is None:
        print('The digest names this list. It authorizes nothing.')
        return
    require(given == digest, 'stale digest: the list or the repository changed, preview again')
    require(phase == ('removal' if a.remove is not None else 'snapshot'), f'wrong action for phase {phase}')
    wanted = 'remove' if phase == 'removal' else 'snapshot'
    act(a, [step for step in plan if step[1] == wanted], tip)


def main():
    args = arguments()
    if args.mode == 'batch':
        try:
            batch(args)
        except (OSError, ValueError, RuntimeError) as error:
            raise SystemExit(f'batch stopped: {json.dumps(str(error))}')
        return
    print(f'builder={args.builder} branch={args.branch}')
    args.attempted = False
    try:
        release(args)
    except (OSError, ValueError, RuntimeError) as error:
        if args.mode == 'remove':
            if not args.attempted:
                print('worktree=not-attempted')
            print('branch=not-deleted')
        raise SystemExit(f'keep: {error}')


if __name__ == '__main__':
    main()
