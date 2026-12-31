#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the «الوحدات» (explicit-teaching units) section of أنلماد تيس.

Source of truth: units-data.json  (content comes only from the official
e-tice Amazigh PPTX files and the 2021 curriculum — never invented here).

Pages produced:
  units.html              list of units
  unit-<n>.html           one unit: its lessons + its tests
  unit-<n>-lesson-<k>.html   lesson: objective, content, examples, words,
                             mind map (inline SVG), exercise, link to game
  unit-<n>-game-<k>.html  educational game (games2.js engine)
  tests.html              «الروائز» section (tests.js engine)

Usage:  python3 _tools/build-units.py [--data units-data.json] [--root .]
"""
import argparse
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://profzaim-lessons.github.io/aslmad-sharkawi"


def esc(s):
    return html.escape(str(s or ""), quote=True)


def shell(page_title, desc, path):
    """Head + header from lessons.html (same design, same nav) and the footer."""
    src = open(os.path.join(ROOT, "lessons.html"), encoding="utf-8").read()
    head, rest = src.split("<main>", 1)
    footer = "</main>" + rest.split("</main>", 1)[1]
    head = re.sub(r"<title>.*?</title>", "<title>%s</title>" % esc(page_title), head, flags=re.S)
    head = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + esc(desc) + m.group(2), head)
    head = re.sub(r'(<link rel="canonical" href=")[^"]*(")', lambda m: m.group(1) + SITE + "/" + path + m.group(2), head)
    head = re.sub(r'(<meta property="og:title" content=")[^"]*(")', lambda m: m.group(1) + esc(page_title) + m.group(2), head)
    head = re.sub(r'(<meta property="og:description" content=")[^"]*(")', lambda m: m.group(1) + esc(desc) + m.group(2), head)
    head = re.sub(r'(<meta property="og:url" content=")[^"]*(")', lambda m: m.group(1) + SITE + "/" + path + m.group(2), head)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>',
                  '<script type="application/ld+json">%s</script>' % json.dumps(
                      {"@context": "https://schema.org", "@type": "WebSite", "name": "أنلماد تيس",
                       "inLanguage": "ar", "url": SITE + "/" + path, "description": desc},
                      ensure_ascii=False), head, flags=re.S)
    return head, footer


PREFIX = ""
STATUS = ""


def prefix_links(out, prefix):
    """Rewrite the internal links of a generated page so a whole build can be
    emitted under a per-combination prefix (track x region)."""
    if not prefix:
        return out
    for name in ("units.html", "tests.html"):
        out = out.replace('"%s"' % name, '"%s%s"' % (prefix, name))
        out = out.replace('"%s#' % name, '"%s%s#' % (prefix, name))
    out = re.sub(r'"(unit-(\d+)(?:-(?:lesson|game)-\d+)?\.html)"', lambda m: '"%s%s"' % (prefix, m.group(1)), out)
    return out


def page(title, desc, path, main):
    head, footer = shell(title, desc, path)
    out = prefix_links(head + "<main>\n" + main.strip() + "\n" + footer, PREFIX)
    with open(os.path.join(ROOT, PREFIX + path), "w", encoding="utf-8") as f:
        f.write(out)
    return PREFIX + path


# ---------------------------------------------------------------- mind map
def mind_html(mind):
    """Readable, printable mind map: centre node on top, branches below."""
    if not (mind.get("branches") or []):
        return ""
    c_tif = esc(mind.get("center_tif") or "")
    c_ar = esc(mind.get("center_ar") or "")
    center = '<div class="mm-center">' + \
        ('<span class="mm-tif tif">%s</span>' % c_tif if c_tif else "") + \
        ('<span class="mm-ar">%s</span>' % c_ar if c_ar else "") + '</div>'
    branches = ""
    for b in mind["branches"]:
        items = "".join(
            '<li><span class="tif">%s</span><span>%s</span></li>'
            % (esc(i.get("tif")),
               esc(i.get("ar")) if (i.get("ar") or "").strip()
               else ('<span style="color:var(--muted);font-size:11px">ترجمة تحتاج مصدر</span>'
                     if len((i.get("tif") or "").strip()) > 2 and (b.get("ar") or "").strip() == "المفردات" else ''))
            for i in (b.get("items") or []))
        branches += ('<div class="mm-b"><div class="mm-h">'
                     + ('<span class="tif">%s</span>' % esc(b.get("tif")) if b.get("tif") else "")
                     + ('<span>%s</span>' % esc(b.get("ar")) if b.get("ar") else "")
                     + '</div>'
                     + ('<ul class="mm-items">%s</ul>' % items if items else "")
                     + '</div>')
    return '<div class="mm">%s<div class="mm-branches">%s</div></div>' % (center, branches)


# ---------------------------------------------------------------- pages
def word_card(w):
    img = w.get("img") or ""
    ar = (w.get("ar") or "").strip()
    pic = ('<img src="%s" alt="%s" loading="lazy" style="width:56px;height:56px;object-fit:cover;border-radius:10px">'
           % (esc(img), esc(ar))) if img else ""
    if ar:
        tail = '<div class="ar">%s</div><div class="meta" style="font-size:11px">%s</div>' % (
            esc(ar), esc(w.get("src") or ""))
    else:
        tail = ('<div class="ar" style="color:var(--muted);font-size:12px">ترجمة تحتاج مصدر</div>')
    return ('<div class="item">%s<div><div class="t tif">%s</div><div class="lat">%s</div>'
            '%s</div></div>'
            % (pic, esc(w.get("tif")), esc(w.get("l")), tail))


def quiz_block(ex):
    """One exercise item using the site's own data-quiz engine (instant feedback)."""
    q = ('<span class="tif" style="color:var(--accent)">%s</span>' % esc(ex.get("q_tif"))) if ex.get("q_tif") else ""
    head = ex.get("q_ar") or ""
    if q and head:
        head = "%s %s" % (esc(head), q)
    else:
        head = esc(head) + q
    opts = "".join('<button class="mini" data-ok="%s">%s</button>'
                   % ("True" if o.get("ok") else "False", esc(o.get("t")))
                   for o in ex.get("opts", []))
    return ('<div class="card" style="margin-bottom:10px"><h3 style="font-size:14px">%s</h3>'
            '<div class="row" data-quiz="%s">%s</div></div>' % (head, esc(ex.get("q_tif") or ex.get("q_ar")), opts))


