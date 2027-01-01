# -*- coding: utf-8 -*-
"""Batch D: verbs and actions (part 1)."""
from woricons import T, TD, TL, I, ID, A, AD, C, R, G, SH, sh, W

W["correct"] = sh() + (
 '<circle cx="48" cy="46" r="28" fill="%s"/>'
 '<path d="M34 46l10 10 20-22" stroke="%s" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
 '<circle cx="48" cy="46" r="34" fill="none" stroke="%s" stroke-width="3" opacity=".45"/>'
) % (TD, C, T)

W["amer"] = sh() + (
 '<circle cx="44" cy="44" r="26" fill="%s"/>'
 '<circle cx="44" cy="44" r="20" fill="%s" opacity=".95"/>'
 '<path d="M44 24v40M24 44h40M30 30l28 28M58 30 30 58" stroke="%s" stroke-width="3" opacity=".8"/>'
 '<path d="M70 20c8 6 8 16 0 22" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round" opacity=".7"/>'
) % (AD, A, C, TD)

W["laver"] = sh() + (
 '<path d="M26 46c0-8 7-14 15-14s15 6 15 14v10H26z" fill="%s"/>'
 '<path d="M56 46c0-8 7-14 15-14s15 6 15 14v10H56z" fill="%s"/>'
 '<path d="M34 22c3 6-3 8 0 14M46 18c3 6-3 8 0 14M64 22c3 6-3 8 0 14" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round" opacity=".85"/>'
 '<path d="M12 70h72" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
) % (T, TD, TL, TD)

W["demander"] = sh() + (
 '<path d="M14 22h56a8 8 0 0 1 8 8v22a8 8 0 0 1-8 8H40l-14 12v-12h-12a8 8 0 0 1-8-8V30a8 8 0 0 1 8-8z" fill="%s"/>'
 '<path d="M42 34c0-5 4-8 9-8s9 4 9 8-6 5-6 10" stroke="%s" stroke-width="5" fill="none" stroke-linecap="round"/>'
 '<circle cx="45" cy="52" r="3.2" fill="%s"/>'
) % (TD, C, C)

W["respirer"] = sh() + (
 '<path d="M34 22c10 0 14 8 14 16 0 10-6 16-6 24 0 6 4 10 10 10" stroke="%s" stroke-width="7" fill="none" stroke-linecap="round"/>'
 '<circle cx="30" cy="46" r="5" fill="%s" opacity=".7"/>'
 '<path d="M64 34c6 0 10 4 10 10M64 48c8 0 14 5 14 12M64 62c6 0 10 4 10 9" stroke="%s" stroke-width="5" fill="none" stroke-linecap="round"/>'
) % (T, TL, I)

W["cuisiner"] = sh() + (
 '<rect x="14" y="44" width="60" height="30" rx="8" fill="%s"/>'
 '<path d="M8 44h72" stroke="%s" stroke-width="7" stroke-linecap="round"/>'
 '<path d="M30 20c4 6-4 8 0 14M48 16c4 6-4 8 0 14M66 20c4 6-4 8 0 14" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round" opacity=".85"/>'
 '<circle cx="84" cy="56" r="6" fill="%s"/>'
) % (TD, T, C, A)

W["levers"] = sh() + (
 '<circle cx="40" cy="26" r="10" fill="%s"/>'
 '<path d="M30 42h20l4 22H26z" fill="%s"/>'
 '<path d="M34 64v18M46 64v18" stroke="%s" stroke-width="7" stroke-linecap="round"/>'
 '<path d="M70 66V28" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
 '<path d="M60 38l10-12 10 12" stroke="%s" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
) % (T, TD, TD, A, A)

W["courir"] = sh() + (
 '<path d="M20 70c0-12 10-20 24-20 10 0 16 4 22 10l14 4-4 8H52c-4 0-6 2-6 6v6H28z" fill="%s"/>'
 '<path d="M30 62h22M36 76h20" stroke="%s" stroke-width="4" opacity=".8"/>'
 '<path d="M6 30h20M2 44h22M8 58h16" stroke="%s" stroke-width="5" stroke-linecap="round" opacity=".85"/>'
) % (TD, C, A)

