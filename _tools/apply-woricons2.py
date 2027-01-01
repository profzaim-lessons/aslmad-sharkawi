# -*- coding: utf-8 -*-
"""Second pass: map lesson vocabulary words to an existing icon by their Arabic gloss."""
import re, sys, json, glob, collections
sys.path.insert(0, '_tools')
import woricons, woricons2, woricons3

rows = json.load(open('/tmp/wordmap.json'))
TIF2ICON = {}
AR2ICON = {}
for r in rows:
    TIF2ICON.setdefault(r['tif'], r['img'])
    AR2ICON.setdefault(r['ar'], r['img'])

def ar_base(a):
    a = a.strip()
    a = re.sub(r'^ال', '', a)
    a = re.sub(r'\s*\(.*?\)\s*', '', a).strip()
    return a

AR2ICON.update({ar_base(k): v for k, v in list(AR2ICON.items())})

pic_re = re.compile(r'<div class="pic tile"([^>]*)><span class="glyph">.</span></div>')
item_re = re.compile(r'<a class="item"[^>]*>.*?</a>', re.S)

def word_of(block):
    m = re.search(r'class="t tif"[^>]*>(.*?)</div>', block, re.S)
    return re.sub('<[^>]+>', '', m.group(1)).strip() if m else None

def ar_of(block):
    m = re.search(r'class="ar"[^>]*>(.*?)</div>', block, re.S)
    return re.sub('<[^>]+>', '', m.group(1)).strip() if m else None

def icon_for(word, ar):
    key = TIF2ICON.get(word)
    if key and woricons.svg(key):
        return woricons.svg(key, 'wi')
    if ar:
        for cand in (ar.strip(), ar_base(ar)):
            k = AR2ICON.get(cand)
            if k and woricons.svg(k):
                return woricons.svg(k, 'wi')
    return None

stats = collections.Counter()
unmapped = collections.Counter()
for f in sorted(glob.glob('*.html')):
    s = open(f, encoding='utf-8').read()
    orig = s

    def fix(m):
        block = m.group(0)
        if 'class="glyph"' not in block:
            return block
        w = word_of(block)
        ic = icon_for(w, ar_of(block))
        if not ic:
            if w:
                unmapped[w] += 1
            return block
        nb = pic_re.sub(lambda mm: '<div class="pic tile"%s>%s</div>' % (mm.group(1), ic), block, count=1)
        if nb != block:
            stats['item'] += 1
        return nb

    s = item_re.sub(fix, s)
    if s != orig:
        open(f, 'w', encoding='utf-8').write(s)
        stats['files'] += 1

left = sum(1 for f in glob.glob('*.html') for _ in re.finditer(r'class="glyph"', open(f, encoding='utf-8').read()))
print('second pass: files', stats['files'], 'items', stats['item'], '| glyph tiles left', left, '| distinct words left', len(unmapped))
for w, c in unmapped.most_common(60):
    print('   ', w, c)
