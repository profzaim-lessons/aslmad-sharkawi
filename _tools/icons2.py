# -*- coding: utf-8 -*-
"""Icon family v4: 96x96 grid, layered colour, teal/indigo/amber, soft depth."""

T   = "#2dd4bf"   # teal
TD  = "#0f766e"   # deep teal
TL  = "#99f6e4"   # light teal
I   = "#6366f1"   # indigo
ID  = "#4338ca"   # deep indigo
A   = "#fbbf24"   # amber
AD  = "#b45309"   # deep amber
C   = "#f1f5f9"   # cream
R   = "#fb7185"   # rose
G   = "#a3e635"   # lime
SH  = "#020617"   # shadow ink

def _sh(cx=48, cy=86, rx=30, ry=5, o=".22"):
    return '<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="%s" opacity="%s"/>' % (cx, cy, rx, ry, SH, o)

ICONS = {}

# ---- UI ----
ICONS["home"] = _sh() + (
 '<path d="M14 50 48 20l34 30z" fill="%s"/>'
 '<path d="M22 47h52v34a6 6 0 0 1-6 6H28a6 6 0 0 1-6-6z" fill="%s"/>'
 '<rect x="40" y="60" width="16" height="27" rx="3" fill="%s"/>'
 '<rect x="27" y="55" width="12" height="11" rx="2.5" fill="%s" opacity=".9"/>'
 '<rect x="57" y="55" width="12" height="11" rx="2.5" fill="%s" opacity=".9"/>'
 '<path d="M14 50 48 20l9 8-25 22z" fill="#fff" opacity=".18"/>'
) % (ID, T, AD, TL, TL)

ICONS["lessons"] = _sh() + (
 '<path d="M8 26h30a6 6 0 0 1 6 6v40H14a6 6 0 0 1-6-6z" fill="%s"/>'
 '<path d="M88 26H58a6 6 0 0 0-6 6v40h30a6 6 0 0 0 6-6z" fill="%s"/>'
 '<path d="M14 32h24v34H14z" fill="%s"/>'
 '<path d="M58 32h24v34H58z" fill="%s"/>'
 '<rect x="18" y="40" width="16" height="3.4" rx="1.7" fill="%s"/>'
 '<rect x="18" y="48" width="16" height="3.4" rx="1.7" fill="%s"/>'
 '<rect x="18" y="56" width="10" height="3.4" rx="1.7" fill="%s"/>'
 '<rect x="62" y="40" width="16" height="3.4" rx="1.7" fill="%s"/>'
 '<rect x="62" y="48" width="16" height="3.4" rx="1.7" fill="%s"/>'
 '<rect x="62" y="56" width="10" height="3.4" rx="1.7" fill="%s"/>'
) % (ID, ID, C, C, T, T, T, T, T, T)

ICONS["words"] = _sh() + (
 '<rect x="14" y="16" width="68" height="62" rx="9" fill="%s"/>'
 '<rect x="20" y="22" width="56" height="42" rx="6" fill="%s"/>'
 '<path d="M22 60 38 38l12 14 8-9 14 17z" fill="%s"/>'
 '<circle cx="60" cy="34" r="6" fill="%s"/>'
 '<rect x="20" y="68" width="40" height="5" rx="2.5" fill="%s" opacity=".85"/>'
) % (ID, TL, TD, A, C)

ICONS["stories"] = _sh() + (
 '<path d="M26 24h26a10 10 0 0 1 10 10v14a10 10 0 0 1-10 10H38l-12 9v-9a10 10 0 0 1-10-10V34a10 10 0 0 1 10-10z" fill="%s"/>'
 '<path d="M52 34a16 16 0 0 1 0 30" fill="none" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
 '<path d="M64 26a28 28 0 0 1 0 46" fill="none" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
 '<rect x="30" y="40" width="14" height="4" rx="2" fill="%s"/>'
 '<rect x="30" y="50" width="10" height="4" rx="2" fill="%s"/>'
) % (T, A, A, C, C)

ICONS["files"] = _sh() + (
 '<rect x="20" y="14" width="46" height="58" rx="6" fill="%s"/>'
 '<rect x="30" y="24" width="46" height="58" rx="6" fill="%s"/>'
 '<rect x="40" y="34" width="46" height="46" rx="6" fill="%s"/>'
 '<rect x="48" y="46" width="30" height="4" rx="2" fill="%s"/>'
 '<rect x="48" y="56" width="30" height="4" rx="2" fill="%s"/>'
 '<rect x="48" y="66" width="18" height="4" rx="2" fill="%s"/>'
) % (ID, I, C, T, T, T)