W["chaud"] = sh() + (
 '<rect x="18" y="18" width="16" height="46" rx="8" fill="%s" opacity=".45"/>'
 '<rect x="22" y="34" width="8" height="34" rx="4" fill="%s"/>'
 '<circle cx="26" cy="68" r="10" fill="%s"/>'
 '<path d="M60 34c-8 10 4 14-2 24 12-4 14-16 8-24 6 2 8 10 8 16 0 12-10 20-20 20s-18-8-18-18c0-12 10-18 12-30 2 8 6 10 12 12z" fill="%s" transform="translate(0,-8) scale(.86) translate(6,10)"/>'
) % (C, R, R, A)

W["sale"] = sh() + (
 '<path d="M20 56c-6-8 0-18 10-18 4-10 20-12 26-2 12-2 20 8 16 18 8 6 4 18-6 18H28c-8 0-12-10-8-16z" fill="%s"/>'
 '<circle cx="34" cy="56" r="4" fill="%s" opacity=".55"/>'
 '<circle cx="54" cy="62" r="3" fill="%s" opacity=".5"/>'
 '<circle cx="46" cy="48" r="2.6" fill="%s" opacity=".45"/>'
 '<path d="M20 80h56" stroke="%s" stroke-width="5" stroke-linecap="round" opacity=".8"/>'
) % ("#7c5a3a", SH, SH, SH, TD)

W["mauvais"] = sh() + (
 '<path d="M22 26h30v22H22z" fill="%s" opacity=".45"/>'
 '<path d="M22 26h12v22H22z" fill="%s"/>'
 '<path d="M52 26h10c6 0 10 6 10 12v18c0 10-6 18-16 18H38V26z" fill="%s"/>'
 '<path d="M62 74l6-18" stroke="%s" stroke-width="5" stroke-linecap="round" opacity=".8"/>'
) % (C, T, TD, C)

W["sortir"] = sh() + (
 '<path d="M20 18h32v60H20z" fill="%s"/>'
 '<path d="M26 24h20v48H26z" fill="%s" opacity=".35"/>'
 '<circle cx="44" cy="48" r="3.4" fill="%s"/>'
 '<path d="M56 48h28" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
 '<path d="M74 38l10 10-10 10" stroke="%s" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
) % (TD, C, A, A, A)

W["entrer"] = sh() + (
 '<path d="M44 18h32v60H44z" fill="%s"/>'
 '<path d="M50 24h20v48H50z" fill="%s" opacity=".35"/>'
 '<circle cx="54" cy="48" r="3.4" fill="%s"/>'
 '<path d="M10 48h28" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
 '<path d="M30 38l10 10-10 10" stroke="%s" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
) % (TD, C, A, A, A)

W["compter"] = sh() + (
 '<rect x="12" y="20" width="72" height="56" rx="8" fill="%s"/>'
 '<path d="M12 36h72M12 52h72M12 68h72" stroke="%s" stroke-width="4" opacity=".55"/>'
 '<circle cx="28" cy="36" r="5" fill="%s"/><circle cx="44" cy="52" r="5" fill="%s"/>'
 '<circle cx="60" cy="36" r="5" fill="%s"/><circle cx="68" cy="68" r="5" fill="%s"/>'
 '<circle cx="36" cy="68" r="5" fill="%s"/>'
) % (TD, C, A, T, A, T, A)

W["jouer"] = sh() + (
 '<circle cx="46" cy="50" r="26" fill="%s"/>'
 '<path d="M46 24a26 26 0 0 1 0 52 34 34 0 0 0 0-52z" fill="%s" opacity=".55"/>'
 '<path d="M26 40c14 8 28 8 42 0M26 60c14-8 28-8 42 0" stroke="%s" stroke-width="3.5" fill="none" opacity=".8"/>'
 '<circle cx="78" cy="24" r="8" fill="%s"/>'
) % (C, T, TD, A)

