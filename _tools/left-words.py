import re, glob, collections
left = collections.Counter()
gloss = {}
for f in glob.glob('*.html'):
    s = open(f, encoding='utf-8').read()
    for m in re.finditer(r'class="pic tile"[^>]*>.*?</div>', s, re.S):
        if 'class="glyph"' not in m.group(0):
            continue
        ahead = s[m.end():m.end() + 700]
        wt = re.search(r'class="t tif"[^>]*>(.*?)</div>', ahead, re.S)
        wa = re.search(r'class="ar"[^>]*>(.*?)</div>', ahead, re.S)
        wf = re.search(r'class="fr"[^>]*>(.*?)</div>', ahead, re.S)
        if not wt:
            continue
        w = re.sub('<[^>]+>', '', wt.group(1)).strip()
        left[w] += 1
        if wa and w not in gloss:
            gloss[w] = re.sub('<[^>]+>', '', wa.group(1)).strip()
        if wf and (w + '_fr') not in gloss:
            gloss[w + '_fr'] = re.sub('<[^>]+>', '', wf.group(1)).strip()
print('total glyph tiles', sum(left.values()), 'distinct', len(left))
for w, c in left.most_common(30):
    print(w, c, gloss.get(w, ''), '/', gloss.get(w + '_fr', ''))
