# -*- coding: utf-8 -*-
"""Remove the «ملفات للطبع» section: anchors to files.html, its card, and the page itself."""
import re, glob, json, os, collections

LOG = collections.Counter()
A = re.compile(r'<a\b[^>]*href="files\.html"[^>]*>.*?</a>', re.S)
LEFT = []
for f in sorted(glob.glob('*.html')):
    s = open(f, encoding='utf-8').read()
    if 'files.html' not in s:
        continue
    out, last, n = [], 0, 0
    for m in A.finditer(s):
        blk = m.group(0)
        kind = 'card' if 'class="card' in blk[:80] else 'nav'
        LOG[kind] += 1
        out.append(s[last:m.start()])
        last = m.end()
        n += 1
    if n:
        out.append(s[last:])
        s2 = ''.join(out)
        open(f, 'w', encoding='utf-8').write(s2)
        LOG['pages'] += 1
    if 'files.html' in s2:
        LEFT.append(f)

print(json.dumps(LOG, indent=1))
print('pages still referencing files.html:', len(LEFT), LEFT[:5])

# i18n / search index cleanup
for f in glob.glob('*.js') + glob.glob('*.json') + glob.glob('assets/*.js') + glob.glob('js/*.js'):
    try:
        t = open(f, encoding='utf-8').read()
    except Exception:
        continue
    if 'nav_files' in t or 'files.html' in t:
        print('JS/JSON hit:', f, t.count('nav_files'), t.count('files.html'))