W["danser"] = sh() + (
 '<circle cx="44" cy="22" r="9" fill="%s"/>'
 '<path d="M34 38h20l6 20h-32z" fill="%s"/>'
 '<path d="M40 58l-8 22M52 58l10 22" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
 '<path d="M34 40L16 30M54 40l18-14" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
 '<path d="M74 54c4 4 4 8 0 12M82 46c6 6 6 14 0 20" stroke="%s" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
) % (T, TD, TD, TD, A)

W["donner"] = sh() + (
 '<path d="M12 52c0-6 6-10 12-8l14 4 16-8c6-2 10 6 4 10l-14 8" fill="none" stroke="%s" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
 '<circle cx="64" cy="30" r="14" fill="%s"/>'
 '<path d="M64 24v12M58 30h12" stroke="%s" stroke-width="4" stroke-linecap="round"/>'
 '<path d="M12 62h24" stroke="%s" stroke-width="6" stroke-linecap="round" opacity=".6"/>'
) % (TD, A, C, TD)

W["porter"] = sh() + (
 '<rect x="18" y="20" width="60" height="34" rx="6" fill="%s"/>'
 '<path d="M18 32h60" stroke="%s" stroke-width="4" opacity=".55"/>'
 '<path d="M34 20V12h28v8" stroke="%s" stroke-width="5" fill="none"/>'
 '<path d="M30 54v16M66 54v16" stroke="%s" stroke-width="7" stroke-linecap="round"/>'
 '<circle cx="30" cy="74" r="5" fill="%s"/><circle cx="66" cy="74" r="5" fill="%s"/>'
) % (A, AD, AD, TD, TD, TD)

W["travailler"] = sh() + (
 '<rect x="18" y="14" width="40" height="18" rx="4" fill="%s" transform="rotate(20 38 23)"/>'
 '<path d="M52 34l24 24" stroke="%s" stroke-width="9" stroke-linecap="round"/>'
 '<path d="M62 66l12-12" stroke="%s" stroke-width="9" stroke-linecap="round" opacity=".55"/>'
 '<path d="M16 78h64" stroke="%s" stroke-width="5" stroke-linecap="round" opacity=".5"/>'
) % (T, TD, TD, TD)

def person(cx, cy, col, hair=None, s=1.0):
    b = ('<circle cx="%d" cy="%d" r="%d" fill="%s"/>' % (cx, cy, int(11*s), col))
    b += ('<path d="M%d %dv%d" stroke="%s" stroke-width="%d" stroke-linecap="round"/>' % (cx, cy+int(12*s), int(26*s), col, int(20*s)))
    if hair:
        b += ('<path d="M%d %d a%d %d 0 0 1 %d 0z" fill="%s"/>' % (cx-int(11*s), cy-int(4*s), int(11*s), int(11*s), int(22*s), hair))
    return b

W["je"] = sh() + person(48, 34, T) + (
 '<path d="M18 78c0-14 13-22 30-22s30 8 30 22z" fill="%s"/>' % TD)

W["il"] = sh() + person(48, 34, I) + (
 '<path d="M18 78c0-14 13-22 30-22s30 8 30 22z" fill="%s"/>'
 '<path d="M26 20h44" stroke="%s" stroke-width="4" stroke-linecap="round" opacity=".5"/>'
) % (ID, A)

W["elle"] = sh() + person(48, 34, R, hair=AD) + (
 '<path d="M18 78c0-14 13-22 30-22s30 8 30 22z" fill="%s"/>' % "#be123c")

W["nous"] = sh() + person(30, 40, T, s=0.8) + person(48, 32, T, s=0.85) + person(66, 40, TD, s=0.8) + (
 '<path d="M12 78c0-11 10-17 24-17 8 0 14 2 18 6 4-4 10-6 18-6 14 0 24 6 24 17z" fill="%s"/>' % TD)

