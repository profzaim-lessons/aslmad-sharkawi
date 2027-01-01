# -*- coding: utf-8 -*-
"""Batch A wiring: replace glyph or icon tiles with the current icon for that word."""
import re, sys, json, glob, collections
sys.path.insert(0, '_tools')
import woricons, woricons2, woricons3, woricons4, woricons5, woricons6, woricons7

EXTRA = {  # BATCHF
 'ⵎⵔⵥⵎ': 'ouvrir',
 'ⴰⵣⴳⵣⴰ': 'vert',
 'ⴰⵡⵔⴰⵖ': 'jaune',
 'ⴰⵎⴹⵓⵡⵔ': 'rond',
 'ⴽⴽⵓⵥ': 'quatre',
 'ⵢⴰⵏ': 'un',
 'ⵜⵓⵙⵙⵏⴰ': 'savoir',
 'ⵉⵙⴽ': 'corne',
 'ⵜⵉⵙⵍⵉⵜ': 'mariee',
 'ⵄⴰⵔⵉ': 'foret',
  # BATCHE
 'ⵉⵔⵥⵥⵉ': 'guepe',
 'ⵜⴰⵎⴷⵢⴰⵣⵜ': 'poesie',
 'ⵜⵏⵣⵣⵓⵜ': 'souk',
 'ⵜⴰⵎⵏⴰⴹⵜ': 'atlas',
 'ⵜⴰⵎⴰⵥⵓⵏⵜ': 'ville',
 'ⵛⵛⵍⴰⴹⴰ': 'salade',
 'ⵇⵎⵔ': 'etroit',
 'ⵡⵙⵄ': 'large',
 'ⵥⵥⴰⴳ': 'lourd',
 'ⴰⵥⵔⵓ': 'pierre',
 'ⴰⵏⵓ': 'puits',
 'ⴰⴼⵓⵍⵍⵓⵙ': 'coq',
 'ⴰⵡⴽⴽⵉⵡ': 'ver',
 'ⴰⴱⵔⴹⵓⴹ': 'queue',
 'ⴰⵥⵓⵔ': 'racine',
 'ⵜⵓⵜⵍⴰⵢⵜ': 'langue',
 'ⵓⵙⵎ': 'eclair',
 'ⴰⵙⴽⴽⵉⵍ': 'ecriture',
  # BATCHD
 'ⵙⵜⵉⵜⵜ': 'correct',
 'ⵙⵎⵓⵎ': 'amer',
 'ⵕⵥⵉⴳ': 'amer',
 'ⵙⵙⵉⵔⴷ': 'laver',
 'ⵙⴰⵍ': 'demander',
 'ⵙⵙⵓⵏⴼⵙ': 'respirer',
 'ⵙⵙⵏⵡ': 'cuisiner',
 'ⵏⴽⵔ': 'levers',
 'ⵔⵡⵍ': 'courir',
 'ⵃⵎⵓ': 'chaud',
 'ⵔⴽⵓ': 'sale',
 'ⴳⴰⵔ': 'mauvais',
 'ⴼⴼⵖ': 'sortir',
 'ⴽⵊⵎ': 'entrer',
 'ⵃⴰⵙⴱ': 'compter',
 'ⵍⵄⴱ': 'jouer',
 'ⵛⵟⵃ': 'danser',
 'ⴼⴽ': 'donner',
 'ⵀⵣⵣⴰ': 'porter',
 'ⵅⴷⵎ': 'travailler',
 'ⵟⵙ': 'rire',
 'ⴰⵍⵍ': 'pleurer',
 'ⴹⵔ': 'tomber',
 'ⵄⵓⵎ': 'nager',
 'ⵜⴰⵙⴰⵔⵓⵜ': 'cle',
 'ⵏⴽⴽ': 'je',
 'ⵏⵜⵜⴰ': 'il',
 'ⵏⵜⵜⴰⵜ': 'elle',
 'ⵏⵓⴽⴽⵏⵉ': 'nous',
 'ⴱⵏⴰⴷⵎ': 'humain',
 'ⴰⵎⴷⴷⴰⴽⴽⵯⵍ': 'ami',
 'ⴰⵡⴰⵍ': 'mot',
 'ⵉⵙⵎ': 'nom',
 'ⵢⴰⵀ': 'oui',
 'ⵓⵀⵓ': 'non',
 'ⵜⴰⵢⵔⵉ': 'amour',
 'ⵜⴰⵏⵎⵎⵉⵔⵜ': 'merci',
 'ⴰⵣⵓⵍ': 'salut',
 'ⴰⵙⵏⵓⴱⴳ': 'salut',
 'ⵜⴰⴳⴳⵯⵔⵜ': 'porte',
 'ⵉⵔⵉⵔ': 'instrument-de-musique',

 'ⵜⴰⴳⵯⵓⵜⵜ': 'nuage', 'ⵜⵓⴳⴰ': 'herbe', 'ⵜⴰⴳⴹⵔⵓⵔⵜ': 'eclair',
 'ⵙⵡ': 'boire', 'ⴰⵏⵍⵎⴰⴷ': 'eleve', 'ⵜⴰⵏⵍⵎⴰⴷⵜ': 'eleve',
 'ⵛⵛ': 'manger', 'ⴳⵏ': 'dormir', 'ⴰⵢⵉⵙ': 'cheval', 'ⴰⴳⴹⵉⴹ': 'oiseau',
 'ⴰⵙⵍⵎ': 'poisson', 'ⵓⵍⵜⵎⴰ': 'soeur', 'ⴳⵎⴰ': 'frere', 'ⵉⵖⴼ': 'tete',
 'ⵜⵉⵟⵟ': 'oeil', 'ⴰⴹⴰⵔ': 'pied', 'ⴰⴷⵍⵉⵙ': 'livre', 'ⴰⵖⵔⵓⵎ': 'pain',
 'ⵜⵉⵙⵏⵜ': 'sel', 'ⵓⵟⵟⵓⵏ': 'chiffre',
 'ⴰⵎⴰⵣⵉⵖ': 'ecriture', 'ⵜⴰⵎⴰⵣⵉⵖⵜ': 'ecriture', 'ⵜⵉⴼⵉⵏⴰⵖ': 'ecriture', 'ⵜⴰⵎⴰⵣⵖⴰ': 'ecriture',
 'ⵜⴰⴳⵍⴰⵢⵜ': 'ecole', 'ⵜⵉⵔⵎⵜ': 'ville', 'ⴰⵙⵓⵏ': 'village',
 'ⵉⵍⵙ': 'bouche', 'ⵉⵣⵍⵉ': 'instrument-de-musique',
 'ⵙⵙⵉⵡⵍ': 'parler', 'ⵍⵎⴷ': 'apprendre', 'ⵉⵏⵉ': 'dire', 'ⴷⴷⵓ': 'sous',
 'ⴰⵙ': 'jour', 'ⵉⴱⵍⵉⵍⵍⵉ': 'papillon', 'ⴰⵔⴳⴰⵣ': 'homme',
 'ⵜⴰⵎⵟⵟⵓⵜⵜ': 'femme', 'ⵜⴰⵔⴱⴰⵜⵜ': 'fille', 'ⵜⵉⴳⵏⵣⴰⵔ': 'nez',
 'ⵓⵙⵎ': 'eclair', 'ⵜⵏⵣⵣⵓⵜ': 'souk', 'ⵜⴰⵎⴰⵥⵓⵏⵜ': 'ville',
 'ⵜⴰⵎⵏⴰⴹⵜ': 'atlas', 'ⴰⵎⴰⵔⴳ': 'instrument-de-musique',
 'ⴰⵙⴽⴽⵉⵍ': 'ecriture', 'ⴰⵏⵏⴰⵢ': 'oeil', 'ⵙⵍ': 'oreille',
 'ⵔⴰⵄⴰ': 'oeil', 'ⵇⵇⵉⵎ': 'chaise', 'ⴽⴼ': 'main',
 'ⵓⵊⴷⵉⴷ': 'nouveau', 'ⴰⵎⵥⵥⵢⴰⵏ': 'petit', 'ⴰⵎⵇⵇⵔⴰⵏ': 'grand',
 'ⴰⵖⵣⵣⴰⴼ': 'long', 'ⴰⵛⵟⵟⵡⴰⵏ': 'noir', 'ⴰⵎⵍⵍⴰⵍ': 'blanc',
 'ⴰⴱⵔⴽⴰⵏ': 'sombre', 'ⴰⵣⴳⴳⵯⴰⵖ': 'rouge', 'ⴰⵇⴷⵉⵎ': 'vieux',
}

