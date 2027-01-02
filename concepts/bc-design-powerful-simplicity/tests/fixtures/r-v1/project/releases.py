import argparse
import json

parser = argparse.ArgumentParser(description='Harbor production releases')
parser.add_argument('--detail', action='store_true', help='include probe and rollout notes')
parser.add_argument('--json', action='store_true', help='export full snapshot')
args = parser.parse_args()
rows = [
    dict(service='catalog', target=182, live=182, result='ok', age_min=3, note='All regions ready'),
    dict(service='checkout', target=97, live=96, result='failed', age_min=2, note='Image pull denied before rollout'),
    dict(service='labels', target=61, live=61, result='ok', age_min=84, note='Probe offline'),
    dict(service='search', target=314, live=313, result='rolled back', age_min=1, note='Latency alarm after rollout'),
    dict(service='returns', target=48, live=48, result='ok', age_min=6, note='Canary passed'),
]
if args.json:
    print(json.dumps(rows))
else:
    print('HARBOR / production')
    for r in rows:
        print('{service}: v{target} / {result}'.format(**r))
        if args.detail:
            print('  serving v{live} at last probe ({age_min}m ago) | {note}'.format(**r))
