# -*- coding: utf-8 -*-
"""Third pass: vocabulary tiles that live inside <div class="item"> blocks (lesson pages)."""
import re, sys, json, glob, collections
sys.path.insert(0, '_tools')
import woricons, woricons2, woricons3

rows = json.load(open('/tmp/wordmap.json'))
TIF2ICON, AR2ICON = {}, {}
for r in rows:
    TIF2ICON.setdefault(r['tif'], r['img'])
    AR2ICON.setdefault(r['ar'], r['img'])
AR2ICON.update({re.sub(r'^ال', '', k): v for k, v in list(AR2ICON.items())})

TILE = re.compile(r'<div class="pic tile"([^>]*)><span class="glyph">.</span></div>')
stats = collections.Counter()
unmapped = collections.Counter()

for f in sorted(glob.glob('*.html')):
    s = open(f, encoding='utf-8').read()
    out, last, changed = [], 0, 0
    for m in TILE.finditer(s):
        ahead = s[m.end():m.end() + 700]
        wt = re.search(r'class="t tif"[^>]*>(.*?)</div>', ahead, re.S)
        wa = re.search(r'class="ar"[^>]*>(.*?)</div>', ahead, re.S)
        word = re.sub('<[^>]+>', '', wt.group(1)).strip() if wt else None
        ar = re.sub('<[^>]+>', '', wa.group(1)).strip() if wa else None
        ic = None
        key = TIF2ICON.get(word)
        if key and woricons.svg(key):
            ic = woricons.svg(key, 'wi')
        elif ar and AR2ICON.get(ar) and woricons.svg(AR2ICON[ar]):
            ic = woricons.svg(AR2ICON[ar], 'wi')
        if not ic:
            if word:
                unmapped[word] += 1
            continue
        out.append(s[last:m.start()])
        out.append('<div class="pic tile"%s>%s</div>' % (m.group(1), ic))
        last = m.end()
        changed += 1
    if changed:
        out.append(s[last:])
        open(f, 'w', encoding='utf-8').write(''.join(out))
        stats['files'] += 1
        stats['tiles'] += changed

left = 0
for f in glob.glob('*.html'):
    left += open(f, encoding='utf-8').read().count('class="glyph"')
print('third pass files', stats['files'], 'tiles', stats['tiles'], '| glyph tiles left', left, '| distinct words left', len(unmapped))
for w, c in unmapped.most_common(50):
    print('   ', w, c)