ICONS["pupil"] = _sh() + (
 '<circle cx="48" cy="32" r="15" fill="%s"/>'
 '<path d="M20 78c0-16 12.5-26 28-26s28 10 28 26z" fill="%s"/>'
 '<path d="M62 14l5 11 12 1.6-9 8.4 2.4 12-10.4-6-10.4 6 2.4-12-9-8.4L57 25z" fill="%s"/>'
) % (TL, T, A)

ICONS["units"] = _sh() + (
 '<path d="M48 12 86 32 48 52 10 32z" fill="%s"/>'
 '<path d="M10 48 48 68l38-20v10L48 78 10 58z" fill="%s"/>'
 '<path d="M10 34 48 54l38-20v8L48 62 10 42z" fill="%s" opacity=".95"/>'
) % (T, ID, I)

ICONS["tests"] = _sh() + (
 '<rect x="18" y="14" width="60" height="70" rx="8" fill="%s"/>'
 '<rect x="26" y="22" width="44" height="54" rx="5" fill="%s"/>'
 '<circle cx="48" cy="18" r="7" fill="%s"/>'
 '<path d="M36 50l9 9 17-19" fill="none" stroke="%s" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
) % (ID, C, A, T)

ICONS["games"] = _sh() + (
 '<path d="M28 30h40a18 18 0 0 1 17.6 22l-2.4 12a9 9 0 0 1-15.8 3.4L62 60H34l-5.4 7.4A9 9 0 0 1 12.8 64l-2.4-12A18 18 0 0 1 28 30z" fill="%s"/>'
 '<rect x="22" y="42" width="16" height="5" rx="2.5" fill="%s"/>'
 '<rect x="27.5" y="36.5" width="5" height="16" rx="2.5" fill="%s"/>'
 '<circle cx="62" cy="42" r="4" fill="%s"/>'
 '<circle cx="70" cy="52" r="4" fill="%s"/>'
) % (I, C, C, A, A)

ICONS["about"] = _sh() + (
 '<circle cx="48" cy="48" r="34" fill="%s"/>'
 '<circle cx="48" cy="48" r="26" fill="%s"/>'
 '<circle cx="48" cy="34" r="5" fill="%s"/>'
 '<rect x="43" y="43" width="10" height="22" rx="5" fill="%s"/>'
) % (ID, T, C, C)

ICONS["posts"] = _sh() + (
 '<path d="M18 42v12a6 6 0 0 0 6 6h6l20 14V22L30 36h-6a6 6 0 0 0-6 6z" fill="%s"/>'
 '<path d="M60 34a16 16 0 0 1 0 28" fill="none" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
 '<path d="M70 24a30 30 0 0 1 0 48" fill="none" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
 '<rect x="24" y="62" width="10" height="16" rx="4" fill="%s"/>'
) % (T, A, A, ID)

ICONS["search"] = _sh() + (
 '<circle cx="42" cy="42" r="24" fill="none" stroke="%s" stroke-width="9"/>'
 '<circle cx="42" cy="42" r="16" fill="%s" opacity=".55"/>'
 '<rect x="58" y="62" width="26" height="11" rx="5.5" transform="rotate(45 58 62)" fill="%s"/>'
) % (T, I, A)

ICONS["calendar"] = _sh() + (
 '<rect x="14" y="20" width="68" height="60" rx="9" fill="%s"/>'
 '<rect x="14" y="20" width="68" height="16" rx="9" fill="%s"/>'
 '<rect x="22" y="44" width="12" height="12" rx="3" fill="%s"/>'
 '<rect x="42" y="44" width="12" height="12" rx="3" fill="%s" opacity=".75"/>'
 '<rect x="62" y="44" width="12" height="12" rx="3" fill="%s" opacity=".45"/>'
 '<rect x="22" y="62" width="12" height="12" rx="3" fill="%s" opacity=".45"/>'
 '<rect x="42" y="62" width="12" height="12" rx="3" fill="%s" opacity=".75"/>'
 '<rect x="30" y="10" width="8" height="16" rx="4" fill="%s"/>'
 '<rect x="58" y="10" width="8" height="16" rx="4" fill="%s"/>'
) % (C, ID, T, T, T, T, T, A, A)

ICONS["letters"] = _sh() + (
 '<path d="M20 78 44 20h9l24 58h-11l-5-13H35l-5 13z" fill="%s"/>'
 '<path d="M39 55h18l-9-24z" fill="%s"/>'
 '<circle cx="76" cy="24" r="9" fill="%s"/>'
) % (T, ID, A)

