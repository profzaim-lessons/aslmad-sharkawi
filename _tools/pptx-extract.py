#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Extract structured text from an official e-tice Amazigh explicit-teaching PPTX.

The decks are the source of truth; this tool only pulls their text out in order
so a lesson page can be filled from it. It never adds, translates or rewrites.

Usage: python3 _tools/pptx-extract.py FILE.pptx [--json out.json]
"""
import json
import re
import sys
import zipfile


def slide_texts(path):
    z = zipfile.ZipFile(path)
    names = [n for n in z.namelist() if re.match(r"ppt/slides/slide\d+\.xml$", n)]
    names.sort(key=lambda n: int(re.findall(r"\d+", n)[0]))
    out = []
    for n in names:
        xml = z.read(n).decode("utf-8", "replace")
        runs = re.findall(r"<a:t>([^<]*)</a:t>", xml)
        out.append([r.strip() for r in runs if r.strip()])
    return out


def main():
    src = sys.argv[1]
    slides = slide_texts(src)
    data = {"file": src.split("/")[-1], "slides": len(slides), "title": slides[0] if slides else [],
            "outline": []}
    for i, s in enumerate(slides, 1):
        line = " | ".join(s)
        if re.search(r"ⵉⴳⵔ|ⴰⴳⵣⵣⵓⵎ|ⵜⵉⴽⵍⵉ|ⵉⵎⴰⵍⴰⵙⵙ|ⵜⵉⵔⵎⵜ|ⴰⵙⵖⵉⵡⵙ|ⴰⵙⵓⴷⵙ", line):
            data["outline"].append({"slide": i, "text": line})
    if "--json" in sys.argv:
        out = sys.argv[sys.argv.index("--json") + 1]
        json.dump(data, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("wrote", out, "slides", len(slides), "outline", len(data["outline"]))
    else:
        for o in data["outline"]:
            print(o["slide"], o["text"][:400])


if __name__ == "__main__":
    main()
