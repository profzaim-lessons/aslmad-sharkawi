# -*- coding: utf-8 -*-
"""Build a Tifinagh -> icon map from the French gloss on each word page, then wire tiles."""
import re, sys, glob, json, collections
sys.path.insert(0, '_tools')
import woricons, woricons2, woricons3, woricons4, woricons5, woricons6, woricons7, woricons8, woricons9
exec(open('_tools/apply-woricons4.py', encoding='utf-8').read().split('rows = json.load')[0])

rows = json.load(open('/tmp/wordmap.json'))
TIF2ICON = {}
for r in rows:
    TIF2ICON.setdefault(r['tif'], r['img'])
TIF2ICON.update(EXTRA)

# learn from the word pages: h1 tifinagh + french gloss
added = 0
for f in glob.glob('word-*.html'):
    s = open(f, encoding='utf-8').read()
    h = re.search(r'<h1>.*?class="tif"[^>]*>(.*?)</span>.*?</h1>', s, re.S)
    fr = re.search(r'class="fr"[^>]*>(.*?)</div>', s, re.S)
    if not h or not fr:
        continue
    tif = re.sub('<[^>]+>', '', h.group(1)).strip()
    g = re.sub('<[^>]+>', '', fr.group(1)).strip()
    if tif in TIF2ICON:
        continue
    if g in woricons.W:
        TIF2ICON[tif] = g
        added += 1
print('extra mappings from word pages:', added)

TILE = re.compile(r'<div class="pic tile"([^>]*)>.*?</div>', re.S)
stats = collections.Counter()
left = collections.Counter()
for f in sorted(glob.glob('*.html')):
    s = open(f, encoding='utf-8').read()
    out, last, ch = [], 0, 0
    for m in TILE.finditer(s):
        ahead = s[m.end():m.end() + 500]
        best = re.search(r'class="t(?: tif)?"[^>]*>(.*?)</div>', ahead, re.S)
        word = re.sub('<[^>]+>', '', best.group(1)).strip() if best else None
        key = TIF2ICON.get(word)
        ic = woricons.svg(key, 'wi') if key else ''
        if not ic:
            if word:
                left[word] += 1
            continue
        new = '<div class="pic tile"%s>%s</div>' % (m.group(1), ic)
        if new == m.group(0):
            continue
        out.append(s[last:m.start()])
        out.append(new)
        last = m.end()
        ch += 1
    if ch:
        out.append(s[last:])
        open(f, 'w', encoding='utf-8').write(''.join(out))
        stats['files'] += 1
        stats['tiles'] += ch

glyphs = sum(open(f, encoding='utf-8').read().count('class="glyph"') for f in glob.glob('*.html'))
print('wired files', stats['files'], 'tiles', stats['tiles'], '| glyph tiles left', glyphs, '| distinct words left', len(left))
for w, c in left.most_common(15):
    print('   ', w, c)
