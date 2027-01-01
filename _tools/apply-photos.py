# -*- coding: utf-8 -*-
"""Put the 10 real photographs into the slots that used to hold flat icons.
Layout is untouched: same <figure class="hero-fig"> and same <div class="thumb"> boxes.
"""
import re, sys

ALT = {
    'home-hero': 'فناء مدرسة مغربية بالزليج وشجرة زيتون',
    'card-lessons': 'قسم دراسي فارغ بسبورة خضراء ونوافذ مشمّسة',
    'card-letters': 'لوح خشبي مكتوب بحروف تيفيناغ مع قلم قصب ومحبرة نحاسية',
    'card-words': 'معجم مفتوح بحروف تيفيناغ والعربية وكتب مرصوصة',
    'card-stories': 'زاوية رياض مغربية بالوسائد والفانوس وأتاي بالنعناع',
    'card-pupil': 'دفتر تلميذ وأقلام ملونة ومسطرة على طاولة خشبية',
    'hero-madrasa': 'داخل مدرسة قرآنية تقليدية بلوحات خشبية وسقف منقوش',
    'hero-souk': 'زقاق سوق مغربي بالنحاس والسلال والجلد',
    'hero-classe': 'قسم دراسي بتلاميذ من الخلف وأستاذة على السبورة',
    'hero-about': 'فناء رياض مغربي بالزليج والنافورة وشجر البرتقال',
}

def hero_fig(name, eager=False):
    attrs = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    return ('<figure class="hero-fig"><img src="img/%s.jpg" alt="%s" width="1600" height="900" %s></figure>'
            % (name, ALT[name], attrs))

def card_thumb(name):
    return ('<div class="thumb"><img src="img/%s.jpg" alt="%s" width="1600" height="900" '
            'loading="lazy" decoding="async"></div>' % (name, ALT[name]))

HERO_RE = re.compile(r'<figure class="hero-fig tile-fig"><div class="tile big"><svg class="hi".*?</svg></div></figure>', re.S)

# ---- 1. home page: hero + five section cards ----
s = open('index.html', encoding='utf-8').read()
s, n = HERO_RE.subn(hero_fig('home-hero', eager=True), s, count=1)
print('index hero replaced:', n)

CARD_PHOTO = {
    'lessons.html': 'card-lessons',
    'letters.html': 'card-letters',
    'words.html': 'card-words',
    'stories.html': 'card-stories',
    'pupil.html': 'card-pupil',
}
THUMB_RE = re.compile(r'<div class="thumb tile"><svg class="ti".*?</svg></div>', re.S)
ICO_RE = re.compile(r'<div class="ico"><svg class="ci".*?</svg></div>', re.S)

for href, photo in CARD_PHOTO.items():
    m = re.search(r'<a class="card link"[^>]*href="%s">' % re.escape(href), s)
    if not m:
        print('CARD NOT FOUND', href)
        continue
    start = m.start()
    end = s.find('</a>', start)
    block = s[start:end]
    nb, ct = THUMB_RE.subn(card_thumb(photo), block, count=1)
    nb, ci = ICO_RE.subn('', nb, count=1)
    s = s[:start] + nb + s[end:]
    print('card', href, 'thumb', ct, 'ico removed', ci)

open('index.html', 'w', encoding='utf-8').write(s)

# ---- 2. section pages: hero photo ----
PAGE_HERO = {
    'lessons.html': 'hero-madrasa',
    'words.html': 'hero-souk',
    'pupil.html': 'hero-classe',
    'about.html': 'hero-about',
}
for page, photo in PAGE_HERO.items():
    t = open(page, encoding='utf-8').read()
    t2, c = HERO_RE.subn(hero_fig(photo, eager=True), t, count=1)
    if c:
        open(page, 'w', encoding='utf-8').write(t2)
    print(page, 'hero', c)
