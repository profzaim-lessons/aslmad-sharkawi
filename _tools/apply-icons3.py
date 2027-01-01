# -*- coding: utf-8 -*-
"""Apply the v7 refined UI icons by swapping old bodies for new ones in place."""
import re, glob, sys, collections
sys.path.insert(0, '_tools')
import icons2, icons3

LOG = collections.Counter()
OLD = icons2.ICONS
NEW = icons3.N

same = [n for n in NEW if n in ('units', 'units2')]

for f in sorted(glob.glob('*.html')):
    s = open(f, encoding='utf-8').read()
    orig = s
    # units / units2 share the same old body: decide by the enclosing link
    old_u = OLD['units']
    if old_u in s:
        out, last = [], 0
        for m in re.finditer(re.escape(old_u), s):
            href = ''
            a = s.rfind('<a ', 0, m.start())
            if a != -1:
                tag = s[a:s.find('>', a) + 1]
                hm = re.search(r'href="([^"]+)"', tag)
                href = hm.group(1) if hm else ''
            new = NEW['units2'] if ('u1c-units' in href or 'units2' in href) else NEW['units']
            LOG['units2' if new is NEW['units2'] else 'units'] += 1
            out.append(s[last:m.start()])
            out.append(new)
            last = m.end()
        out.append(s[last:])
        s = ''.join(out)
    for n, new in NEW.items():
        if n in ('units', 'units2'):
            continue
        old = OLD.get(n)
        if not old or old == new:
            continue
        c = s.count(old)
        if c:
            s = s.replace(old, new)
            LOG[n] += c
    if s != orig:
        open(f, 'w', encoding='utf-8').write(s)
        LOG['pages'] += 1

print(dict(LOG))
