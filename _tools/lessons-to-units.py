# -*- coding: utf-8 -*-
"""lessons.json  ->  units-data.json (combos schema) for _tools/build-units.py"""
import json
L = json.load(open('lessons.json', encoding='utf-8'))
VAR_AR = {'CENTRE': 'الجهة الوسطى', 'NORD': 'جهة الشمال', 'SUD': 'جهة الجنوب', 'STAND': 'نسخة موحّدة'}
out = {'_about': 'محتوى الوحدات من ملفات e-tice الرسمية (التعليم الصريح 2026-2027). كل كلمة بلا مصدر عربي '
                 'كتبقى فارغة ومعلّمة بـ needs_source حتى تجي الترجمة الموثقة.',
       'level': 1, 'combos': []}
for c in L['combos']:
    lessons = []
    for i, s in enumerate(c['sessions'], 1):
        words = [{'tif': w['tif'], 'ar': w['ar'], 'needs_source': not bool(w['ar'])} for w in s['words']]
        acts = [x for x in (s['listening'], s['reading'], s['writing']) if x]
        mind_items = [{'tif': w['tif'], 'ar': w['ar']} for w in s['words']]
        lessons.append({
            'tif': 'ⵜⵉⵔⵎⵜ %d' % i,
            'ar': 'الحصة %d (الأسبوع %d · الحصة %d)' % (i, s['week'], s['session']),
            'obj': s['objectives'] or '، '.join(acts) or '',
            'words': words,
            'mind': {'center_tif': c['unit'] or '', 'center_ar': '',
                     'branches': [
                         {'tif': 'ⴰⵙⴽⴽⵉⵍ', 'ar': 'الحرف', 'items': [{'tif': s['letter'] or '', 'ar': ''}]},
                         {'tif': 'ⴰⵎⴰⵡⴰⵍ', 'ar': 'المفردات', 'items': mind_items},
                         {'tif': 'ⵜⵉⵔⵎⵜ', 'ar': 'الأنشطة', 'items': [{'tif': a[:80], 'ar': ''} for a in acts]},
                     ]},
            'source': s['source'],
        })
    out['combos'].append({
        'track': c['track'], 'variant': c['variant'],
        'label_ar': 'أساكا %d · %s' % (c['track'], VAR_AR.get(c['variant'], c['variant'])),
        'stats': c['stats'],
        'units': [{'n': 1, 'tif': c['unit'] or '', 'ar': 'الوحدة 1',
                   'note': (c['domain'] or ''), 'lessons': lessons, 'tests': []}],
    })
json.dump(out, open('/workspace/aslmad-sharkawi/units-data.json', 'w'), ensure_ascii=False, indent=1)
print('combos', len(out['combos']), 'lessons', sum(len(c['units'][0]['lessons']) for c in out['combos']))
