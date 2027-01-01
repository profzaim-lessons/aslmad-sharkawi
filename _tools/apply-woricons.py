# -*- coding: utf-8 -*-
"""Put the semantic word icons into every vocabulary tile."""
import re, sys, json, glob, collections
sys.path.insert(0, '_tools')
import woricons, woricons2, woricons3

rows = json.load(open('/tmp/wordmap.json'))
TIF2ICON = {}
for r in rows:
    TIF2ICON.setdefault(r['tif'], r['img'])

TIF = re.compile('[\u2D30-\u2D7F]')

def word_of(block):
    m = re.search(r'class="t tif"[^>]*>(.*?)</div>', block, re.S)
    if not m:
        m = re.search(r'class="tif"[^>]*>(.*?)</div>', block, re.S)
    if not m:
        return None
    return re.sub('<[^>]+>', '', m.group(1)).strip()

def icon_for(word):
    if not word:
        return None
    key = TIF2ICON.get(word)
    if key and woricons.svg(key):
        return woricons.svg(key, 'wi')
    return None

pic_re = re.compile(r'<div class="pic tile"([^>]*)><span class="glyph">.</span></div>')
item_re = re.compile(r'<a class="item"[^>]*>.*?</a>', re.S)

stats = collections.Counter()
unmapped = collections.Counter()

for f in sorted(glob.glob('*.html')):
    s = open(f, encoding='utf-8').read()
    orig = s

    def fix_item(m):
        block = m.group(0)
        w = word_of(block)
        ic = icon_for(w)
        if not ic:
            if w:
                unmapped[w] += 1
            stats['kept-glyph'] += 1
            return block
        nb = pic_re.sub(lambda mm: '<div class="pic tile"%s>%s</div>' % (mm.group(1), ic), block, count=1)
        if nb != block:
            stats['item'] += 1
        return nb

    s = item_re.sub(fix_item, s)

    # page hero word (word-*.html big pic)
    if f.startswith('word-'):
        h = re.search(r'<h1>.*?class="tif"[^>]*>(.*?)</span>.*?</h1>', s, re.S)
        if h:
            w = re.sub('<[^>]+>', '', h.group(1)).strip()
            ic = icon_for(w)
            if ic:
                s2 = pic_re.sub(lambda mm: '<div class="pic tile"%s>%s</div>' % (mm.group(1), ic), s, count=1)
                if s2 != s:
                    stats['hero'] += 1
                s = s2

    if s != orig:
        open(f, 'w', encoding='utf-8').write(s)
        stats['files'] += 1

print('files changed', stats['files'], '| items', stats['item'], '| heroes', stats['hero'], '| kept glyph', stats['kept-glyph'])
print('unmapped words:', len(unmapped))
for w, c in unmapped.most_common(40):
    print('   ', w, c)
