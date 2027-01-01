# -*- coding: utf-8 -*-
"""Split the 206-word list into 11 domain pages and turn words.html into a domains index.

words.html keeps its head, nav, hero and footer; only <main> changes.
Every word keeps its existing word-NNN.html link and its tile.
"""
import re, io

S = open('words.html', encoding='utf-8').read()
head = S[:S.find('<main>')]
tail = S[S.find('</main>'):]
inner = S[S.find('<main>') + 6:S.find('</main>')]

h1 = re.search(r'<h1>.*?</h1>', inner, re.S).group(0)
lede = re.search(r'<p class="lede">.*?</p>', inner, re.S).group(0)
hero = re.search(r'<figure class="hero-fig">.*?</figure>', inner, re.S).group(0)
note = re.search(r'<p class="meta"><span data-i18n>كل الرسوم.*?</p>', inner, re.S).group(0)
filterblk = re.search(r'<div class="card" style="display:flex.*?</div>', inner, re.S).group(0)
wnone = re.search(r'<p class="meta" id="wnone".*?</p>', inner, re.S).group(0)
script = inner[inner.find('<script>'):inner.find('</script>') + 9]

SEC_RE = re.compile(r'<section class="wgrp" data-th="([^"]+)">(.*?)</section>', re.S)
sections = SEC_RE.findall(inner)
assert len(sections) == 11, len(sections)

def set_head(h, title, desc, url):
    h = re.sub(r'<title>.*?</title>', '<title>%s</title>' % title, h, count=1, flags=re.S)
    h = re.sub(r'<meta name="description" content="[^"]*">',
               '<meta name="description" content="%s">' % desc, h, count=1)
    h = re.sub(r'<link rel="canonical" href="[^"]*">',
               '<link rel="canonical" href="https://profzaim-lessons.github.io/aslmad-sharkawi/%s">' % url, h, count=1)
    h = re.sub(r'<meta property="og:title" content="[^"]*">',
               '<meta property="og:title" content="%s">' % title, h, count=1)
    h = re.sub(r'<meta property="og:description" content="[^"]*">',
               '<meta property="og:description" content="%s">' % desc, h, count=1)
    h = re.sub(r'<meta property="og:url" content="[^"]*">',
               '<meta property="og:url" content="https://profzaim-lessons.github.io/aslmad-sharkawi/%s">' % url, h, count=1)
    return h

pages = []
for slug, body in sections:
    m = re.search(r'<h2 id="[^"]*"><span data-i18n>([^<]+)</span>\s*<span class="meta">\((\d+)\)</span></h2>', body)
    name, count = m.group(1), int(m.group(2))
    body_no_h2 = re.sub(r'<h2 id="[^"]*">.*?</h2>', '', body, count=1, flags=re.S)
    fn = 'majal-%s.html' % slug
    desc = '%s كلمة أمازيغية في مجال %s، بتيفيناغ والكتابة اللاتينية والمعنى بالعربية والفرنسية.' % (count, name)
    h = set_head(head, '%s — الكلمات — أنلماد تيس' % name, desc, fn)
    main = (
        '<main>'
        '<p class="meta"><a href="words.html"><span data-i18n>كل المجالات</span></a> / <span data-i18n>%s</span></p>'
        '<h1><span data-i18n>%s</span></h1>'
        '<p class="lede">%d <span data-i18n>كلمة في هذا المجال — تيفيناغ والكتابة اللاتينية والعربية والفرنسية.</span></p>'
        '%s'
        '<div id="wlist"><section class="wgrp" data-th="%s">%s</section></div>'
        '%s%s'
        '</main>'
    ) % (name, name, count, '', slug, body_no_h2, wnone, script)
    open(fn, 'w', encoding='utf-8').write(h + main + tail)
    pages.append((slug, name, count, fn))
    print('wrote', fn, name, count)

# ---- words.html becomes the domains index ----
cards = []
for slug, name, count, fn in pages:
    cards.append(
        '<a class="card link" href="%s"><h2 style="margin:0 0 6px">%s</h2>'
        '<p class="meta">%d <span data-i18n>كلمة</span></p>'
        '<p><span data-i18n>افتح المجال</span> ←</p></a>' % (fn, name, count)
    )
new_main = (
    '<main>'
    '<h1><span data-i18n>الكلمات</span></h1>'
    '<p class="lede">206 <span data-i18n>كلمة أمازيغية موزّعة على 11 مجالا. اختر مجالا لتفتح كلماته: كل كلمة بتيفيناغ والكتابة اللاتينية وبالمعنى بالعربية والفرنسية.</span></p>'
    '%s'
    '<div class="grid">%s</div>'
    '</main>'
) % (hero, ''.join(cards))
open('words.html', 'w', encoding='utf-8').write(head + new_main + tail)
print('rewrote words.html with', len(cards), 'domain cards')
