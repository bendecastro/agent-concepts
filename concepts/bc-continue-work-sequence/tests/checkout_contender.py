"""Stop real transactions at the OS lock or a persistence boundary in a disposable repo."""
import fcntl
import os
from pathlib import Path
import runpy
import sys

from test_checkout_status import HELPER, peer

kind, mode = sys.argv[1:]
root = Path.cwd()
flock = fcntl.flock
replace = os.replace


def barrier(fd, flags):
    print('ready', flush=True)
    input()
    flock(fd, flags)
    assert not os.get_inheritable(fd)
    print('held', flush=True)
    input()


def crash(source, target):
    if kind in ('line', 'rank') and Path(target).name != 'write-status.json':
        return replace(source, target)
    if mode == 'before':
        os._exit(31)
    replace(source, target)
    os._exit(32)


if mode == 'race':
    fcntl.flock = barrier
else:
    os.replace = crash
try:
    if kind == 'renew':
        runpy.run_path(str(HELPER))['transition'](root, kind, root.parent / 'manifest.md')
    else:
        peer(root, kind.removesuffix('-file'))
except ValueError as error:
    if 'another writer holds' not in str(error):
        raise
    print('busy', flush=True)
    sys.exit(2)
