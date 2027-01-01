# -*- coding: utf-8 -*-
"""Batch D wiring: append EXTRA mappings and hook woricons8 into the apply chain."""
p = '_tools/apply-woricons4.py'
s = open(p, encoding='utf-8').read()
M = {
 "ⵙⵜⵉⵜⵜ": "correct", "ⵙⵎⵓⵎ": "amer", "ⵕⵥⵉⴳ": "amer",
 "ⵙⵙⵉⵔⴷ": "laver", "ⵙⴰⵍ": "demander", "ⵙⵙⵓⵏⴼⵙ": "respirer",
 "ⵙⵙⵏⵡ": "cuisiner", "ⵏⴽⵔ": "levers", "ⵔⵡⵍ": "courir",
 "ⵃⵎⵓ": "chaud", "ⵔⴽⵓ": "sale", "ⴳⴰⵔ": "mauvais",
 "ⴼⴼⵖ": "sortir", "ⴽⵊⵎ": "entrer", "ⵃⴰⵙⴱ": "compter",
 "ⵍⵄⴱ": "jouer", "ⵛⵟⵃ": "danser", "ⴼⴽ": "donner",
 "ⵀⵣⵣⴰ": "porter", "ⵅⴷⵎ": "travailler", "ⵟⵙ": "rire",
 "ⴰⵍⵍ": "pleurer", "ⴹⵔ": "tomber", "ⵄⵓⵎ": "nager",
 "ⵜⴰⵙⴰⵔⵓⵜ": "cle", "ⵏⴽⴽ": "je", "ⵏⵜⵜⴰ": "il",
 "ⵏⵜⵜⴰⵜ": "elle", "ⵏⵓⴽⴽⵏⵉ": "nous", "ⴱⵏⴰⴷⵎ": "humain",
 "ⴰⵎⴷⴷⴰⴽⴽⵯⵍ": "ami", "ⴰⵡⴰⵍ": "mot", "ⵉⵙⵎ": "nom",
 "ⵢⴰⵀ": "oui", "ⵓⵀⵓ": "non", "ⵜⴰⵢⵔⵉ": "amour",
 "ⵜⴰⵏⵎⵎⵉⵔⵜ": "merci", "ⴰⵣⵓⵍ": "salut", "ⴰⵙⵏⵓⴱⴳ": "salut",
 "ⵜⴰⴳⴳⵯⵔⵜ": "porte", "ⵉⵔⵉⵔ": "instrument-de-musique",
}
lines = "".join(" %r: %r,\n" % (k, v) for k, v in M.items())
if 'BATCHD' in s:
    print('already patched')
else:
    s = s.replace("EXTRA = {", "EXTRA = {  # BATCHD\n" + lines, 1)
    open(p, 'w', encoding='utf-8').write(s)
    print('mapped', len(M))

q = '_tools/apply-woricons5.py'
t = open(q, encoding='utf-8').read()
if 'woricons8' not in t:
    t = t.replace("import woricons, woricons2, woricons3, woricons4, woricons5, woricons6, woricons7",
                  "import woricons, woricons2, woricons3, woricons4, woricons5, woricons6, woricons7, woricons8", 1)
    open(q, 'w', encoding='utf-8').write(t)
    print('chain hooked')
