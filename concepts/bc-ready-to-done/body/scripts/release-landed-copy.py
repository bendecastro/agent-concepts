"""Check one idle builder copy, or remove it on a recorded terminal proof. Requires Git 2.39 or newer."""
import argparse
import hashlib
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import tempfile


def arguments():
    parser = argparse.ArgumentParser(
        description=__doc__, allow_abbrev=False,
        epilog='check: compare the builder and reviewed patch without staging. '
               'remove --terminal-recorded: recheck the recorded snapshot before deletion. '
               'Use check --help or remove --help for required inputs.')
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
    seen = set()
    for arg in sys.argv[1:]:
        flag = arg.partition('=')[0]
        if flag.startswith('--') and flag != '--protect':
            if flag in seen:
                parser.error(f'duplicate option: {flag}')
            seen.add(flag)
    return parser.parse_args()


def git(root, *args, index=None, data=b''):
    env = dict(os.environ, GIT_OPTIONAL_LOCKS='0', GIT_NO_REPLACE_OBJECTS='1')
    # Also inherited by the status subprocess of worktree remove.
    env.update(GIT_CONFIG_COUNT='3', GIT_CONFIG_KEY_0='status.showUntrackedFiles',
               GIT_CONFIG_VALUE_0='all', GIT_CONFIG_KEY_1='core.splitIndex',
               GIT_CONFIG_VALUE_1='false', GIT_CONFIG_KEY_2='core.fsmonitor',
               GIT_CONFIG_VALUE_2='false')
    if index:
        env['GIT_INDEX_FILE'] = str(index)
    result = subprocess.run(['git', *args], cwd=root, input=data, capture_output=True, env=env)
    # Inspection warnings can mean omitted refs or unreadable files. For apply,
    # require success and compare the resulting tree instead of parsing diagnostics.
    if result.returncode or (result.stderr and args[0] != 'apply'):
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
    require(not private, 'private worktree ref: ' + ', '.join(private.splitlines()))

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


def identity(a):
    t, b = a.target, a.builder
    require(t != b and t not in b.parents and b not in t.parents, 'overlapping checkouts')
    rows = registrations(t)
    common = git(t, 'rev-parse', '--path-format=absolute', '--git-common-dir')
    for root, name in ((t, a.target_branch), (b, a.branch)):
        ref = 'refs/heads/' + name
        require(not name.startswith(('-', 'refs/')), 'expected local checkout branch name')
        git(t, 'check-ref-format', ref)
        require(str(root) == git(root, 'rev-parse', '--show-toplevel') and
                common == git(root, 'rev-parse', '--path-format=absolute', '--git-common-dir'),
                f'wrong checkout root {root}')
        matches = [r for r in rows if r.get('worktree') == str(root) or r.get('branch') == ref]
        require(len(matches) == 1, f'missing or ambiguous checkout {root}')
        row = matches[0]
        require(row.get('worktree') == str(root) and row.get('branch') == ref and
                'prunable' not in row and git(root, 'symbolic-ref', '--no-recurse', 'HEAD') == ref,
                f'checkout branch mismatch: {ref}')
        direct(t, ref, row.get('HEAD'))
        if root == t:
            tip = row['HEAD']
        else:
            require(row is not rows[0] and 'locked' not in row, 'main or locked checkout')
            admin = Path(git(b, 'rev-parse', '--absolute-git-dir'))
            link = os.fsdecode((admin / 'gitdir').read_bytes()).removesuffix('\n')
            require(admin.parent == Path(common) / 'worktrees' and
                    (admin / link).resolve(strict=True) == b / '.git' and
                    not (b / '.git').is_symlink(), 'wrong linked checkout')
            idle(b, admin)
            expected = a.snapshot if a.mode == 'remove' else a.base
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


def release(a):
    # Ask outside the inherited repository/config context, even for malformed overrides.
    env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
    local = subprocess.run(['git', 'rev-parse', '--local-env-vars'], env=env,
                           text=True, capture_output=True)
    require(local.returncode == 0, 'cannot identify Git overrides')
    for key in local.stdout.splitlines() + ['GIT_NAMESPACE', 'GIT_CONFIG_GLOBAL', 'GIT_CONFIG_SYSTEM']:
        require(key not in os.environ, f'unset Git override {key}')
    version = re.match(r'git version (\d+)\.(\d+)', git(None, '--version'))
    require(version and tuple(map(int, version.groups())) >= (2, 39), 'Git 2.39 or newer required')
    for key in ('target', 'builder'):
        path = getattr(a, key).absolute()
        require(path.resolve() == path and path.is_dir(), f'missing or aliased checkout {path}')
        setattr(a, key, path)
    b = a.builder
    tip, common = identity(a)
    commits = [a.base, a.landed]
    if a.mode == 'remove':
        commits.append(a.snapshot)
    for oid in commits:
        require(len(oid) == len(tip) and re.fullmatch('[0-9a-f]+', oid), 'expected full commit ID')
        require(git(a.target, 'cat-file', '-t', oid) == 'commit', 'expected commit')
    git(a.target, 'merge-base', '--is-ancestor', a.landed, tip)
    paths = supported(b)
    if a.mode == 'check':
        require(not git(b, 'diff-index', '--cached', '--raw', 'HEAD'), 'staged or unresolved changes')
    actual = compare_trees(a, common)
    if a.mode == 'remove':
        remove(a, actual, tip, common, paths)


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
    print(f'builder-tree={actual} packet-tree={expected} ignored={len(ignored)}')
    for name in a.protect:
        path = Path(name)
        require(path.parts and not path.is_absolute() and '..' not in path.parts,
                f'unsafe protection path: {name!r}')
        for entry in ignored:
            if Path(entry).is_relative_to(path) or (b / entry).resolve().is_relative_to((b / path).resolve()):
                raise ValueError(f'protected ignored output: {entry!r}')
    require(actual == expected, 'tree mismatch')
    return actual


def remove(a, actual, tip, common, paths):
    b = a.builder
    print(f'snapshot={a.snapshot}')
    require(actual == a.builder_tree == a.packet_tree, 'recorded tree mismatch')
    header = git(b, 'cat-file', 'commit', a.snapshot).split('\n\n', 1)[0].splitlines()
    require([line for line in header if line.startswith('parent ')] == ['parent ' + a.base],
            'snapshot parent mismatch')
    require(header[0] == 'tree ' + actual, 'snapshot tree mismatch')
    require(not git(b, 'status', '--porcelain', '-z', '-uall'), 'dirty snapshot')
    require(identity(a) == (tip, common), 'target changed')
    ref = 'refs/heads/' + a.branch
    a.attempted = True
    try:
        git(a.target, 'worktree', 'remove', str(b))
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


if __name__ == '__main__':
    args = arguments()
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
