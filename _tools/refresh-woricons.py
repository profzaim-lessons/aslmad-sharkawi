# -*- coding: utf-8 -*-
"""Refresh already-placed word icons after an icon definition changes."""
import re, sys, json, glob
sys.path.insert(0, '_tools')
import woricons, woricons2, woricons3

rows = json.load(open('/tmp/wordmap.json'))
TIF2ICON = {}
for r in rows:
    TIF2ICON.setdefault(r['tif'], r['img'])

TILE = re.compile(r'<div class="pic tile"([^>]*)>.*?</div>', re.S)
n = 0
for f in sorted(glob.glob('*.html')):
    s = open(f, encoding='utf-8').read()
    out, last, ch = [], 0, 0
    for m in TILE.finditer(s):
        body = m.group(0)
        if '<svg' not in body:
            continue
        ahead = s[m.end():m.end() + 700]
        wt = re.search(r'class="t tif"[^>]*>(.*?)</div>', ahead, re.S)
        word = re.sub('<[^>]+>', '', wt.group(1)).strip() if wt else None
        key = TIF2ICON.get(word)
        ic = woricons.svg(key, 'wi') if key else None
        if not ic:
            continue
        new = '<div class="pic tile"%s>%s</div>' % (m.group(1), ic)
        if new == body:
            continue
        out.append(s[last:m.start()])
        out.append(new)
        last = m.end()
        ch += 1
    if ch:
        out.append(s[last:])
        open(f, 'w', encoding='utf-8').write(''.join(out))
        n += ch
print('refreshed tiles', n)