W["humain"] = sh() + person(48, 32, I, s=1.1) + (
 '<path d="M16 80c0-15 14-24 32-24s32 9 32 24z" fill="%s"/>' % ID)

W["ami"] = sh() + person(34, 40, T, s=0.85) + person(62, 40, I, s=0.85) + (
 '<path d="M40 46c6-4 10-4 16 0" stroke="%s" stroke-width="5" fill="none" stroke-linecap="round"/>'
 '<path d="M14 78c0-11 9-17 20-17s20 6 20 17z" fill="%s"/>'
 '<path d="M54 78c0-11 9-17 20-17s20 6 20 17z" fill="%s"/>'
) % (A, TD, ID)

W["mot"] = sh() + (
 '<path d="M12 24h60a8 8 0 0 1 8 8v24a8 8 0 0 1-8 8H44L26 76V64H12a8 8 0 0 1-8-8V32a8 8 0 0 1 8-8z" fill="%s"/>'
 '<path d="M28 46h24M28 36h34" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
) % (TD, C)

W["nom"] = sh() + (
 '<rect x="14" y="26" width="68" height="44" rx="8" fill="%s"/>'
 '<circle cx="32" cy="48" r="9" fill="%s"/>'
 '<path d="M22 60c2-6 6-9 10-9s8 3 10 9z" fill="%s"/>'
 '<path d="M50 42h22M50 54h16" stroke="%s" stroke-width="4" stroke-linecap="round" opacity=".85"/>'
) % (T, C, C, C)

W["oui"] = sh() + (
 '<circle cx="48" cy="46" r="28" fill="%s"/>'
 '<path d="M32 46l12 12 22-24" stroke="%s" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
) % ("#16a34a", C)

W["non"] = sh() + (
 '<circle cx="48" cy="46" r="28" fill="%s"/>'
 '<path d="M34 32l28 28M62 32 34 60" stroke="%s" stroke-width="8" stroke-linecap="round"/>'
) % ("#e11d48", C)

W["rire"] = sh() + (
 '<circle cx="48" cy="46" r="28" fill="%s"/>'
 '<path d="M30 44c0 12 8 20 18 20s18-8 18-20z" fill="%s"/>'
 '<path d="M36 38c3-3 7-3 10 0M52 38c3-3 7-3 10 0" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round"/>'
) % (A, C, AD)

W["pleurer"] = sh() + (
 '<circle cx="48" cy="46" r="28" fill="%s"/>'
 '<path d="M36 40c3-3 7-3 10 0M52 40c3-3 7-3 10 0" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round"/>'
 '<path d="M38 58c4 6 16 6 20 0" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
 '<path d="M34 46c-4 6-4 12 0 16 4-4 4-10 0-16zM62 46c-4 6-4 12 0 16 4-4 4-10 0-16z" fill="%s"/>'
) % ("#38bdf8", C, C, C)

W["tomber"] = sh() + (
 '<circle cx="42" cy="26" r="9" fill="%s"/>'
 '<path d="M34 40h18l4 18H30z" fill="%s"/>'
 '<path d="M36 58l-10 16M50 58l8 16" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
 '<path d="M74 26v34" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
 '<path d="M66 54l8 10 8-10" stroke="%s" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
) % (T, TD, TD, A, A)

W["nager"] = sh() + (
 '<circle cx="26" cy="38" r="8" fill="%s"/>'
 '<path d="M20 50c10-4 20-2 28 4l16 8-6 8-20-6c-10-2-16-6-18-14z" fill="%s"/>'
 '<path d="M8 72c8-6 16-6 24 0s16 6 24 0 16-6 24 0" stroke="%s" stroke-width="5" fill="none" stroke-linecap="round"/>'
) % (T, TD, I)

W["cle"] = sh() + (
 '<circle cx="30" cy="40" r="16" fill="none" stroke="%s" stroke-width="9"/>'
 '<path d="M42 52l26 26" stroke="%s" stroke-width="9" stroke-linecap="round"/>'
 '<path d="M58 68l10-10M64 74l10-10" stroke="%s" stroke-width="7" stroke-linecap="round"/>'
) % (A, AD, AD)