def lesson_page(u, l, idx, lessons):
    n = u["n"]
    path = "unit-%d-lesson-%d.html" % (n, idx)
    title = "%s — %s %d" % (l.get("ar", ""), u.get("ar", ""), n)
    crumb = ('<p class="crumb"><a href="units.html">الوحدات</a> › <a href="unit-%d.html">الوحدة %d: %s</a> › الدرس %d</p>'
             % (n, n, esc(u.get("ar")), idx))
    tif = ('<div class="tif" style="color:var(--muted);font-size:19px">%s</div>' % esc(l.get("tif"))) if l.get("tif") else ""

    content = ""
    for c in l.get("content") or []:
        content += '<div class="card"><h3>%s</h3><p>%s</p></div>' % (esc(c.get("h")), esc(c.get("p")))

    examples = ""
    if l.get("examples"):
        rows = "".join('<div class="item"><div><div class="t tif">%s</div><div class="ar">%s</div></div></div>'
                       % (esc(e.get("tif")), esc(e.get("ar"))) for e in l["examples"])
        examples = '<h2>أمثلة</h2><div class="grid">%s</div>' % rows

    words = ""
    if l.get("words"):
        words = ('<h2>مفردات الدرس</h2><div class="grid">%s</div>'
                 % "".join(word_card(w) for w in l["words"]))

    summary = ""
    if l.get("summary"):
        summary = ('<h2>ملخص الدرس</h2><div class="card"><ul style="margin:0;padding-inline-start:20px">%s</ul></div>'
                   % "".join('<li>%s</li>' % esc(s) for s in l["summary"]))

    mind = ""
    if l.get("mind"):
        mind = ('<h2>الخطاطة الذهنية</h2><div class="card mind">%s</div>' % mind_html(l["mind"]))

    ex = ""
    if l.get("exercise"):
        ex = ('<h2>تمرين</h2><p class="meta">اختر الجواب الصحيح — التصحيح فوري.</p>%s'
              % "".join(quiz_block(e) for e in l["exercise"]))
    else:
        ex = ('<h2>تمرين</h2><div class="card"><p style="margin:0">تمارين هذا الدرس مؤجّلة: '
              'مفرداته ما زالت بلا ترجمة موثّقة، والتمارين لا تُبنى إلا على كلمات لها مصدر. '
              'ستُضاف بمجرّد توثيقها.</p></div>')

    game = ""
    if l.get("game"):
        game = ('<h2>لعبة الدرس</h2><p class="lede">لعبة تفاعلية على كلمات الدرس، بنتيجة وتقدّم وإعادة.</p>'
                '<p><a class="btn primary" href="unit-%d-game-%d.html">العب اللعبة</a></p>' % (n, idx))

    nav = '<div class="row" style="margin-top:26px">'
    if idx > 1:
        nav += '<a class="btn" href="unit-%d-lesson-%d.html">الدرس السابق</a>' % (n, idx - 1)
    if idx < len(lessons):
        nav += '<a class="btn" href="unit-%d-lesson-%d.html">الدرس التالي</a>' % (n, idx + 1)
    nav += '<a class="btn ghost" href="unit-%d.html">كل دروس الوحدة</a></div>' % n

    main = "\n".join([
        crumb,
        "<h1>%s</h1>" % esc(l.get("ar")),
        tif,
        '<p class="lede"><strong>هدف الدرس:</strong> %s</p>' % esc(l.get("obj")),
        content, examples, words, summary, mind, ex, game, nav,
    ])
    return page(title, l.get("obj") or title, path, main)


