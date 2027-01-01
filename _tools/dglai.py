#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Look up words in DGLAi (tal.ircam.ma) and record Tifinagh + Latin + FR + AR + source URL."""
import json, re, subprocess, sys, time, unicodedata

UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36'
BASE = 'https://tal.ircam.ma/dglai'

def curl(args):
    r = subprocess.run(['curl', '-sk', '--max-time', '40', '-A', UA] + args,
                       capture_output=True)
    return r.stdout.decode('utf-8', 'ignore')

def autocomplete(term):
    out = curl(['-H', 'X-Requested-With: XMLHttpRequest',
                '-H', 'Referer: %s/' % BASE,
                '-X', 'POST', BASE + '/search/newautocomplete',
                '--data-urlencode', 'search=%s' % term, '--data', 'e=0'])
    try:
        return json.loads(out)
    except Exception:
        return []

TIF = re.compile(r'[\u2d30-\u2d7f]')

def entry(entry_id, lexie):
    url = '%s/search/lexie/%s/%s/0/0' % (BASE, entry_id, lexie.replace(' ', '%20'))
    html = curl([url])
    body = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', html, flags=re.S)
    txt = re.sub(r'<[^>]+>', '\n', body)
    lines = [l.strip() for l in txt.split('\n') if l.strip()]
    # cut everything from "Mot du jour" (it belongs to the next entry)
    for i, l in enumerate(lines):
        if l.startswith('Mot du jour'):
            lines = lines[:i]
            break
    head = None
    for i, l in enumerate(lines):
        if TIF.search(l):
            head = l
            start = i
            break
    if not head:
        return None
    latin = ''
    for l in lines[start + 1:start + 6]:
        m = re.match(r'^\[(.+?)\]$', l)
        if m:
            latin = m.group(1)
            break
    # first FR / AR gloss after "Sens et équivalents"
    fr = ar = ''
    try:
        k = next(i for i, l in enumerate(lines) if l.startswith('Sens et'))
        for i in range(k, min(k + 14, len(lines) - 1)):
            if lines[i] == 'FR' and not fr:
                fr = lines[i + 1]
            if lines[i] == 'ع' and not ar:
                ar = lines[i + 1]
            if fr and ar:
                break
    except StopIteration:
        pass
    return {'tif': head, 'lat': latin, 'fr': fr, 'ar': ar, 'url': url}

if __name__ == '__main__':
    terms = sys.argv[1:]
    for t in terms:
        cands = autocomplete(t)
        if not cands:
            print(json.dumps({'q': t, 'error': 'no candidate'}, ensure_ascii=False))
            continue
        c = cands[0]
        e = entry(c['id'], c['lexie'])
        rec = {'q': t, 'cand': c['value'], 'lexie': c['lexie'], 'id': c['id']}
        rec.update(e or {})
        print(json.dumps(rec, ensure_ascii=False))
        time.sleep(0.3)