ICONS["script"] = _sh() + (
 '<rect x="16" y="20" width="64" height="52" rx="8" fill="%s"/>'
 '<rect x="24" y="28" width="48" height="36" rx="5" fill="%s"/>'
 '<rect x="30" y="36" width="30" height="5" rx="2.5" fill="%s"/>'
 '<rect x="30" y="46" width="20" height="5" rx="2.5" fill="%s"/>'
 '<path d="M64 56l20 20 8-8-20-20z" fill="%s"/>'
 '<path d="M64 56l-4 12 12-4z" fill="%s"/>'
) % (ID, TL, TD, TD, A, AD)

ICONS["pottery"] = _sh() + (
 '<path d="M36 18h24l-4 12c10 6 16 16 16 26 0 12-10 20-24 20s-24-8-24-20c0-10 6-20 16-26z" fill="%s"/>'
 '<path d="M36 18h24l-2 6H38z" fill="%s"/>'
 '<path d="M30 52c6 6 32 6 38 0" fill="none" stroke="%s" stroke-width="5"/>'
 '<path d="M34 64c8 5 20 5 28 0" fill="none" stroke="%s" stroke-width="5" opacity=".8"/>'
) % (T, AD, A, A)

ICONS["desert"] = _sh() + (
 '<circle cx="66" cy="30" r="12" fill="%s"/>'
 '<path d="M8 74c10-18 22-27 34-27s22 9 30 27z" fill="%s"/>'
 '<path d="M44 74c8-14 16-21 24-21 6 0 12 7 18 21z" fill="%s"/>'
 '<path d="M8 74h80" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
) % (A, TD, T, AD)

ICONS["atlas"] = _sh() + (
 '<path d="M10 70 34 30l14 22z" fill="%s"/>'
 '<path d="M34 70 56 24l30 46z" fill="%s"/>'
 '<path d="M56 24 72 48l-8 10z" fill="%s" opacity=".9"/>'
 '<path d="M8 76h80" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
 '<circle cx="24" cy="24" r="8" fill="%s"/>'
) % (TD, T, TL, AD, A)

ICONS["argan"] = _sh() + (
 '<rect x="44" y="46" width="8" height="34" rx="4" fill="%s"/>'
 '<circle cx="30" cy="34" r="16" fill="%s"/>'
 '<circle cx="58" cy="28" r="14" fill="%s"/>'
 '<circle cx="46" cy="46" r="15" fill="%s"/>'
 '<circle cx="66" cy="46" r="12" fill="%s"/>'
 '<circle cx="36" cy="26" r="5" fill="%s" opacity=".8"/>'
) % (AD, TD, T, T, TD, A)

ICONS["kasbah"] = _sh() + (
 '<rect x="14" y="36" width="20" height="44" rx="3" fill="%s"/>'
 '<rect x="38" y="26" width="20" height="54" rx="3" fill="%s"/>'
 '<rect x="62" y="42" width="20" height="38" rx="3" fill="%s"/>'
 '<rect x="16" y="30" width="6" height="8" fill="%s"/>'
 '<rect x="26" y="30" width="6" height="8" fill="%s"/>'
 '<rect x="40" y="18" width="6" height="10" fill="%s"/>'
 '<rect x="50" y="18" width="6" height="10" fill="%s"/>'
 '<rect x="43" y="52" width="10" height="16" rx="5" fill="%s"/>'
) % (TD, T, ID, AD, AD, AD, AD, AD)

ICONS["madrasa"] = _sh() + (
 '<path d="M48 12c6 0 10 4 10 8H38c0-4 4-8 10-8z" fill="%s"/>'
 '<path d="M14 34 48 18l34 16v6H14z" fill="%s"/>'
 '<rect x="18" y="40" width="60" height="36" rx="5" fill="%s"/>'
 '<path d="M40 76V56a8 8 0 0 1 16 0v20z" fill="%s"/>'
 '<rect x="24" y="48" width="10" height="12" rx="2" fill="%s" opacity=".85"/>'
 '<rect x="62" y="48" width="10" height="12" rx="2" fill="%s" opacity=".85"/>'
) % (A, T, C, ID, T, T)

ICONS["jewelry"] = _sh() + (
 '<path d="M48 12 22 34l26 50 26-50z" fill="%s"/>'
 '<path d="M22 34h52" stroke="%s" stroke-width="5"/>'
 '<path d="M48 12 34 34l14 20 14-20z" fill="%s"/>'
 '<circle cx="48" cy="30" r="5" fill="%s"/>'
) % (T, AD, TL, A)

ICONS["souk"] = _sh() + (
 '<path d="M14 40h68l-6-18H20z" fill="%s"/>'
 '<path d="M14 40h12l-3 36H12z" fill="%s"/>'
 '<rect x="18" y="40" width="60" height="36" rx="4" fill="%s"/>'
 '<path d="M34 76V58a14 14 0 0 1 28 0v18z" fill="%s"/>'
 '<circle cx="48" cy="30" r="5" fill="%s"/>'
) % (TD, TD, C, ID, A)

