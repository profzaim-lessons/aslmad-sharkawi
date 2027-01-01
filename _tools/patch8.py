# -*- coding: utf-8 -*-
"""Batch E wiring + level badges (v4 style, six distinct badges)."""
import re, sys
sys.path.insert(0, '_tools')

p = '_tools/apply-woricons4.py'
s = open(p, encoding='utf-8').read()
M = {
 "ⵎⵔⵥⵎ": "ouvrir", "ⴰⵣⴳⵣⴰ": "vert", "ⴰⵡⵔⴰⵖ": "jaune",
 "ⴰⵎⴹⵓⵡⵔ": "rond", "ⴽⴽⵓⵥ": "quatre", "ⵢⴰⵏ": "un",
 "ⵜⵓⵙⵙⵏⴰ": "savoir", "ⵉⵙⴽ": "corne", "ⵜⵉⵙⵍⵉⵜ": "mariee",
 "ⵄⴰⵔⵉ": "foret",
}
if 'BATCHF' not in s:
    lines = "".join(" %r: %r,\n" % (k, v) for k, v in M.items())
    s = s.replace("EXTRA = {", "EXTRA = {  # BATCHF\n" + lines, 1)
    open(p, 'w', encoding='utf-8').write(s)
    print('mapped', len(M))

q = '_tools/apply-woricons5.py'
t = open(q, encoding='utf-8').read()
if 'woricons9' not in t:
    t = t.replace("woricons7, woricons8", "woricons7, woricons8, woricons9", 1)
    open(q, 'w', encoding='utf-8').write(t)
    print('chain hooked')

# --- level badges: six distinct v4 badges, 1..6 bars filled ---
T, TD, I, ID, A, AD, C, SH = "#2dd4bf", "#0f766e", "#6366f1", "#4338ca", "#fbbf24", "#b45309", "#f1f5f9", "#020617"
COLS = [("#2dd4bf", "#0f766e"), ("#38bdf8", "#0369a1"), ("#6366f1", "#4338ca"),
        ("#a855f7", "#7e22ce"), ("#fbbf24", "#b45309"), ("#fb7185", "#be123c")]

def badge(n):
    c, cd = COLS[n - 1]
    bars = ''
    for i in range(6):
        h = 10 + i * 6
        x = 20 + i * 10
        y = 74 - h
        fill = c if i < n else C
        op = '1' if i < n else '.22'
        bars += '<rect x="%d" y="%d" width="7" height="%d" rx="3" fill="%s" opacity="%s"/>' % (x, y, h, fill, op)
    return ('<ellipse cx="48" cy="88" rx="26" ry="4" fill="%s" opacity=".2"/>'
            '<rect x="8" y="8" width="80" height="76" rx="16" fill="%s" opacity=".18"/>'
            '<rect x="8" y="8" width="80" height="76" rx="16" fill="none" stroke="%s" stroke-width="3" opacity=".55"/>'
            '%s'
            '<circle cx="48" cy="20" r="5" fill="%s"/>') % (SH, c, cd, bars, A)

f = 'lessons.html'
s = open(f, encoding='utf-8').read()
pat = re.compile(r'<svg[^>]*stroke="currentColor"[^>]*>.*?</svg>', re.S)
ms = list(pat.finditer(s))
print('monoline found', len(ms))
if len(ms) == 6:
    out, last = [], 0
    for i, m in enumerate(ms):
        out.append(s[last:m.start()])
        out.append('<svg class="lv" viewBox="0 0 96 96" aria-hidden="true">%s</svg>' % badge(i + 1))
        last = m.end()
    out.append(s[last:])
    open(f, 'w', encoding='utf-8').write(''.join(out))
    print('badges written')
else:
    print('SKIP: expected 6 monoline svgs')
