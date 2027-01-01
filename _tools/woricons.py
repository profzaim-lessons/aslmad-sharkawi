# -*- coding: utf-8 -*-
"""Word icons v4 — nature set. 96x96 grid, layered colour, same family as icons2."""

T = "#2dd4bf"; TD = "#0f766e"; TL = "#99f6e4"
I = "#6366f1"; ID = "#4338ca"
A = "#fbbf24"; AD = "#b45309"
C = "#f1f5f9"; R = "#fb7185"; G = "#a3e635"
SH = "#020617"

W = {}

def sh(cx=48, cy=88, rx=26, ry=4, o=".2"):
    return '<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="%s" opacity="%s"/>' % (cx, cy, rx, ry, SH, o)

W["montagne"] = sh() + (
 '<path d="M4 76 34 26l22 34z" fill="%s"/>'
 '<path d="M34 26 48 48l-8 12-10-12z" fill="%s" opacity=".9"/>'
 '<path d="M40 76 66 22l26 54z" fill="%s"/>'
 '<path d="M66 22 78 44l-8 8-8-8z" fill="%s"/>'
 '<circle cx="18" cy="20" r="7" fill="%s"/>'
 '<path d="M4 78h88" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
) % (TD, C, T, C, A, AD)

W["foret"] = sh() + (
 '<rect x="44" y="64" width="8" height="18" rx="3" fill="%s"/>'
 '<path d="M22 64 36 34l14 30z" fill="%s"/>'
 '<path d="M50 68 64 32l14 36z" fill="%s"/>'
 '<path d="M38 68 48 46l10 22z" fill="%s"/>'
 '<path d="M36 34 30 46h12z" fill="%s" opacity=".8"/>'
 '<path d="M64 32 57 46h14z" fill="%s" opacity=".8"/>'
) % (AD, TD, T, TD, TL, TL)

W["riviere"] = sh() + (
 '<path d="M6 60c12-10 22 6 34-2s20-14 32-6 12 8 18 6" fill="none" stroke="%s" stroke-width="12" stroke-linecap="round"/>'
 '<path d="M6 60c12-10 22 6 34-2s20-14 32-6 12 8 18 6" fill="none" stroke="%s" stroke-width="5" stroke-linecap="round" opacity=".85"/>'
 '<path d="M4 76c14-8 24 4 36-2s20-10 32-4 10 4 20 2" fill="none" stroke="%s" stroke-width="7" stroke-linecap="round" opacity=".55"/>'
 '<circle cx="74" cy="22" r="9" fill="%s"/>'
) % (TD, TL, TD, A)

W["mer"] = sh() + (
 '<circle cx="72" cy="24" r="10" fill="%s"/>'
 '<path d="M2 50c10-8 18 8 28 0s18 8 28 0 18 8 28 0" fill="none" stroke="%s" stroke-width="9" stroke-linecap="round"/>'
 '<path d="M2 66c10-8 18 8 28 0s18 8 28 0 18 8 28 0" fill="none" stroke="%s" stroke-width="9" stroke-linecap="round" opacity=".8"/>'
 '<path d="M2 80c10-8 18 8 28 0s18 8 28 0 18 8 28 0" fill="none" stroke="%s" stroke-width="7" stroke-linecap="round" opacity=".55"/>'
) % (A, TD, T, TL)

W["soleil"] = sh() + (
 '<circle cx="48" cy="48" r="20" fill="%s"/>'
 '<circle cx="48" cy="48" r="13" fill="%s"/>'
 '<g stroke="%s" stroke-width="7" stroke-linecap="round">'
 '<path d="M48 8v10"/><path d="M48 78v10"/><path d="M8 48h10"/><path d="M78 48h10"/>'
 '<path d="M20 20l7 7"/><path d="M69 69l7 7"/><path d="M76 20l-7 7"/><path d="M27 69l-7 7"/></g>'
) % (A, AD, A)

