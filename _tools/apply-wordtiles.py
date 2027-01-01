import re,glob,os
TIF=re.compile(r'[\u2D30-\u2D7F]')
def glyph_of(text):
    m=TIF.search(text or '')
    return m.group(0) if m else 'ⵣ'
changed={}
# map word-NNN -> own tif from h1
own={}
for f in glob.glob('word-*.html'):
    s=open(f,encoding='utf-8').read()
    m=re.search(r'<h1>.*?class="tif"[^>]*>(.*?)</span>.*?</h1>',s,re.S)
    if m: own[f]=glyph_of(re.sub('<[^>]+>','',m.group(1)))
def tile(attrs,g):
    # keep inline sizing attrs, add tile class
    a=attrs
    if 'class=' in a:
        a=a.replace('class="pic"','class="pic tile"')
    else:
        a=' class="pic tile"'+a
    return '<div%s><span class="glyph">%s</span></div>'%(a,g)

item_re=re.compile(r'(<a class="item" href="(word-\d+\.html)">)(.*?)(</a>)',re.S)
def fix_item(m):
    open_,href,body,close=m.group(1),m.group(2),m.group(3),m.group(4)
    mt=re.search(r'class="t tif"[^>]*>(.*?)</div>',body,re.S) or re.search(r'class="tif"[^>]*>(.*?)</div>',body,re.S)
    g=glyph_of(re.sub('<[^>]+>','',mt.group(1))) if mt else own.get(href,'ⵣ')
    nb=re.sub(r'<div class="pic"([^>]*)>(?:(?!</div>).)*</div>',lambda mm:tile(mm.group(1),g),body,count=1)
    return open_+nb+close

credit_re=re.compile(r'<p class="credit">(?:(?!</p>).)*?الصورة(?:(?!</p>).)*?</p>\s*',re.S)

for f in sorted(glob.glob('*.html')):
    if f=='credits.html': continue
    s=open(f,encoding='utf-8').read(); o=s
    s=item_re.sub(fix_item,s)
    g=own.get(f,'ⵣ')
    s=re.sub(r'<div class="pic"([^>]*)>(?:(?!</div>).)*</div>',lambda mm:tile(mm.group(1),g),s)
    s=credit_re.sub('',s)
    if s!=o:
        open(f,'w',encoding='utf-8').write(s); changed[f]=1
print('files changed:',len(changed))
print('remaining word imgs:',sum(open(f,encoding='utf-8').read().count('src="img/') for f in glob.glob('*.html') if f!='credits.html'))
