import sys
sys.path.insert(0, '_tools')
import woricons

cells = []
for name in woricons.W:
    cells.append('<div class="c"><div class="tilebig">%s</div><div class="tilesm">%s</div><div class="lb">%s</div></div>' % (
        woricons.svg(name), woricons.svg(name), name))
html = '''<!doctype html><html><head><meta charset="utf-8"><style>
body{background:#070c16;color:#eef3fd;font-family:system-ui;margin:0;padding:16px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(120px,1fr));gap:12px}
.c{text-align:center}
.tilebig{height:120px;border-radius:18px;display:grid;place-items:center;background:linear-gradient(150deg,#2dd4bf1f,#6366f11a);border:1px solid #ffffff14}
.tilebig svg{width:76px;height:76px}
.tilesm{height:44px;border-radius:12px;display:grid;place-items:center;margin-top:6px;background:#0e1728;border:1px solid #ffffff10}
.tilesm svg{width:26px;height:26px}
.lb{font-size:11px;color:#93a4c0;margin-top:4px}
</style></head><body><div class="grid">''' + ''.join(cells) + '</div></body></html>'
open('_tools/preview2.html', 'w', encoding='utf-8').write(html)
print('icons', len(woricons.W))