def game_page(u, l, idx):
    n = u["n"]
    path = "unit-%d-game-%d.html" % (n, idx)
    g = l.get("game") or {}
    qs = g.get("qs") or []
    if not qs:
        main = (
            '<p class="meta"><a href="units.html">الوحدات</a> › '
            '<a href="unit-%d.html">الوحدة %d</a> › '
            '<a href="unit-%d-lesson-%d.html">الدرس %d</a></p>'
            '<h1>لعبة الدرس %d: %s</h1>'
            '<div class="card"><p style="margin:0">اللعبة كتزيد من بعد ما توثّق المفردات: '
            'مفردات هذا الدرس ما زال ما عندها ترجمة موثّقة كافية باش تتبنى لعبة عليها.</p>'
            '<p style="margin:10px 0 0"><a class="btn ghost" href="unit-%d-lesson-%d.html">رجوع للدرس</a></p></div>'
            % (n, n, n, idx, idx, idx, esc(l.get("ar")), n, idx))
        return page("لعبة الدرس %d — %s" % (idx, u.get("ar", "")), l.get("obj") or "", path, main)
    main = """
<p class="meta"><a href="units.html">الوحدات</a> › <a href="unit-%d.html">الوحدة %d</a> › <a href="unit-%d-lesson-%d.html">الدرس %d</a></p>
<h1>لعبة الدرس %d: %s</h1>
<p class="lede">%s</p>
<div class="card gwrap">
  <div class="gbar"><span id="gprog">سؤال 1 من %d</span><span id="gscore">النتيجة: 0</span></div>
  <div id="gq" class="gq"></div>
  <div id="gopts" class="gopts"></div>
  <div id="gfb" class="qres" aria-live="polite"></div>
  <div class="gbar2"><button class="btn" id="gnext" hidden>السؤال التالي</button>
    <button class="btn ghost" id="grestart">إعادة من البداية</button>
    <a class="btn ghost" href="unit-%d-lesson-%d.html">الدرس</a></div>
</div>
<script>window.GAME=%s;</script>
<script src="games2.js"></script>
""" % (n, n, n, idx, idx, idx, esc(l.get("ar")), esc(l.get("obj")),
       len(qs), n, idx, json.dumps({"lesson": l.get("ar"), "qs": qs}, ensure_ascii=False))
    return page("لعبة الدرس %d — %s" % (idx, u.get("ar", "")), l.get("obj") or "", path, main)


