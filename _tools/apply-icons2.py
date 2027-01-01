# -*- coding: utf-8 -*-
import re, sys, glob, collections
sys.path.insert(0,'_tools')
import icons, icons2

OLD = icons.ICONS
def old_name(inner):
    for n,b in OLD.items():
        if b[:38] in inner:
            return n
    return None

MAP = {  # old name -> new icon
 "books":"lessons","lessons":"lessons","script":"script","pottery":"pottery","desert":"desert",
 "atlas":"atlas","argan":"argan","kasbah":"kasbah","madrasa":"madrasa","jewelry":"jewelry",
 "souk":"souk","menthe":"menthe","hakawati":"hakawati","dar":"dar","classe":"classe","ecole":"ecole",
 "letters":"letters","words":"words","stories":"stories","files":"files","pupil":"pupil",
 "units":"units","tests":"tests","games":"games","home":"home","about":"about","posts":"posts",
 "search":"search","calendar":"calendar",
}
SVG = re.compile(r'<svg\b[^>]*>.*?</svg>', re.S)

def fix(m):
    tag = m.group(0)
    if 'viewBox="0 0 24 24"' not in tag:
        return tag
    cls = re.search(r'class="([^"]*)"', tag)
    cls = cls.group(1) if cls else ''
    inner = tag[tag.find('>')+1:tag.rfind('</svg>')]
    if 'stroke="currentColor"' not in tag:
        return tag          # masked / fill icons: leave for now
    n = old_name(inner)
    if not n:
        return tag
    new = MAP.get(n, n)
    return icons2.svg(new, cls)

tot=0; dupes=collections.Counter()
for f in sorted(glob.glob('*.html')):
    s=open(f,encoding='utf-8').read()
    new=SVG.sub(fix,s)
    if new!=s:
        tot+=1
        open(f,'w',encoding='utf-8').write(new)
    # duplicate audit: names used per file
    used=[icons2_name for icons2_name in re.findall(r'<svg class="(?:hi|ti|ci)" viewBox="0 0 96 96"', new)]
    names=[]
    for m2 in re.finditer(r'<svg class="(?:hi|ti|ci)" viewBox="0 0 96 96"[^>]*>(.*?)</svg>', new, re.S):
        body=m2.group(1)
        for n,b in icons2.ICONS.items():
            if b==body: names.append(n); break
    c=collections.Counter(names)
    for n,k in c.items():
        if k>1: dupes[(f,n)]=k
print('files changed:',tot)
print('duplicate (file,icon):',len(dupes))
for k,v in list(dupes.items())[:25]: print('  ',k,v)
