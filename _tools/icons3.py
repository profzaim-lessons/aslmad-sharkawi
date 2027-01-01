# -*- coding: utf-8 -*-
"""v7 icon refinement: same family, cleaner geometry, distinct buildings, no duplicates.

Rules: 96x96 grid, one shadow ellipse, at most 6 shapes, strokes >= 4,
nothing smaller than 6px, palette teal/indigo/amber/white/rose/slate.
"""
T, TD, TL = "#2dd4bf", "#0f766e", "#99f6e4"
I, ID = "#6366f1", "#4338ca"
A, AD = "#fbbf24", "#b45309"
C, R, RD = "#f1f5f9", "#fb7185", "#be123c"
SL, SLD = "#94a3b8", "#64748b"
SH = "#020617"

def sh(cx=48, cy=88, rx=26, ry=4, o=".2"):
    return '<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="%s" opacity="%s"/>' % (cx, cy, rx, ry, SH, o)

N = {}

# --- school with flag (ecole) ---
N["ecole"] = sh() + (
 '<rect x="14" y="40" width="68" height="42" rx="6" fill="%s"/>'
 '<path d="M8 40 48 16l40 24z" fill="%s"/>'
 '<rect x="38" y="58" width="20" height="24" rx="4" fill="%s"/>'
 '<rect x="24" y="50" width="10" height="10" rx="2" fill="%s"/>'
 '<rect x="62" y="50" width="10" height="10" rx="2" fill="%s"/>'
 '<path d="M48 16V4h16l-4 5 4 5H48" fill="%s"/>'
) % (T, ID, AD, TL, TL, R)

# --- madrasa: arched gateway with dome ---
N["madrasa"] = sh() + (
 '<rect x="16" y="46" width="64" height="36" rx="4" fill="%s"/>'
 '<path d="M16 46c0-10 14-18 32-18s32 8 32 18z" fill="%s"/>'
 '<path d="M34 82V64a14 14 0 0 1 28 0v18z" fill="%s"/>'
 '<circle cx="48" cy="26" r="5" fill="%s"/>'
 '<rect x="22" y="56" width="8" height="12" rx="2" fill="%s"/>'
 '<rect x="66" y="56" width="8" height="12" rx="2" fill="%s"/>'
) % (C, T, ID, A, TL, TL)

# --- souk: striped awning + counter ---
N["souk"] = sh() + (
 '<path d="M10 44h76v10H10z" fill="%s"/>'
 '<path d="M10 44c8 0 8-12 16-12s8 12 16 12 8-12 16-12 8 12 16 12 8-12 12-8" fill="%s"/>'
 '<rect x="18" y="54" width="60" height="26" rx="4" fill="%s"/>'
 '<rect x="28" y="60" width="16" height="14" rx="3" fill="%s"/>'
 '<rect x="52" y="60" width="16" height="14" rx="3" fill="%s"/>'
) % (A, AD, C, T, I)

# --- dar: plain house with door and window ---
N["dar"] = sh() + (
 '<rect x="16" y="42" width="64" height="40" rx="5" fill="%s"/>'
 '<path d="M10 44 48 18l38 26z" fill="%s"/>'
 '<rect x="40" y="58" width="16" height="24" rx="3" fill="%s"/>'
 '<circle cx="52" cy="70" r="2.6" fill="%s"/>'
 '<rect x="24" y="50" width="10" height="10" rx="2" fill="%s"/>'
 '<rect x="62" y="50" width="10" height="10" rx="2" fill="%s"/>'
) % (T, TD, AD, C, TL, TL)

# --- classe: blackboard on a stand ---
N["classe"] = sh() + (
 '<rect x="10" y="18" width="76" height="52" rx="8" fill="%s"/>'
 '<rect x="18" y="26" width="60" height="36" rx="4" fill="%s"/>'
 '<path d="M28 38h28M28 48h20" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
 '<path d="M30 70v12M66 70v12" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
 '<path d="M54 32l10 10" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
) % (ID, T, C, AD, A)

# --- kasbah: two crenellated towers ---
N["kasbah"] = sh() + (
 '<path d="M18 82V40h6v-8h6v8h6v-8h6v8h6v42z" fill="%s"/>'
 '<path d="M52 82V52h6v-8h6v8h6v-8h6v8h6v30z" fill="%s"/>'
 '<rect x="27" y="52" width="9" height="14" rx="2" fill="%s"/>'
 '<rect x="61" y="62" width="9" height="12" rx="2" fill="%s"/>'
 '<path d="M18 82h68" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
) % (C, T, ID, ID, AD)

# --- units: stack of three cards ---
N["units"] = sh() + (
 '<rect x="22" y="14" width="52" height="34" rx="6" fill="%s" opacity=".45"/>'
 '<rect x="16" y="30" width="64" height="34" rx="6" fill="%s" opacity=".7"/>'
 '<rect x="10" y="46" width="76" height="34" rx="6" fill="%s"/>'
 '<path d="M22 58h32M22 68h20" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
) % (I, I, T, C)

# --- units2: steps ---
N["units2"] = sh() + (
 '<rect x="10" y="62" width="24" height="20" rx="4" fill="%s"/>'
 '<rect x="36" y="46" width="24" height="36" rx="4" fill="%s"/>'
 '<rect x="62" y="28" width="24" height="54" rx="4" fill="%s"/>'
 '<circle cx="74" cy="18" r="7" fill="%s"/>'
) % (TD, T, I, A)

# --- numbers: dice ---
N["numbers"] = sh() + (
 '<rect x="14" y="14" width="68" height="68" rx="14" fill="%s"/>'
 '<circle cx="34" cy="34" r="6" fill="%s"/><circle cx="62" cy="34" r="6" fill="%s"/>'
 '<circle cx="48" cy="48" r="6" fill="%s"/>'
 '<circle cx="34" cy="62" r="6" fill="%s"/><circle cx="62" cy="62" r="6" fill="%s"/>'
) % (T, C, C, A, C, C)

# --- script: clay tablet with a pencil ---
N["script"] = sh() + (
 '<rect x="12" y="20" width="56" height="46" rx="8" fill="%s"/>'
 '<path d="M24 34h32M24 46h20" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
 '<path d="M58 58l20-20 8 8-20 20-10 2z" fill="%s"/>'
 '<path d="M78 38l4-4a5 5 0 0 0-7-7l-4 4z" fill="%s"/>'
) % (T, C, A, AD)

# --- about: circled information mark ---
N["about"] = sh() + (
 '<circle cx="48" cy="46" r="30" fill="%s"/>'
 '<circle cx="48" cy="30" r="5" fill="%s"/>'
 '<rect x="43" y="40" width="10" height="24" rx="5" fill="%s"/>'
) % (I, C, C)
