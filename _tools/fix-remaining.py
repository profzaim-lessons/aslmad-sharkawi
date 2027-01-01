import re,glob,subprocess
TIF=re.compile(r'[\u2D30-\u2D7F]')
def g(t):
    m=TIF.search(t or ''); return m.group(0) if m else 'ⵣ'
# map img basename -> tifinagh word from committed words.html
old=subprocess.run(['git','show','HEAD:words.html'],capture_output=True,text=True).stdout
m={}
for mm in re.finditer(r'<div class="pic"><img src="img/([^"]+)\.jpg".*?<div class="t tif">(.*?)</div>',old,re.S):
    m.setdefault(mm.group(1),g(re.sub('<[^>]+>','',mm.group(2))))
print('map size',len(m))
# 1) lesson hero figures with photo
n=0
for f in glob.glob('lesson-*.html'):
    s=open(f,encoding='utf-8').read(); o=s
    def rep(mm):
        global n
        name=mm.group(1); cap=mm.group(2); gl=g(m.get(name,''))
        n+=1
        return '<figure class="hero-fig tile-fig"><div class="tile big"><span class="glyph">%s</span></div><figcaption>%s</figcaption></figure>'%(gl,cap)
    s=re.sub(r'<figure class="hero-fig"><img src="img/([^"]+)\.jpg"[^>]*><figcaption>(.*?)</figcaption></figure>',rep,s,flags=re.S)
    if s!=o: open(f,'w',encoding='utf-8').write(s)
print('lesson heroes replaced',n)
# 2) credits.html: drop photo thumbnails
s=open('credits.html',encoding='utf-8').read(); o=s
s=re.sub(r'<td><img src="img/[^"]*"[^>]*></td>','<td class="ph">—</td>',s)
if s!=o:
    s=s.replace('<p class="meta"><span data-i18n>الرسوم الأيقونية الصغيرة داخل الموقع من تصميمنا، وليست صورا خارجية.',
      '<p class="meta"><span data-i18n>لا يستعمل الموقع أي صورة فوتوغرافية: كل الرسوم أيقونات متجهية من تصميمنا. الجدول أسفله سجل للصور التي كانت مستعملة وأُزيلت من الواجهة.</span></p>\n<p class="meta"><span data-i18n>الرسوم الأيقونية الصغيرة داخل الموقع من تصميمنا، وليست صورا خارجية.')
    open('credits.html','w',encoding='utf-8').write(s)
print('credits imgs left',open('credits.html',encoding='utf-8').read().count('<td><img'))