W["lune"] = sh() + (
 '<path d="M58 12a34 34 0 1 0 0 68 30 30 0 0 1 0-68z" fill="%s"/>'
 '<path d="M58 12a34 34 0 0 0-14 66 30 30 0 0 1 14-66z" fill="%s" opacity=".55"/>'
 '<path d="M70 26l3 7 7 1-5 5 1.4 7-6.4-3.4-6.4 3.4 1.4-7-5-5 7-1z" fill="%s"/>'
) % (TL, TD, A)

W["etoile"] = sh() + (
 '<path d="M48 8l10 22 24 3-17.5 16.5L69 76 48 64 27 76l4.5-26.5L14 33l24-3z" fill="%s"/>'
 '<path d="M48 8l10 22 24 3-17.5 16.5 1 6L48 44z" fill="%s" opacity=".85"/>'
) % (A, AD)

W["ciel"] = sh() + (
 '<circle cx="26" cy="34" r="16" fill="%s"/>'
 '<circle cx="50" cy="28" r="20" fill="%s"/>'
 '<circle cx="72" cy="36" r="14" fill="%s"/>'
 '<rect x="16" y="34" width="66" height="18" rx="9" fill="%s"/>'
 '<circle cx="38" cy="30" r="7" fill="%s" opacity=".55"/>'
) % (TL, C, TL, C, "#fff")

W["pluie"] = sh() + (
 '<circle cx="34" cy="30" r="15" fill="%s"/>'
 '<circle cx="56" cy="24" r="19" fill="%s"/>'
 '<circle cx="72" cy="34" r="12" fill="%s"/>'
 '<rect x="20" y="32" width="58" height="16" rx="8" fill="%s"/>'
 '<g stroke="%s" stroke-width="7" stroke-linecap="round">'
 '<path d="M32 58l-6 14"/><path d="M50 58l-6 14"/><path d="M68 58l-6 14"/></g>'
) % (TL, C, TL, C, T)

W["neige"] = sh() + (
 '<circle cx="34" cy="28" r="14" fill="%s"/>'
 '<circle cx="56" cy="24" r="18" fill="%s"/>'
 '<rect x="22" y="30" width="54" height="15" rx="7" fill="%s"/>'
 '<g stroke="%s" stroke-width="5" stroke-linecap="round">'
 '<path d="M30 62v20"/><path d="M21 67l18 10"/><path d="M39 67L21 77"/>'
 '<path d="M60 62v20"/><path d="M51 67l18 10"/><path d="M69 67L51 77"/></g>'
) % (TL, C, C, TL)

W["vent"] = sh() + (
 '<g stroke="%s" stroke-width="8" stroke-linecap="round" fill="none">'
 '<path d="M10 36h44a10 10 0 1 0-10-10"/>'
 '<path d="M10 54h56a10 10 0 1 1-10 10"/>'
 '<path d="M10 72h34"/></g>'
 '<path d="M70 20c8 4 12 10 12 18-8-2-12-8-12-18z" fill="%s"/>'
) % (TL, G)

W["feu-de-camp"] = sh() + (
 '<path d="M48 10c14 16 22 26 22 38a22 22 0 0 1-44 0c0-12 8-22 22-38z" fill="%s"/>'
 '<path d="M48 34c8 10 12 16 12 22a12 12 0 0 1-24 0c0-6 4-12 12-22z" fill="%s"/>'
 '<path d="M20 74l56 10" stroke="%s" stroke-width="9" stroke-linecap="round"/>'
 '<path d="M76 74 20 84" stroke="%s" stroke-width="9" stroke-linecap="round" opacity=".85"/>'
) % (A, R, AD, TD)

W["eau"] = sh() + (
 '<path d="M48 8c16 20 24 32 24 42a24 24 0 0 1-48 0c0-10 8-22 24-42z" fill="%s"/>'
 '<path d="M48 8c16 20 24 32 24 42a24 24 0 0 1-12 20c4-26-4-44-12-62z" fill="%s" opacity=".8"/>'
 '<path d="M38 46c-3 6-4 10-4 14a14 14 0 0 0 5 10" fill="none" stroke="%s" stroke-width="6" stroke-linecap="round" opacity=".9"/>'
) % (T, TD, TL)