W["amour"] = sh() + (
 '<path d="M48 78S16 58 16 38a18 18 0 0 1 32-11 18 18 0 0 1 32 11c0 20-32 40-32 40z" fill="%s"/>'
 '<path d="M34 32a10 10 0 0 1 10-6" stroke="%s" stroke-width="5" fill="none" stroke-linecap="round" opacity=".8"/>'
) % ("#e11d48", C)

W["merci"] = sh() + (
 '<path d="M30 50c-8-8-8-18 0-22 6-3 12 0 18 8 6-8 12-11 18-8 8 4 8 14 0 22L48 70z" fill="%s"/>'
 '<path d="M20 72h56" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
 '<path d="M34 62l-8 10M62 62l8 10" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
) % (A, TD, TD)

W["salut"] = sh() + (
 '<path d="M26 78V44c0-4 6-4 6 0v-8c0-4 6-4 6 0v-6c0-4 6-4 6 0v6c0-4 6-4 6 0v8c0-4 6-4 6 0v18c0 10-8 16-18 16z" fill="%s"/>'
 '<path d="M14 40c-4-6-2-12 2-14M10 52c-6-2-8-8-6-12" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round"/>'
 '<path d="M70 30c6-4 10-2 12 2" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round"/>'
) % (T, A, A)

import icons2 as _i2
for _n in ("souk", "atlas", "eclair", "ville", "ecriture"):
    if _n in _i2.ICONS:
        W.setdefault(_n, _i2.ICONS[_n])

W["guepe"] = sh() + (
 '<ellipse cx="48" cy="52" rx="20" ry="26" fill="%s"/>'
 '<path d="M28 42h40M28 52h40M30 62h36" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
 '<circle cx="48" cy="22" r="10" fill="%s"/>'
 '<circle cx="44" cy="20" r="2.6" fill="%s"/><circle cx="52" cy="20" r="2.6" fill="%s"/>'
 '<path d="M28 34 14 22M68 34l14-12" stroke="%s" stroke-width="4" stroke-linecap="round"/>'
 '<path d="M48 78v8" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
) % (A, "#0b1220", AD, SH, SH, AD, AD)

W["poesie"] = sh() + (
 '<path d="M16 24h26v50H16z" fill="%s"/>'
 '<path d="M54 24h26v50H54z" fill="%s"/>'
 '<path d="M42 24v50" stroke="%s" stroke-width="4" opacity=".5"/>'
 '<path d="M22 36h14M22 46h14M22 56h10M60 36h14M60 46h14M60 56h10" stroke="%s" stroke-width="4" stroke-linecap="round" opacity=".85"/>'
 '<path d="M70 12c8 6 8 14 0 20" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round"/>'
) % (TD, I, C, C, A)

W["salade"] = sh() + (
 '<path d="M12 48h72c0 18-16 30-36 30S12 66 12 48z" fill="%s"/>'
 '<path d="M22 40c0-10 10-16 20-12 4-8 16-8 20 0 10-2 16 6 14 12z" fill="%s"/>'
 '<circle cx="40" cy="44" r="5" fill="%s"/><circle cx="58" cy="46" r="4" fill="%s"/>'
 '<path d="M28 34c4-6 10-8 14-6" stroke="%s" stroke-width="3" fill="none" opacity=".7"/>'
) % (TD, G, R, A, C)

W["etroit"] = sh() + (
 '<rect x="34" y="14" width="12" height="64" rx="4" fill="%s"/>'
 '<rect x="52" y="14" width="12" height="64" rx="4" fill="%s"/>'
 '<path d="M20 22v48M78 22v48" stroke="%s" stroke-width="4" stroke-linecap="round" opacity=".55"/>'
 '<path d="M40 46h18" stroke="%s" stroke-width="4" stroke-linecap="round" opacity=".8"/>'
) % (T, TD, C, A)

