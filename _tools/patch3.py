p = '_tools/apply-woricons4.py'
s = open(p, encoding='utf-8').read()
old = "'\u2d30\u2d4e\u2d30\u2d63\u2d49\u2d56': 'letters', '\u2d5c\u2d30\u2d4e\u2d30\u2d63\u2d49\u2d56\u2d5c': 'letters', '\u2d5c\u2d49\u2d3c\u2d49\u2d4e\u2d30\u2d56': 'letters', '\u2d5c\u2d30\u2d4e\u2d30\u2d63\u2d56\u2d30': 'letters',"
new = ("'\u2d30\u2d4e\u2d30\u2d63\u2d49\u2d56': 'ecriture', '\u2d5c\u2d30\u2d4e\u2d30\u2d63\u2d49\u2d56\u2d5c': 'ecriture', "
       "'\u2d5c\u2d49\u2d3c\u2d49\u2d4e\u2d30\u2d56': 'ecriture', '\u2d5c\u2d30\u2d4e\u2d30\u2d63\u2d56\u2d30': 'ecriture',\n '\u2d59\u2d4d': 'oreille',")
if old in s:
    s = s.replace(old, new)
    open(p, 'w', encoding='utf-8').write(s)
    print('patched')
else:
    print('NOT FOUND')
