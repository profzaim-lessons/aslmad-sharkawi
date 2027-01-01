import re, sys
sys.path.insert(0, '_tools')
import icons2

f = 'pupil.html'
s = open(f, encoding='utf-8').read()
body = icons2.ICONS['lessons']
q = chr(34)
pat = '<svg class=' + q + '(hi|ti|ci)' + q + ' viewBox=' + q + '0 0 96 96' + q + '[^>]*>' + re.escape(body) + '</svg>'
m = re.search(pat, s)
cls = re.match('<svg class=' + q + r'(\w+)' + q, m.group(0)).group(1)
s = s[:m.start()] + icons2.svg('classe', cls) + s[m.end():]
open(f, 'w', encoding='utf-8').write(s)
print('pupil second lessons -> classe')