W["large"] = sh() + (
 '<rect x="10" y="20" width="10" height="52" rx="4" fill="%s"/>'
 '<rect x="76" y="20" width="10" height="52" rx="4" fill="%s"/>'
 '<path d="M26 46h44" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
 '<path d="M34 38l-8 8 8 8M62 38l8 8-8 8" stroke="%s" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
) % (T, TD, A, A)

W["lourd"] = sh() + (
 '<rect x="24" y="30" width="48" height="34" rx="6" fill="%s"/>'
 '<path d="M40 30V20h16v10" stroke="%s" stroke-width="6" fill="none"/>'
 '<path d="M14 80h68" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
 '<path d="M48 44v10M42 50l6 6 6-6" stroke="%s" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
) % ("#94a3b8", "#64748b", TD, C)

W.setdefault("eclair", sh() + (
 '<path d="M52 10 28 52h16l-6 34 26-44H48z" fill="%s"/>'
 '<path d="M22 26 12 18M74 30l10-8" stroke="%s" stroke-width="4" stroke-linecap="round" opacity=".7"/>'
) % (A, C))

W.setdefault("ville", sh() + (
 '<rect x="10" y="46" width="18" height="34" rx="3" fill="%s"/>'
 '<rect x="32" y="30" width="20" height="50" rx="3" fill="%s"/>'
 '<rect x="56" y="40" width="16" height="40" rx="3" fill="%s"/>'
 '<rect x="74" y="52" width="14" height="28" rx="3" fill="%s"/>'
 '<path d="M36 40h12M36 50h12M60 50h8M14 56h10" stroke="%s" stroke-width="3.5" stroke-linecap="round" opacity=".8"/>'
) % (TD, T, I, TD, C))

W.setdefault("ecriture", sh() + (
 '<path d="M20 72c0-26 10-44 26-44 12 0 18 8 18 18 0 12-8 18-16 18-6 0-10-4-10-8 0-6 6-8 10-8" stroke="%s" stroke-width="8" fill="none" stroke-linecap="round"/>'
 '<path d="M66 66l16-16" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
 '<path d="M14 80h68" stroke="%s" stroke-width="5" stroke-linecap="round" opacity=".6"/>'
) % (T, A, TD))

W["pierre"] = sh() + (
 '<path d="M20 62 34 34l26-8 18 18-8 26-30 6z" fill="%s"/>'
 '<path d="M34 34l10 20 22-8" stroke="%s" stroke-width="4" fill="none" opacity=".7"/>'
 '<path d="M44 54l-10 20" stroke="%s" stroke-width="4" opacity=".5"/>'
) % ("#94a3b8", C, "#64748b")

W["puits"] = sh() + (
 '<ellipse cx="48" cy="42" rx="26" ry="10" fill="%s"/>'
 '<path d="M22 42v26c0 6 12 10 26 10s26-4 26-10V42" fill="%s"/>'
 '<ellipse cx="48" cy="42" rx="16" ry="6" fill="%s"/>'
 '<path d="M18 18h60" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
 '<path d="M28 18v10M68 18v10" stroke="%s" stroke-width="4" stroke-linecap="round"/>'
) % (TD, T, "#0b1220", AD, AD)

W["coq"] = sh() + (
 '<path d="M30 62c0-14 10-24 24-24 12 0 20 8 20 20 0 14-10 22-24 22-12 0-20-8-20-18z" fill="%s"/>'
 '<path d="M40 40c-4-8 0-14 4-18 2 6 6 8 10 8s8-2 10-8c4 6 4 12 0 18z" fill="%s"/>'
 '<path d="M74 52l10 4-10 6z" fill="%s"/>'
 '<circle cx="66" cy="48" r="3" fill="%s"/>'
 '<path d="M36 84l-6 6M56 84l6 6" stroke="%s" stroke-width="4" stroke-linecap="round"/>'
) % (TD, R, A, SH, A)

