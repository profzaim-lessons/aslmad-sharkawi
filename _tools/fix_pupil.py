import re, sys
sys.path.insert(0, '_tools')
import icons2

s = open('pupil.html', encoding='utf-8').read()
body = icons2.ICONS['lessons']
q = chr(34)
pat = '<svg class=' + q + '(hi|ti|ci)' + q + ' viewBox=' + q + '0 0 96 96' + q + '[^>]*>' + re.escape(body) + '</svg>'
hits = [m for m in re.finditer(pat, s)]
print('lessons hits', len(hits))
for m in hits:
    print('---', s[m.end():m.end() + 200].replace(chr(10), ' ')[:190])
