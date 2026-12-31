#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fill exercises / games / unit tests from words that have a DOCUMENTED Arabic
translation only (words with an `ar` and a `src`). No translation is invented:
a word without source never appears as an option, a question or an answer.

Run after lessons-to-units.py, before build-units.py.
"""
import json, os, random, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "units-data.json")


def sourced(lesson):
    return [w for w in (lesson.get("words") or []) if (w.get("ar") or "").strip() and w.get("src")]


def pool(combos, c):
    """All documented words of one combination (for distractors)."""
    out = []
    for u in c.get("units") or []:
        for l in u.get("lessons") or []:
            for w in sourced(l):
                if w["ar"] not in out:
                    out.append(w["ar"])
    return out


def opts_for(word, others, n=2):
    cand = [a for a in others if a != word["ar"]]
    rnd = random.Random(word["tif"] + word["ar"])
    rnd.shuffle(cand)
    picks = cand[:n]
    opts = [{"t": word["ar"], "ok": True}] + [{"t": a, "ok": False} for a in picks]
    rnd.shuffle(opts)
    return opts


def main():
    data = json.load(open(DATA, encoding="utf-8"))
    stats = {"lessons_with_words": 0, "exercises": 0, "games": 0, "tests": 0}
    for c in data["combos"]:
        pool_ar = pool(data["combos"], c)
        for u in c.get("units") or []:
            unit_words = []
            for i, l in enumerate(u.get("lessons") or [], 1):
                sw = sourced(l)
                if sw:
                    stats["lessons_with_words"] += 1
                unit_words.extend(sw)
                # ---- exercise: word -> Arabic (needs at least 2 documented words in the lesson)
                if len(sw) >= 2:
                    ex = []
                    for w in sw[:4]:
                        ex.append({"q_ar": "ما معنى هذه الكلمة؟", "q_tif": w["tif"],
                                   "opts": opts_for(w, pool_ar, 2)})
                    l["exercise"] = ex
                    stats["exercises"] += 1
                else:
                    l.pop("exercise", None)
                # ---- game: Arabic -> Tifinagh (needs at least 2 documented words)
                if len(sw) >= 2:
                    qs = []
                    for w in sw[:6]:
                        cand = [x for x in pool_ar if x != w["ar"]]
                        rnd = random.Random("g" + w["tif"])
                        rnd.shuffle(cand)
                        others = [x for x in (l.get("words") or []) if (x.get("ar") or "").strip() and x["ar"] != w["ar"]]
                        picks = [x["tif"] for x in others[:2]]
                        for a in cand:
                            if len(picks) >= 2:
                                break
                            tif = next((x["tif"] for x in (l.get("words") or []) if (x.get("ar") or "") == a), None)
                        o = [{"t": w["tif"], "ok": True}]
                        for x in (l.get("words") or []):
                            if len(o) >= 3:
                                break
                            if (x.get("ar") or "").strip() and x["ar"] != w["ar"]:
                                o.append({"t": x["tif"], "ok": False})
                        if len(o) < 2:
                            continue
                        rnd.shuffle(o)
                        qs.append({"type": "mc", "ar": "اختر الكلمة التي تعني «%s»" % w["ar"], "opts": o})
                    if qs:
                        l["game"] = {"qs": qs}
                        stats["games"] += 1
                elif sw and any((w.get("tif") or "").strip() in {"ⵍⵍⵉ", "ⴰⵎ", "ⴰⵚⵉⴹⵓⴹ"} for w in (l.get("words") or [])):
                    # the lesson had a game before its word list was cleaned: keep the
                    # page, with a plain notice instead of questions
                    l["game"] = {"qs": []}
                else:
                    l.pop("game", None)
            # ---- unit test from every documented word of the unit
            seen, tw = set(), []
            for w in unit_words:
                if w["tif"] not in seen:
                    seen.add(w["tif"]); tw.append(w)
            if len(tw) >= 3:
                qs = []
                for w in tw[:10]:
                    o = opts_for(w, pool_ar, min(3, max(1, len(pool_ar) - 1)))
                    if len(o) < 2:
                        continue
                    qs.append({"q": 'ما معنى <span class="tif">%s</span>؟' % w["tif"], "opts": o})
                if qs:
                    pre = "u%d%s" % (c["track"], (c.get("variant") or "")[:1].lower())
                    u["tests"] = [{"id": "%s-t%d" % (pre, u["n"]),
                                   "title": "رائز الوحدة %d — %s" % (u["n"], u.get("ar") or ""),
                                   "questions": qs}]
                    stats["tests"] += 1
            else:
                u.pop("tests", None)
        # recompute stats
        tot = miss = 0
        for u in c.get("units") or []:
            for l in u.get("lessons") or []:
                for w in l.get("words") or []:
                    tot += 1
                    if w.get("needs_source") or not (w.get("ar") or "").strip():
                        miss += 1
        c["stats"]["words"] = tot
        c["stats"]["words_without_source"] = miss
    json.dump(data, open(DATA, "w"), ensure_ascii=False, indent=1)
    print(stats)


if __name__ == "__main__":
    main()