W["ver"] = sh() + (
 '<path d="M18 62c0-10 8-16 18-16 8 0 12 6 20 6 8 0 14-6 20-2" stroke="%s" stroke-width="14" fill="none" stroke-linecap="round"/>'
 '<path d="M22 62c4-6 10-8 16-6" stroke="%s" stroke-width="4" fill="none" opacity=".6"/>'
 '<circle cx="20" cy="58" r="2.8" fill="%s"/>'
) % ("#f472b6", C, SH)

W["queue"] = sh() + (
 '<path d="M20 74c18 0 20-30 34-30 12 0 14 14 26 14" stroke="%s" stroke-width="12" fill="none" stroke-linecap="round"/>'
 '<path d="M20 74c-6 0-10-4-10-8" stroke="%s" stroke-width="8" fill="none" stroke-linecap="round" opacity=".7"/>'
 '<circle cx="80" cy="58" r="8" fill="%s"/>'
) % (TD, TD, A)

W["racine"] = sh() + (
 '<path d="M48 18v30" stroke="%s" stroke-width="8" stroke-linecap="round"/>'
 '<path d="M48 44 28 66M48 44l20 22M48 52 38 80M48 52l12 28" stroke="%s" stroke-width="7" fill="none" stroke-linecap="round"/>'
 '<path d="M30 14c8 6 28 6 36 0" stroke="%s" stroke-width="5" fill="none" stroke-linecap="round"/>'
) % (G, TD, TD)

W["langue"] = sh() + (
 '<path d="M22 30h52a10 10 0 0 1 10 10v14a10 10 0 0 1-10 10H46l-16 12V64H22a10 10 0 0 1-10-10V40a10 10 0 0 1 10-10z" fill="%s"/>'
 '<path d="M30 40h36" stroke="%s" stroke-width="4" stroke-linecap="round" opacity=".6"/>'
 '<path d="M32 48h32" stroke="%s" stroke-width="4" stroke-linecap="round" opacity=".45"/>'
 '<path d="M74 20l6-6M82 30h8" stroke="%s" stroke-width="4" stroke-linecap="round"/>'
) % (TD, C, C, A)

# --- v5b fixes: real torsos for people, clearer hands and thumb-down ---
def _person2(cx, cy, col, hair=None, s=1.0):
    r = int(11 * s)
    b = '<circle cx="%d" cy="%d" r="%d" fill="%s"/>' % (cx, cy, r, col)
    ty = cy + r + int(2 * s)
    w = int(17 * s)
    b += ('<path d="M%d %d a%d %d 0 0 1 %d 0 v%d h-%d z" fill="%s"/>'
          % (cx - w, ty, w, int(w * 1.5), w * 2, int(20 * s), w * 2, col))
    if hair:
        b += ('<path d="M%d %d a%d %d 0 0 1 %d 0z" fill="%s"/>'
              % (cx - r, cy - int(3 * s), r, int(r * 1.1), r * 2, hair))
    return b

W["je"] = sh() + _person2(48, 30, T, s=1.05)
W["il"] = sh() + _person2(48, 30, I, s=1.05)
W["elle"] = sh() + _person2(48, 30, R, hair=AD, s=1.05)
W["nous"] = sh() + _person2(28, 38, T, s=0.75) + _person2(48, 28, T, s=0.85) + _person2(68, 38, TD, s=0.75)
W["humain"] = sh() + _person2(48, 28, I, s=1.15)
W["ami"] = sh() + _person2(32, 36, T, s=0.85) + _person2(64, 36, I, s=0.85) + (
 '<path d="M42 44c4-3 8-3 12 0" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round"/>' % A)

W["laver"] = sh() + (
 '<path d="M14 66c0-8 6-14 14-14h6c8 0 14 6 14 14v6H14z" fill="%s"/>'
 '<path d="M20 52V36M30 50V30M40 50V34" stroke="%s" stroke-width="7" stroke-linecap="round"/>'
 '<path d="M56 66c0-8 6-14 14-14h6c8 0 14 6 14 14v6H56z" fill="%s"/>'
 '<path d="M62 52V36M72 50V30M82 50V34" stroke="%s" stroke-width="7" stroke-linecap="round"/>'
 '<path d="M40 26c3 5-3 7 0 12M58 22c3 5-3 7 0 12" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round" opacity=".9"/>'
) % (T, T, TD, TD, TL)

