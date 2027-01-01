import sys, io
sys.path.insert(0, '_tools')
import woricons8 as w
names = ["correct","amer","laver","demander","respirer","cuisiner","levers","courir","chaud","sale",
         "mauvais","sortir","entrer","compter","jouer","danser","donner","porter","travailler",
         "je","il","elle","nous","humain","ami","mot","nom","oui","non",
         "rire","pleurer","tomber","nager","cle","amour","merci","salut",
         "guepe","poesie","salade","etroit","large","lourd","eclair","ville","ecriture",
         "pierre","puits","coq","ver","queue","racine","langue","souk","atlas","numbers"]
cells = []
for n in names:
    body = w.W.get(n, '')
    cells.append('<figure><svg viewBox="0 0 96 96" width="96" height="96">%s</svg><figcaption>%s</figcaption></figure>' % (body, n))
html = """<!doctype html><meta charset="utf-8"><style>
body{background:#0b1220;color:#cbd5e1;font:12px system-ui;margin:0;padding:16px}
div{display:grid;grid-template-columns:repeat(8,1fr);gap:10px}
figure{margin:0;background:#111c30;border-radius:12px;padding:8px;text-align:center}
figcaption{margin-top:4px;font-size:10px;color:#94a3b8}
</style><div>%s</div>""" % ''.join(cells)
open('/tmp/iconsheet.html', 'w', encoding='utf-8').write(html)
print('ok', len(names))