W["terre"] = sh() + (
 '<path d="M8 62c0-22 18-38 40-38s40 16 40 38z" fill="%s"/>'
 '<rect x="8" y="58" width="80" height="22" rx="10" fill="%s"/>'
 '<path d="M48 58V34" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
 '<path d="M48 44c-10 0-16-6-16-14 10 0 16 6 16 14z" fill="%s"/>'
 '<path d="M48 38c0-8 6-14 16-14 0 8-6 14-16 14z" fill="%s"/>'
) % (AD, TD, G, G, G)

W["sable"] = sh() + (
 '<path d="M4 76c14-22 30-33 48-33s32 11 40 33z" fill="%s"/>'
 '<path d="M4 76c10-14 20-21 32-21s20 7 28 21z" fill="%s" opacity=".85"/>'
 '<circle cx="24" cy="30" r="8" fill="%s"/>'
 '<circle cx="58" cy="24" r="4" fill="%s" opacity=".7"/>'
 '<circle cx="72" cy="36" r="3" fill="%s" opacity=".6"/>'
) % (AD, A, A, C, C)

W["fleur"] = sh() + (
 '<path d="M48 52v34" stroke="%s" stroke-width="7" stroke-linecap="round"/>'
 '<path d="M48 72c-10 0-16-6-16-14 10 0 16 6 16 14z" fill="%s"/>'
 '<circle cx="48" cy="20" r="12" fill="%s"/>'
 '<circle cx="26" cy="34" r="11" fill="%s"/>'
 '<circle cx="70" cy="34" r="11" fill="%s"/>'
 '<circle cx="34" cy="52" r="10" fill="%s"/>'
 '<circle cx="62" cy="52" r="10" fill="%s"/>'
 '<circle cx="48" cy="38" r="10" fill="%s"/>'
) % (G, G, R, R, R, R, R, A)

W["arbre"] = sh() + (
 '<rect x="43" y="52" width="10" height="34" rx="4" fill="%s"/>'
 '<circle cx="48" cy="30" r="18" fill="%s"/>'
 '<circle cx="30" cy="44" r="14" fill="%s"/>'
 '<circle cx="66" cy="44" r="14" fill="%s"/>'
 '<circle cx="42" cy="24" r="7" fill="%s" opacity=".7"/>'
) % (AD, T, TD, TD, TL)

W["feuille"] = sh() + (
 '<path d="M78 14C44 14 20 32 20 58c0 10 6 18 16 18 26 0 42-24 42-62z" fill="%s"/>'
 '<path d="M78 14C60 34 46 50 30 66" fill="none" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
 '<path d="M60 30c8 2 12 8 12 16" fill="none" stroke="%s" stroke-width="4" stroke-linecap="round" opacity=".7"/>'
) % (G, "#3f6212", "#3f6212")

W["lac"] = sh() + (
 '<ellipse cx="48" cy="58" rx="40" ry="22" fill="%s"/>'
 '<ellipse cx="48" cy="55" rx="30" ry="14" fill="%s" opacity=".8"/>'
 '<path d="M18 40v-12" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
 '<path d="M74 42V28" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
 '<circle cx="26" cy="22" r="8" fill="%s"/>'
) % (TD, TL, G, G, A)

W["oasis"] = sh() + (
 '<ellipse cx="48" cy="72" rx="40" ry="14" fill="%s"/>'
 '<path d="M46 70V36" stroke="%s" stroke-width="7" stroke-linecap="round"/>'
 '<path d="M46 36c-12-6-22-2-28 8 10 4 20 2 28-8z" fill="%s"/>'
 '<path d="M46 36c12-6 22-2 28 8-10 4-20 2-28-8z" fill="%s"/>'
 '<path d="M46 36c-4-12 0-22 8-26 2 10-2 20-8 26z" fill="%s"/>'
) % (TL, AD, TD, T, TD)