W["mauvais"] = sh() + (
 '<path d="M20 34h20v34H20z" fill="%s"/>'
 '<path d="M44 34h14c5 0 8 4 8 9v10c0 4-2 6-5 8l-8 12c-2 3-7 2-7-2V58H44z" fill="%s"/>'
 '<path d="M26 40v22" stroke="%s" stroke-width="4" stroke-linecap="round" opacity=".7"/>'
 '<path d="M60 22c6 4 6 10 0 14" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round" opacity=".6"/>'
) % (TD, T, C, A)

W["pleurer"] = sh() + (
 '<circle cx="48" cy="46" r="28" fill="%s"/>'
 '<path d="M34 40c3-4 8-4 11 0M51 40c3-4 8-4 11 0" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round"/>'
 '<path d="M40 62c5-5 11-5 16 0" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
 '<path d="M30 44c-5 7-5 14 0 19 5-5 5-12 0-19zM66 44c-5 7-5 14 0 19 5-5 5-12 0-19z" fill="%s"/>'
) % ("#38bdf8", C, C, C)

W["racine"] = sh() + (
 '<path d="M48 16v22" stroke="%s" stroke-width="9" stroke-linecap="round"/>'
 '<path d="M30 20c10 6 26 6 36 0" stroke="%s" stroke-width="5" fill="none" stroke-linecap="round"/>'
 '<path d="M48 36 26 58M48 36l22 22M48 44 34 78M48 44l14 34" stroke="%s" stroke-width="7" fill="none" stroke-linecap="round"/>'
 '<path d="M26 58l-8 12M70 58l8 12" stroke="%s" stroke-width="6" fill="none" stroke-linecap="round"/>'
) % (G, TD, TD, TD)

# --- v5c: flat-shouldered torsos so head and body read separately ---
def _person3(cx, cy, col, hair=None, s=1.0):
    r = int(10 * s); w = int(16 * s); ty = cy + r + int(4 * s); hh = int(24 * s)
    b = '<circle cx="%d" cy="%d" r="%d" fill="%s"/>' % (cx, cy, r, col)
    b += ('<rect x="%d" y="%d" width="%d" height="%d" rx="%d" fill="%s"/>'
          % (cx - w, ty, w * 2, hh, int(7 * s), col))
    if hair:
        b += ('<path d="M%d %d a%d %d 0 0 1 %d 0z" fill="%s"/>'
              % (cx - r, cy - int(2 * s), r, int(r * 1.05), r * 2, hair))
    return b

W["je"] = sh() + _person3(48, 28, T, s=1.0)
W["il"] = sh() + _person3(48, 28, I, s=1.0)
W["elle"] = sh() + _person3(48, 28, R, hair=AD, s=1.0)
W["nous"] = sh() + _person3(26, 40, T, s=0.72) + _person3(48, 28, T, s=0.8) + _person3(70, 40, TD, s=0.72)
W["humain"] = sh() + _person3(48, 26, I, s=1.1)
W["ami"] = sh() + _person3(30, 36, T, s=0.8) + _person3(66, 36, I, s=0.8) + (
 '<path d="M42 42c4-3 8-3 12 0" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round"/>' % A)

W["mauvais"] = sh() + (
 '<rect x="26" y="16" width="44" height="10" rx="5" fill="%s"/>'
 '<rect x="30" y="26" width="34" height="30" rx="8" fill="%s"/>'
 '<rect x="34" y="52" width="13" height="28" rx="6" fill="%s"/>'
 '<rect x="49" y="52" width="12" height="18" rx="5" fill="%s" opacity=".85"/>'
 '<path d="M38 34v14" stroke="%s" stroke-width="4" stroke-linecap="round" opacity=".55"/>'
) % (A, T, TD, TD, C)
