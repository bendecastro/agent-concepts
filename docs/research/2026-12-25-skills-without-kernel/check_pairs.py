"""Check this snapshot against its Git tree, not today's skill folders."""

import re
import subprocess
from collections import Counter
from pathlib import Path

root = Path(__file__).resolve().parent


def lines(name):
    return (root / name).read_text(encoding='utf-8').splitlines()


def check(label, expected, actual):
    wanted, got = Counter(expected), Counter(actual)
    if wanted != got:
        raise SystemExit(f'{label}: missing {dict(wanted - got)}, unexpected {dict(got - wanted)}')
    print(f'{len(wanted)} {label}')


skills = lines('skills.txt')
source = lines('clauses.md')
commit = re.search(r'`([a-f0-9]{40})`', source[2])[1]
clauses = [line.split()[1] for line in source if line.startswith('| K')]
check('clauses', [f'K{i:03}' for i in range(1, 148)], clauses)
tree = subprocess.check_output(
    ['git', 'ls-tree', '-r', '--full-tree', '--name-only', commit, 'concepts'],
    cwd=root, text=True
).splitlines()
bodies = [p for p in tree if re.match(r'concepts/[^/]+/body/SKILL.md$', p)]
check('skills', [p.split('/')[1] for p in bodies], skills)
folders = tuple(f"concepts/{s}/body/" for s in skills)
files = [f"{p.split('/')[1]}\t{p}" for p in tree if p.startswith(folders)]
check('files', files, lines('files.tsv')[1:])

pairs = []
for row in lines('pairs.tsv')[1:]:
    skill, ids, verdict, reason = row.split('\t')
    if not verdict or not reason:
        raise SystemExit(f'incomplete row: {row}')
    for part in ids.split(','):
        first, last = re.fullmatch(r'K(\d{3})(?:-K(\d{3}))?', part).groups()
        if last and last < first:
            raise SystemExit(f"reversed range: {part}")
        for i in range(int(first), int(last or first) + 1):
            pairs.append((skill, f'K{i:03}'))
check('pairs', [(s, c) for s in skills for c in clauses], pairs)