def unit_page(u, all_units):
    n = u["n"]
    path = "unit-%d.html" % n
    lessons = u.get("lessons") or []
    cards = ""
    for i, l in enumerate(lessons, 1):
        cards += ('<a class="card link" href="unit-%d-lesson-%d.html">'
                  '<div class="meta">الدرس %d</div><h3>%s</h3>'
                  '<div class="tif" style="color:var(--muted);font-size:17px">%s</div>'
                  '<p>%s</p></a>' % (n, i, i, esc(l.get("ar")), esc(l.get("tif")), esc(l.get("obj"))))
    tests = u.get("tests") or []
    tbtn = ('<p><a class="btn primary" href="tests.html#t-%s">روائز الوحدة</a></p>' % esc(tests[0]["id"])) if tests else ""
    crumb = '<p class="crumb"><a href="units.html">الوحدات</a> › الوحدة %d</p>' % n
    main = """
%s
<h1>الوحدة %d: %s</h1>
<div class="tif" style="color:var(--accent);font-size:24px;margin-bottom:6px">%s</div>
<p class="lede">%s</p>
%s
<h2>الدروس</h2>
<div class="grid">%s</div>
%s
""" % (crumb, n, esc(u.get("ar")), esc(u.get("tif")), esc(u.get("note") or u.get("obj") or ""),
       tbtn, cards, "")
    return page("الوحدة %d: %s" % (n, u.get("ar", "")), u.get("note") or u.get("ar") or "", path, main)


def units_page(units):
    cards = ""
    for u in units:
        cnt = len(u.get("lessons") or [])
        cards += ('<a class="card link" href="unit-%d.html">'
                  '<div class="meta">الوحدة %d · %d درسا</div>'
                  '<h3>%s</h3><div class="tif" style="color:var(--accent);font-size:20px">%s</div>'
                  '<p>%s</p></a>' % (u["n"], u["n"], cnt, esc(u.get("ar")), esc(u.get("tif")), esc(u.get("note") or "")))
    main = """
<h1>الوحدات</h1>
<p class="lede">دروس اللغة الأمازيغية بالتعليم الصريح، مرتّبة في وحدات كما في البرنامج الرسمي: لكل وحدة دروسها، ولكل درس هدفه ومفرداته وخطاطته وتمارينه ولعبته، ثم روائز الوحدة.</p>
%s
<div class="grid">%s</div>
<p class="row" style="margin-top:22px"><a class="btn primary" href="tests.html">الروائز</a>
<a class="btn" href="lessons.html">الدروس حسب المستوى</a></p>
""" % (STATUS, cards)
    return page("الوحدات — أنلماد تيس", "وحدات التعليم الصريح للأمازيغية: دروس وتمارين وخطاطات وألعاب وروائز.", "units.html", main)


def tests_page(units):
    tests = []
    for u in units:
        for t in (u.get("tests") or []):
            tests.append({"id": t["id"], "unit": u["n"], "unit_ar": u.get("ar"), "unit_tif": u.get("tif"),
                          "title": t.get("title"), "qs": t.get("questions") or []})
    cards = ""
    for t in tests:
        cards += ('<div class="card test" id="t-%s" data-test="%s">'
                  '<div class="meta">الوحدة %d · %d أسئلة</div><h3>%s</h3>'
                  '<div class="tif" style="color:var(--muted)">%s</div>'
                  '<div class="row" style="margin-top:10px"><button class="btn primary" data-start>ابدأ الرائز</button>'
                  '<span class="meta" data-best></span></div>'
                  '<div class="tbody"></div></div>'
                  % (esc(t["id"]), esc(t["id"]), t["unit"], len(t["qs"]), esc(t["title"]),
                     esc(t["unit_tif"])))
    main = """
<h1>الروائز</h1>
<p class="lede">رائز لكل وحدة، مبني على أهداف الوحدة ومفرداتها. تصحيح فوري بعد كل سؤال، وفي النهاية نتيجة ونجوم.</p>
<div class="grid two">%s</div>
<script>window.TESTS=%s;</script>
<script src="tests.js"></script>
""" % (cards, json.dumps(tests, ensure_ascii=False))
    return page("الروائز — أنلماد تيس", "روائز وحدات التعليم الصريح للأمازيغية بتصحيح فوري ونجوم.", "tests.html", main)


