#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Replace the photographic hero banners with the icon family (same tile style)."""
import glob, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from icons import svg, THUMB

RX = re.compile(r'<figure class="hero-fig"><img src="img/scene/([a-z0-9-]+)\.jpg"[^>]*>(?:<figcaption>.*?</figcaption>)?</figure>', re.S)
n = 0
files = 0
for f in sorted(glob.glob('*.html')):
    s = open(f, encoding='utf-8').read()
    if 'hero-fig' not in s:
        continue
    o = s
    def rep(m):
        global n
        n += 1
        return '<figure class="hero-fig tile-fig"><div class="tile big">%s</div></figure>' % svg(THUMB.get(m.group(1), "about"), "hi")
    s = RX.sub(rep, s)
    if s != o:
        open(f, 'w', encoding='utf-8').write(s)
        files += 1
print('hero figures replaced:', n, 'in files:', files)
