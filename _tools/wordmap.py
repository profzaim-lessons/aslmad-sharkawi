import re, subprocess, json

old = subprocess.run(['git', 'show', '6b4ec5e:words.html'], capture_output=True, text=True).stdout
rows = []
for m in re.finditer(r'<a class="item" href="(word-\d+\.html)"><div class="pic"><img src="img/([^"]+)\.jpg".*?<div class="t tif">(.*?)</div><div class="lat">(.*?)</div>\s*<div class="ar"><span data-i18n>(.*?)</span></div><div class="fr">(.*?)</div>', old, re.S):
    rows.append({'page': m.group(1), 'img': m.group(2), 'tif': m.group(3), 'lat': m.group(4),
                 'ar': m.group(5), 'fr': m.group(6)})
print('rows', len(rows))
seen = set()
uniq = []
for r in rows:
    if r['img'] in seen:
        continue
    seen.add(r['img'])
    uniq.append(r)
print('unique imgs', len(uniq))
json.dump(uniq, open('/tmp/wordmap.json', 'w'), ensure_ascii=False, indent=1)
for r in uniq:
    print(r['img'], '|', r['ar'], '|', r['fr'])