def build_combos(combos):
    """One build per (track x region) combination, each under its own prefix."""
    global PREFIX
    made = []
    for c in combos:
        PREFIX = "u%d%s-" % (c["track"], (c.get("variant") or "")[:1].lower())
        units = c.get("units") or []
        for u in units:
            made.append(unit_page(u, units))
            for i, l in enumerate(u.get("lessons") or [], 1):
                made.append(lesson_page(u, l, i, u["lessons"]))
                if l.get("game"):
                    made.append(game_page(u, l, i))
        made.append(units_page(units))
        made.append(tests_page(units))
    PREFIX = ""
    made.append(combos_page(combos))
    return made


def combos_page(combos):
    """Index of every track x region combination."""
    rows = ""
    for c in combos:
        pre = "u%d%s-" % (c["track"], (c.get("variant") or "")[:1].lower())
        u = (c.get("units") or [{}])[0]
        st = c.get("stats") or {}
        rows += ('<a class="card link" href="%sunits.html"><div class="meta">%s</div>'
                 '<h3>%s</h3><div class="tif" style="color:var(--accent);font-size:20px">%s</div>'
                 '<p>%d حصة · %d كلمة</p></a>'
                 % (pre, esc(c.get("label_ar") or ""), esc(u.get("ar") or ""), esc(u.get("tif") or ""),
                    st.get("sessions", 0), st.get("words", 0)))
    main = ('<h1>الوحدات</h1><p class="lede">اختر المسار والجهة.</p>%s<div class="grid">%s</div>' % (STATUS, rows))
    return page("الوحدات — أنلماد تيس", "وحدات التعليم الصريح: مسارات وجهات.", "units.html", main)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default=os.path.join(ROOT, "units-data.json"))
    args = ap.parse_args()
    data = json.load(open(args.data, encoding="utf-8"))
    made = []
    if data.get("combos"):
        global STATUS
        allw, src = set(), set()
        for c in data["combos"]:
            for u in c.get("units") or []:
                for l in u.get("lessons") or []:
                    for w in l.get("words") or []:
                        t = (w.get("tif") or "").strip()
                        if not t:
                            continue
                        allw.add(t)
                        if (w.get("ar") or "").strip() and w.get("src"):
                            src.add(t)
        STATUS = ('<div class="card" style="border-inline-start:3px solid var(--accent)">'
                  '<p style="margin:0"><strong>حالة الترجمة:</strong> %d كلمة من %d لها ترجمة عربية موثّقة '
                  '(المعجم المدرسي — IRCAM، ومعجم التطبيق). الكلمات الباقية مكتوبة بالتيفيناغ ومعلّمة '
                  '«ترجمة تحتاج مصدر»: لم تُترجم هنا لأن المصدر الرسمي لا يغطيها، والتمارين والألعاب '
                  'لا تستعمل إلا الكلمات الموثّقة.</p></div>'
                  % (len(src), len(allw)))
        made = build_combos(data["combos"])
        print("built %d pages" % len(made))
        for m in made:
            print("  " + m)
        return
    units = data.get("units") or []
    for u in units:
        made.append(unit_page(u, units))
        for i, l in enumerate(u.get("lessons") or [], 1):
            made.append(lesson_page(u, l, i, u["lessons"]))
            if l.get("game"):
                made.append(game_page(u, l, i))
    made.append(units_page(units))
    made.append(tests_page(units))
    print("built %d pages" % len(made))
    for m in made:
        print("  " + m)


if __name__ == "__main__":
    main()