ICONS["menthe"] = _sh() + (
 '<path d="M20 40h40v14a16 16 0 0 1-16 16h-8a16 16 0 0 1-16-16z" fill="%s"/>'
 '<path d="M60 44h10a8 8 0 0 1 0 16H60" fill="none" stroke="%s" stroke-width="6"/>'
 '<path d="M30 34c0-6 6-8 6-14" fill="none" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
 '<path d="M44 34c0-6 6-8 6-14" fill="none" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
 '<path d="M24 76h44" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
 '<path d="M70 18c6 4 8 10 6 16-6-2-9-8-6-16z" fill="%s"/>'
) % (T, TD, C, C, AD, G)

ICONS["hakawati"] = _sh() + (
 '<path d="M16 22h44a8 8 0 0 1 8 8v22a8 8 0 0 1-8 8H38L24 72V60h-8a8 8 0 0 1-8-8V30a8 8 0 0 1 8-8z" fill="%s"/>'
 '<circle cx="34" cy="40" r="4" fill="%s"/>'
 '<circle cx="48" cy="40" r="4" fill="%s"/>'
 '<path d="M70 30h12a6 6 0 0 1 6 6v18a6 6 0 0 1-6 6h-4v10l-10-10z" fill="%s"/>'
) % (T, ID, ID, A)

ICONS["dar"] = _sh() + (
 '<rect x="16" y="40" width="64" height="40" rx="5" fill="%s"/>'
 '<path d="M10 42 48 16l38 26z" fill="%s"/>'
 '<rect x="40" y="54" width="16" height="26" rx="8" fill="%s"/>'
 '<rect x="24" y="50" width="12" height="12" rx="2" fill="%s" opacity=".85"/>'
 '<rect x="60" y="50" width="12" height="12" rx="2" fill="%s" opacity=".85"/>'
 '<circle cx="48" cy="34" r="5" fill="%s"/>'
) % (T, ID, AD, TL, TL, A)

ICONS["classe"] = _sh() + (
 '<rect x="12" y="22" width="72" height="44" rx="6" fill="%s"/>'
 '<rect x="18" y="28" width="60" height="32" rx="4" fill="%s"/>'
 '<rect x="24" y="34" width="24" height="4" rx="2" fill="%s"/>'
 '<rect x="24" y="42" width="36" height="4" rx="2" fill="%s"/>'
 '<rect x="24" y="50" width="18" height="4" rx="2" fill="%s"/>'
 '<rect x="44" y="66" width="8" height="10" fill="%s"/>'
 '<rect x="30" y="76" width="36" height="6" rx="3" fill="%s"/>'
) % (ID, C, T, T, T, ID, ID)

ICONS["ecole"] = _sh() + (
 '<path d="M48 10 82 26v6H14v-6z" fill="%s"/>'
 '<rect x="20" y="34" width="56" height="40" rx="5" fill="%s"/>'
 '<rect x="38" y="52" width="20" height="22" rx="3" fill="%s"/>'
 '<rect x="26" y="42" width="10" height="10" rx="2" fill="%s" opacity=".9"/>'
 '<rect x="60" y="42" width="10" height="10" rx="2" fill="%s" opacity=".9"/>'
 '<rect x="46" y="16" width="4" height="12" fill="%s"/>'
 '<circle cx="48" cy="14" r="4" fill="%s"/>'
) % (ID, T, C, TL, TL, AD, A)

ICONS["units2"] = ICONS["units"]

def svg(name, cls="hi"):
    body = ICONS.get(name)
    if not body:
        body = ICONS["about"]
    return ('<svg class="%s" viewBox="0 0 96 96" aria-hidden="true">%s</svg>' % (cls, body))

ICONS["numbers"] = '<ellipse cx="48" cy="86" rx="30" ry="5" fill="#020617" opacity=".22"/><rect x="10" y="22" width="24" height="24" rx="7" fill="#2dd4bf"/><rect x="38" y="36" width="24" height="24" rx="7" fill="#6366f1"/><rect x="66" y="50" width="20" height="20" rx="6" fill="#fbbf24"/><circle cx="22" cy="34" r="4" fill="#f1f5f9"/><circle cx="46" cy="44" r="3.4" fill="#f1f5f9"/><circle cx="54" cy="52" r="3.4" fill="#f1f5f9"/><circle cx="72" cy="56" r="2.8" fill="#f1f5f9"/><circle cx="80" cy="56" r="2.8" fill="#f1f5f9"/><circle cx="76" cy="64" r="2.8" fill="#f1f5f9"/>'
