import json
import sys

formats = ['BMP', 'TIFF', 'XML', 'HTML', 'SVG', 'PNG', 'JPEG', 'JSON',
           'XLSX', 'TSV', 'CSV', 'PDF']
prefs = {'paper': 'A4'}

for line in sys.stdin:
    event = json.loads(line)
    if event['op'] == 'launch':
        prefs = event.get('prefs', prefs)
    exported = event.get('format') if event['op'] == 'export' else None
    print(json.dumps({'rows': formats, 'prefs': prefs,
                      'exported': exported if exported in formats else None}), flush=True)
