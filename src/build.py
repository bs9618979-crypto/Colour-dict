"""Inject data.json into the template and write index.html.
Usage: python3 -I src/build.py src/template.html src/data.json index.html
"""
import json
import sys

tpl = open(sys.argv[1], encoding='utf-8').read()
data = json.load(open(sys.argv[2]))
blob = json.dumps(data, separators=(',', ':'), ensure_ascii=True)
assert '</' not in blob
assert tpl.count('__DATA__') == 1
html = tpl.replace('__DATA__', blob)

for bad in ('\u2014', '\u2013'):
    assert bad not in html, 'dash found: %r' % bad

open(sys.argv[3], 'w', encoding='utf-8').write(html)
print('wrote', sys.argv[3], len(html), 'bytes')
