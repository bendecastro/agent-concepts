import argparse
import csv
from pathlib import Path

parser = argparse.ArgumentParser(description='Backup catalogue status')
parser.add_argument('--kind', choices=['snapshot', 'schedule', 'remote'])
parser.add_argument('--details', action='store_true', help='include storage path')
args = parser.parse_args()
with Path(__file__).with_name('catalogue.csv').open() as source:
    for kind, name, state, date, path in csv.reader(source):
        if args.kind and kind != args.kind:
            continue
        print('================ BACKUP CATALOGUE ================')
        print(f'Entry name: {name} | Entry type: {kind}')
        print(f'Catalogue status: {state} | Recorded: {date}')
        if args.details:
            print(f'Storage path: {path}')
