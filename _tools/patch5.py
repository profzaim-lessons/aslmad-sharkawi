p = '_tools/apply-woricons4.py'
s = open(p, encoding='utf-8').read()
add = (
 " '\u2d53\u2d59\u2d4e': 'eclair', '\u2d5c\u2d4f\u2d63\u2d63\u2d53\u2d5c': 'souk', '\u2d5c\u2d30\u2d4e\u2d30\u2d65\u2d53\u2d4f\u2d5c': 'ville',\n"
 " '\u2d5c\u2d30\u2d4e\u2d4f\u2d30\u2d39\u2d5c': 'atlas', '\u2d30\u2d4e\u2d30\u2d54\u2d33': 'instrument-de-musique',\n"
 " '\u2d30\u2d59\u2d3d\u2d3d\u2d49\u2d4d': 'ecriture', '\u2d30\u2d4f\u2d4f\u2d30\u2d62': 'oeil', '\u2d59\u2d4d': 'oreille',\n"
 " '\u2d54\u2d30\u2d44\u2d30': 'oeil', '\u2d47\u2d47\u2d49\u2d4e': 'chaise', '\u2d3d\u2d3c': 'main',\n")
anchor = " '\u2d5c\u2d49\u2d33\u2d4f\u2d63\u2d30\u2d54': 'nez',\n"
if anchor in s:
    s = s.replace(anchor, anchor + add)
    open(p, 'w', encoding='utf-8').write(s)
    print('patched')
else:
    print('ANCHOR MISSING')
