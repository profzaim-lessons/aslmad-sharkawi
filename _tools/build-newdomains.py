# -*- coding: utf-8 -*-
"""Build the 10 new word-domain pages + the manners section from the DGLAi lookups."""
import json, re

D = json.load(open('/tmp/dglai.json'))
Q2 = json.load(open('/tmp/q2.json'))
TPL = open('words.html', encoding='utf-8').read()
HEAD = TPL[:TPL.find('<main>')]
TAIL = TPL[TPL.find('</main>'):]
BASE = 'https://profzaim-lessons.github.io/aslmad-sharkawi/'

NAMES = {
    'metiers': ('المهن', 'أسماء المهن والحرف'),
    'transport': ('وسائل النقل', 'وسائل النقل والطرق'),
    'meteo': ('الطقس', 'كلمات الطقس والفصول'),
    'couleurs': ('الألوان', 'أسماء الألوان'),
    'nombres': ('الأرقام', 'الأعداد من واحد إلى عشرة'),
    'jours': ('الأيام والشهور', 'أيام الأسبوع والشهور'),
    'ecolelieux': ('أماكن المدرسة', 'أماكن وأدوات المدرسة'),
    'vetements': ('الملابس', 'أسماء الملابس'),
    'sante': ('الصحة', 'كلمات الصحة والجسم'),
    'sport': ('الرياضة', 'كلمات الرياضة واللعب'),
}
DROP = {('couleurs', 'vert'), ('couleurs', 'bleu'),
        ('sante', 'santé'), ('sante', 'médicament'),
        ('sport', 'ballon'), ('sport', 'course')}
# words whose DGLAi gloss is right but the concept key differs
FIXED = {('ecolelieux', 'cour'): None, ('ecolelieux', 'élève'): None}

def head_for(title, desc, fn):
    h = HEAD
    h = re.sub(r'<title>.*?</title>', '<title>%s</title>' % title, h, count=1, flags=re.S)
    h = re.sub(r'<meta name="description" content="[^"]*">',
               '<meta name="description" content="%s">' % desc, h, count=1)
    h = re.sub(r'<link rel="canonical" href="[^"]*">',
               '<link rel="canonical" href="%s%s">' % (BASE, fn), h, count=1)
    h = re.sub(r'<meta property="og:title" content="[^"]*">',
               '<meta property="og:title" content="%s">' % title, h, count=1)
    h = re.sub(r'<meta property="og:description" content="[^"]*">',
               '<meta property="og:description" content="%s">' % desc, h, count=1)
    h = re.sub(r'<meta property="og:url" content="[^"]*">',
               '<meta property="og:url" content="%s%s">' % (BASE, fn), h, count=1)
    return h

def tile(w):
    return ('<div class="item" style="cursor:default;grid-template-columns:1fr">'
            '<div><div class="t tif">%s</div><div class="lat">%s</div>'
            '<div class="ar"><span data-i18n>%s</span></div><div class="fr">%s</div>'
            '<div class="meta" style="margin-top:4px"><a href="%s" rel="noopener">DGLAi</a></div>'
            '</div></div>') % (w['tif'], w.get('lat', ''), w.get('ar', ''), w.get('fr', ''), w['url'])

def words_of(slug):
    out = []
    for k, v in D.get(slug, {}).items():
        if (slug, k) in DROP or not v.get('tif'):
            continue
        out.append(v)
    return out

def page(slug, words, fn, title, desc, lede):
    name = NAMES[slug][0]
    body = ''.join(tile(w) for w in words)
    main = (
        '<main>'
        '<p class="meta"><a href="words.html">الكلمات</a> / <span>%s</span></p>'
        '<h1>%s</h1><p class="lede">%d <span data-i18n>%s</span></p>'
        '<p class="meta">كل كلمة من المعجم العام للغة الأمازيغية (DGLAi — IRCAM)، وحداها رابط مدخلها.</p>'
        '<div class="items">%s</div>'
        '<p class="meta" style="margin-top:16px"><a href="words.html">رجوع إلى المجالات</a></p>'
        '</main>'
    ) % (name, name, len(words), lede, body)
    open(fn, 'w', encoding='utf-8').write(head_for(title, desc, fn) + main + TAIL)
    return len(words)

counts = {}
for slug, (name, lede) in NAMES.items():
    words = words_of(slug)
    fn = 'majal-%s.html' % slug
    counts[slug] = page(slug, words, fn, '%s — الكلمات — أنلماد تيس' % name,
                        '%s: %d كلمة أمازيغية بتيفيناغ واللاتينية والعربية والفرنسية، من المعجم العام DGLAi.' % (name, len(words)),
                        lede)
    print('wrote', fn, counts[slug])

# ---------------- manners section ----------------
ADAB = []
for k, v in D.get('adab', {}).items():
    if v.get('tif'):
        ADAB.append(v)
for q, v in Q2.items():
    if v.get('tif') and v['tif'] not in [a['tif'] for a in ADAB]:
        ADAB.append(v)
print('adab words', len(ADAB))
body = ''.join(tile(w) for w in ADAB)
main = (
    '<main>'
    '<h1>آداب وأخلاق وتواصل</h1>'
    '<p class="lede">%d <span data-i18n>كلمة وعبارة كيستعملها التلميذ فالتواصل: التحية، الطلب، الشكر، الاعتذار، الوداع، الاحترام والمساعدة — بتيفيناغ واللاتينية والعربية والفرنسية.</span></p>'
    '<p class="meta">كل كلمة من المعجم العام للغة الأمازيغية (DGLAi — IRCAM)، وحداها رابط مدخلها.</p>'
    '<div class="items">%s</div>'
    '<p class="meta" style="margin-top:16px"><a href="words.html">رجوع إلى المجالات</a></p>'
    '</main>'
) % (len(ADAB), body)
open('adab.html', 'w', encoding='utf-8').write(
    head_for('آداب وأخلاق وتواصل — أنلماد تيس',
             'كلمات الآداب والتواصل بالأمازيغية: التحية، الطلب، الشكر، الاعتذار والوداع، من المعجم العام DGLAi.',
             'adab.html') + main + TAIL)
print('wrote adab.html', len(ADAB))

# ---------------- words.html: add the 10 cards ----------------
s = open('words.html', encoding='utf-8').read()
cards = []
for slug, (name, _l) in NAMES.items():
    fn = 'majal-%s.html' % slug
    if fn in s:
        continue
    cards.append('<a class="card link" href="%s"><h2 style="margin:0 0 6px">%s</h2>'
                 '<p class="meta">%d <span data-i18n>كلمة</span></p>'
                 '<p><span data-i18n>افتح المجال</span> ←</p></a>' % (fn, name, counts[slug]))
if cards:
    s = s.replace('</div>\n</main>', ''.join(cards) + '</div>\n</main>', 1)
    if ''.join(cards) not in s:
        s = re.sub(r'(<div class="grid">)(.*?)(</div>)',
                   lambda m: m.group(1) + m.group(2) + ''.join(cards) + m.group(3), s, count=1, flags=re.S)
    open('words.html', 'w', encoding='utf-8').write(s)
print('cards added', len(cards), 'total cards', s.count('class="card link"'))
