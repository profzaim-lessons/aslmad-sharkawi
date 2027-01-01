# -*- coding: utf-8 -*-
"""Replace remaining monoline hero icons (.hi) with the v4 colourful family."""
import re, sys, glob
sys.path.insert(0, '_tools')
import icons2

ICONS = icons2.ICONS
SIG = {n: b[:60] for n, b in ICONS.items()}

PREF = [
    (r'^story-|^stories\.html$', ['stories', 'hakawati', 'books', 'desert']),
    (r'^lesson-', ['madrasa', 'classe', 'ecole', 'lessons', 'books']),
    (r'^lessons\.html$', ['books', 'madrasa', 'lessons']),
    (r'^words\.html$', ['books', 'words', 'lessons']),
    (r'^letters\.html$', ['script', 'letters', 'words']),
    (r'^numbers\.html$', ['numbers', 'calendar', 'units']),
    (r'^posts\.html$', ['hakawati', 'posts', 'stories']),
    (r'^pupil\.html$', ['classe', 'pupil', 'games']),
    (r'^files\.html$', ['pottery', 'files', 'script']),
    (r'^about\.html$', ['dar', 'about', 'kasbah']),
    (r'^404\.html$', ['desert', 'atlas']),
]

def used_names(s):
    out = set()
    for n, sig in SIG.items():
        if sig in s:
            out.add(n)
    return out

def prefs_for(f):
    for pat, lst in PREF:
        if re.match(pat, f):
            return lst
    return ['books']

tot = 0
report = []
for f in sorted(glob.glob('*.html')):
    s = open(f, encoding='utf-8').read()
    m = re.search(r'<svg class="hi" viewBox="0 0 24 24".*?</svg>', s, re.S)
    if not m:
        continue
    used = used_names(s)
    pick = None
    for cand in prefs_for(f):
        if cand in ICONS and cand not in used:
            pick = cand
            break
    if pick is None:
        report.append((f, 'NO FREE ICON', sorted(used)))
        continue
    s = s[:m.start()] + icons2.svg(pick, 'hi') + s[m.end():]
    open(f, 'w', encoding='utf-8').write(s)
    tot += 1
    report.append((f, pick, ''))

print('replaced', tot)
for r in report:
    print(' ', r[0], r[1], r[2])
