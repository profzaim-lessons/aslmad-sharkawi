#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Swap the photographic thumbnails and the old mask icons for the single icon
family in _tools/icons.py. Idempotent: re-running changes nothing."""
import glob, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from icons import svg, THUMB, HREF

THUMB_RX = re.compile(r'<div class="thumb"><img src="img/scene/([a-z0-9-]+)\.jpg"[^>]*></div>')
ICO_RX = re.compile(r'<div class="ico"><svg.*?</svg></div>', re.S)
CARD_RX = re.compile(r'<a class="card[^"]*"[^>]*>')

def card_icon(card_tag, thumb):
    m = re.search(r'href="([a-z0-9-]+\.html)', card_tag)
    if m and m.group(1) in HREF:
        return HREF[m.group(1)]
    return THUMB.get(thumb, "about")

changed = 0
thumbs = 0
icos = 0
for f in sorted(glob.glob('*.html')):
    s = open(f, encoding='utf-8').read()
    if 'img/scene/' not in s and '<div class="ico">' not in s:
        continue
    o = s
    # thumbnails -> icon tiles
    def rep_thumb(m):
        global thumbs
        name = m.group(1)
        thumbs += 1
        return '<div class="thumb tile">%s</div>' % svg(THUMB.get(name, "about"), "ti")
    s = THUMB_RX.sub(rep_thumb, s)
    # old mask icons -> family icons, matched to the card they sit in
    for m in list(ICO_RX.finditer(s)):
        pass
    def rep_ico_iter(s):
        global icos
        out = []
        pos = 0
        for m in ICO_RX.finditer(s):
            card = None
            for cm in CARD_RX.finditer(s, 0, m.start()):
                card = cm.group(0)
            tm = re.search(r'data-thumb="([a-z0-9-]+)"', card or '')
            out.append(s[pos:m.start()])
            out.append('<div class="ico">%s</div>' % svg(card_icon(card or '', tm.group(1) if tm else ''), "ci"))
            icos += 1
            pos = m.end()
        out.append(s[pos:])
        return ''.join(out)
    s = rep_ico_iter(s)
    if s != o:
        open(f, 'w', encoding='utf-8').write(s)
        changed += 1
print('files changed:', changed, 'thumbs replaced:', thumbs, 'icons replaced:', icos)