W["grotte"] = sh() + (
 '<path d="M8 80V50C8 30 26 14 48 14s40 16 40 36v30z" fill="%s"/>'
 '<path d="M24 80V56c0-13 11-24 24-24s24 11 24 24v24z" fill="%s"/>'
 '<path d="M32 26l4 12 6-4" fill="none" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
 '<path d="M62 24l-3 12 6 2" fill="none" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
 '<circle cx="40" cy="64" r="3" fill="%s" opacity=".8"/>'
 '<circle cx="58" cy="70" r="2.5" fill="%s" opacity=".8"/>'
) % (TD, "#020617", TL, TL, TL, TL)

W["falaise"] = sh() + (
 '<path d="M6 78V30l16-10 14 12 10-8 16 10 10-6 14 12v38z" fill="%s"/>'
 '<path d="M6 78V56h84v22z" fill="%s"/>'
 '<path d="M22 30l14 12-6 10" fill="none" stroke="%s" stroke-width="4" opacity=".7"/>'
 '<path d="M62 24l10 12-8 8" fill="none" stroke="%s" stroke-width="4" opacity=".7"/>'
 '<path d="M4 80c10-6 18 6 28 0s18 6 28 0 18 6 28 0" fill="none" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
) % (TD, T, C, C, TL)

W["ombre"] = sh(48, 86, 30, 5, ".35") + (
 '<circle cx="48" cy="28" r="14" fill="%s"/>'
 '<path d="M26 78c0-14 10-24 22-24s22 10 22 24z" fill="%s"/>'
 '<ellipse cx="70" cy="80" rx="20" ry="6" fill="%s" opacity=".55"/>'
 '<circle cx="34" cy="16" r="9" fill="%s"/>'
) % (ID, I, SH, A)

W["hiver"] = sh() + (
 '<g stroke="%s" stroke-width="6" stroke-linecap="round">'
 '<path d="M48 10v60"/><path d="M22 24l52 32"/><path d="M74 24 22 56"/>'
 '<path d="M40 18l8 8 8-8"/><path d="M40 62l8-8 8 8"/></g>'
 '<path d="M6 82h84" stroke="%s" stroke-width="7" stroke-linecap="round"/>'
) % (TL, C)

W["glace"] = sh() + (
 '<path d="M20 24h44a8 8 0 0 1 8 8v40a8 8 0 0 1-8 8H20z" fill="%s"/>'
 '<path d="M20 24h18v56H20z" fill="%s" opacity=".55"/>'
 '<path d="M30 32 44 44" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
 '<path d="M30 52 52 62" stroke="%s" stroke-width="4" stroke-linecap="round" opacity=".8"/>'
 '<path d="M64 12l14 8-14 8z" fill="%s"/>'
) % (TL, C, C, C, A)

W["graine"] = sh() + (
 '<path d="M48 14c16 10 24 22 24 34a24 24 0 0 1-48 0c0-12 8-24 24-34z" fill="%s"/>'
 '<path d="M48 40v28" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
 '<path d="M48 52c-9 0-14-5-14-12 9 0 14 5 14 12z" fill="%s"/>'
 '<path d="M48 46c0-7 5-12 14-12 0 7-5 12-14 12z" fill="%s"/>'
) % (AD, G, G, G)

W["jardin"] = sh() + (
 '<path d="M6 78V56h84v22z" fill="%s"/>'
 '<path d="M14 56V34l8-8 8 8v22" fill="none" stroke="%s" stroke-width="7" stroke-linejoin="round"/>'
 '<path d="M34 56V38l8-8 8 8v18" fill="none" stroke="%s" stroke-width="7" stroke-linejoin="round" opacity=".8"/>'
 '<circle cx="70" cy="34" r="10" fill="%s"/>'
 '<circle cx="70" cy="34" r="4" fill="%s"/>'
 '<path d="M70 44v12" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
 '<circle cx="84" cy="26" r="6" fill="%s"/>'
) % (TD, AD, AD, R, A, G, A)

def svg(name, cls="wi"):
    body = W.get(name)
    if not body:
        return ''
    return '<svg class="%s" viewBox="0 0 96 96" aria-hidden="true">%s</svg>' % (cls, body)