rows = json.load(open('/tmp/wordmap.json'))
TIF2ICON = {}
for r in rows:
    TIF2ICON.setdefault(r['tif'], r['img'])
TIF2ICON.update(EXTRA)

TILE = re.compile(r'<div class="pic tile"([^>]*)>.*?</div>', re.S)
stats = collections.Counter()
left = collections.Counter()

for f in sorted(glob.glob('*.html')):
    s = open(f, encoding='utf-8').read()
    out, last, ch = [], 0, 0
    for m in TILE.finditer(s):
        ahead = s[m.end():m.end() + 700]
        wt = re.search(r'class="t tif"[^>]*>(.*?)</div>', ahead, re.S)
        word = re.sub('<[^>]+>', '', wt.group(1)).strip() if wt else None
        key = TIF2ICON.get(word)
        ic = woricons.svg(key, 'wi') if key else ''
        if not ic:
            if word:
                left[word] += 1
            continue
        new = '<div class="pic tile"%s>%s</div>' % (m.group(1), ic)
        if new == m.group(0):
            continue
        out.append(s[last:m.start()])
        out.append(new)
        last = m.end()
        ch += 1
    if ch:
        out.append(s[last:])
        open(f, 'w', encoding='utf-8').write(''.join(out))
        stats['files'] += 1
        stats['tiles'] += ch

glyphs = sum(open(f, encoding='utf-8').read().count('class="glyph"') for f in glob.glob('*.html'))
print('wired files', stats['files'], 'tiles', stats['tiles'], '| glyph tiles left', glyphs, '| distinct words left', len(left))
for w, c in left.most_common(25):
    print('   ', w, c)
