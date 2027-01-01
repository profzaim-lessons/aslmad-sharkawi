# -*- coding: utf-8 -*-
p = '_tools/apply-woricons4.py'
s = open(p, encoding='utf-8').read()
M = {
 "ⵉⵔⵥⵥⵉ": "guepe", "ⵜⴰⵎⴷⵢⴰⵣⵜ": "poesie", "ⵜⵏⵣⵣⵓⵜ": "souk",
 "ⵜⴰⵎⵏⴰⴹⵜ": "atlas", "ⵜⴰⵎⴰⵥⵓⵏⵜ": "ville", "ⵛⵛⵍⴰⴹⴰ": "salade",
 "ⵇⵎⵔ": "etroit", "ⵡⵙⵄ": "large", "ⵥⵥⴰⴳ": "lourd",
 "ⴰⵥⵔⵓ": "pierre", "ⴰⵏⵓ": "puits", "ⴰⴼⵓⵍⵍⵓⵙ": "coq",
 "ⴰⵡⴽⴽⵉⵡ": "ver", "ⴰⴱⵔⴹⵓⴹ": "queue", "ⴰⵥⵓⵔ": "racine",
 "ⵜⵓⵜⵍⴰⵢⵜ": "langue", "ⵓⵙⵎ": "eclair", "ⴰⵙⴽⴽⵉⵍ": "ecriture",
}
lines = "".join(" %r: %r,\n" % (k, v) for k, v in M.items())
if 'BATCHE' in s:
    print('already')
else:
    s = s.replace("EXTRA = {", "EXTRA = {  # BATCHE\n" + lines, 1)
    open(p, 'w', encoding='utf-8').write(s)
    print('mapped', len(M))
