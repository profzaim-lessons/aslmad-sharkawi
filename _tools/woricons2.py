# -*- coding: utf-8 -*-
"""Word icons v4 — animals, body, family, food, places. Same family as woricons."""

from woricons import T, TD, TL, I, ID, A, AD, C, R, G, SH, sh, W

# ---------------- animals ----------------
W["chat"] = sh() + (
 '<path d="M22 40 20 14l22 12h12l22-12-2 26" fill="%s"/>'
 '<circle cx="48" cy="52" r="28" fill="%s"/>'
 '<circle cx="38" cy="48" r="5" fill="%s"/>'
 '<circle cx="58" cy="48" r="5" fill="%s"/>'
 '<path d="M48 58l-4 4h8z" fill="%s"/>'
 '<path d="M20 52h14M20 58h14M62 52h14M62 58h14" stroke="%s" stroke-width="3" stroke-linecap="round" opacity=".8"/>'
) % (I, I, C, C, R, C)

W["chien"] = sh() + (
 '<ellipse cx="18" cy="46" rx="10" ry="20" fill="%s"/>'
 '<ellipse cx="78" cy="46" rx="10" ry="20" fill="%s"/>'
 '<circle cx="48" cy="46" r="26" fill="%s"/>'
 '<ellipse cx="48" cy="62" rx="14" ry="11" fill="%s"/>'
 '<circle cx="38" cy="40" r="4.5" fill="%s"/>'
 '<circle cx="58" cy="40" r="4.5" fill="%s"/>'
 '<ellipse cx="48" cy="56" rx="5" ry="4" fill="%s"/>'
) % (AD, AD, "#c98a4b", C, SH, SH, SH)

W["lion"] = sh() + (
 '<circle cx="48" cy="46" r="34" fill="%s"/>'
 '<circle cx="48" cy="46" r="24" fill="%s"/>'
 '<circle cx="38" cy="42" r="4.5" fill="%s"/>'
 '<circle cx="58" cy="42" r="4.5" fill="%s"/>'
 '<path d="M48 52l-6 6h12z" fill="%s"/>'
 '<path d="M48 62c-6 0-10 3-10 6M48 62c6 0 10 3 10 6" stroke="%s" stroke-width="3" fill="none" stroke-linecap="round"/>'
) % (AD, A, SH, SH, AD, AD)

W["vache"] = sh() + (
 '<path d="M26 26c-8-6-14-4-18 0 4 6 10 8 18 6z" fill="%s"/>'
 '<path d="M70 26c8-6 14-4 18 0-4 6-10 8-18 6z" fill="%s"/>'
 '<circle cx="48" cy="46" r="26" fill="%s"/>'
 '<ellipse cx="48" cy="66" rx="16" ry="12" fill="%s"/>'
 '<circle cx="26" cy="34" r="7" fill="%s"/>'
 '<circle cx="66" cy="52" r="8" fill="%s"/>'
 '<circle cx="38" cy="42" r="4.5" fill="%s"/>'
 '<circle cx="58" cy="42" r="4.5" fill="%s"/>'
) % (C, C, C, TL, TD, TD, SH, SH)

W["mouton"] = sh() + (
 '<circle cx="30" cy="34" r="14" fill="%s"/>'
 '<circle cx="48" cy="26" r="15" fill="%s"/>'
 '<circle cx="66" cy="34" r="14" fill="%s"/>'
 '<circle cx="26" cy="52" r="12" fill="%s"/>'
 '<circle cx="70" cy="52" r="12" fill="%s"/>'
 '<circle cx="48" cy="48" r="14" fill="%s"/>'
 '<circle cx="43" cy="46" r="3.6" fill="%s"/>'
 '<circle cx="53" cy="46" r="3.6" fill="%s"/>'
 '<ellipse cx="48" cy="54" rx="4" ry="3" fill="%s"/>'
) % (C, C, C, C, C, "#475569", SH, SH, SH)

W["ne"] = sh() + (
 '<path d="M24 22 12 4l20 8z" fill="%s"/>'
 '<path d="M72 22 84 4 64 12z" fill="%s"/>'
 '<path d="M30 24h36l6 34c1 12-10 20-24 20s-25-8-24-20z" fill="%s"/>'
 '<circle cx="38" cy="44" r="4.5" fill="%s"/>'
 '<circle cx="58" cy="44" r="4.5" fill="%s"/>'
 '<ellipse cx="48" cy="64" rx="12" ry="10" fill="%s"/>'
 '<ellipse cx="48" cy="60" rx="4.5" ry="3.5" fill="%s"/>'
) % ("#94a3b8", "#94a3b8", "#94a3b8", SH, SH, TL, SH)

W["souris"] = sh() + (
 '<circle cx="20" cy="34" r="16" fill="%s"/>'
 '<circle cx="76" cy="34" r="16" fill="%s"/>'
 '<circle cx="20" cy="34" r="9" fill="%s"/>'
 '<circle cx="76" cy="34" r="9" fill="%s"/>'
 '<path d="M48 30c18 0 30 12 30 26S66 80 48 80 18 70 18 56s12-26 30-26z" fill="%s"/>'
 '<circle cx="38" cy="52" r="4" fill="%s"/>'
 '<circle cx="58" cy="52" r="4" fill="%s"/>'
 '<circle cx="48" cy="66" r="4" fill="%s"/>'
 '<path d="M48 70v8" stroke="%s" stroke-width="3" stroke-linecap="round"/>'
) % ("#94a3b8", "#94a3b8", R, R, "#cbd5e1", SH, SH, R, "#cbd5e1")

W["girafe"] = sh() + (
 '<path d="M56 14c10 0 16 6 16 14 0 6-4 10-10 12l-6 34H38l4-40c2-12 6-20 14-20z" fill="%s"/>'
 '<circle cx="66" cy="22" r="3.4" fill="%s"/>'
 '<circle cx="52" cy="34" r="4" fill="%s"/>'
 '<circle cx="50" cy="48" r="4.4" fill="%s"/>'
 '<circle cx="47" cy="62" r="4" fill="%s"/>'
 '<path d="M56 14V6M60 14V6" stroke="%s" stroke-width="3" stroke-linecap="round"/>'
) % (A, SH, AD, AD, AD, AD)

W["tigre"] = sh() + (
 '<circle cx="48" cy="46" r="28" fill="%s"/>'
 '<path d="M24 26 34 12l6 16z" fill="%s"/>'
 '<path d="M72 26 62 12l-6 16z" fill="%s"/>'
 '<path d="M30 30l4 14M66 30l-4 14M48 22v12" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
 '<circle cx="38" cy="48" r="4.5" fill="%s"/>'
 '<circle cx="58" cy="48" r="4.5" fill="%s"/>'
 '<ellipse cx="48" cy="62" rx="12" ry="9" fill="%s"/>'
 '<path d="M42 58l6 4 6-4" stroke="%s" stroke-width="3" fill="none" stroke-linecap="round"/>'
) % (A, A, A, AD, SH, SH, C, SH)

W["serpent"] = sh() + (
 '<path d="M76 18c-24-6-44 4-44 20 0 12 10 16 20 18s18 4 18 12c0 6-6 10-14 10" fill="none" stroke="%s" stroke-width="12" stroke-linecap="round"/>'
 '<path d="M76 18c-24-6-44 4-44 20 0 12 10 16 20 18s18 4 18 12c0 6-6 10-14 10" fill="none" stroke="%s" stroke-width="5" stroke-linecap="round" opacity=".8"/>'
 '<circle cx="78" cy="18" r="4" fill="%s"/>'
 '<path d="M82 22l10 4-10 4" stroke="%s" stroke-width="3" fill="none" stroke-linecap="round"/>'
) % (G, TD, SH, R)

W["abeille"] = sh() + (
 '<ellipse cx="34" cy="30" rx="16" ry="11" fill="%s" opacity=".75" transform="rotate(-25 34 30)"/>'
 '<ellipse cx="62" cy="30" rx="16" ry="11" fill="%s" opacity=".75" transform="rotate(25 62 30)"/>'
 '<ellipse cx="48" cy="52" rx="24" ry="18" fill="%s"/>'
 '<path d="M34 38v28M48 34v36M62 38v28" stroke="%s" stroke-width="5"/>'
 '<circle cx="48" cy="30" r="10" fill="%s"/>'
 '<circle cx="44" cy="29" r="2.6" fill="%s"/>'
 '<circle cx="52" cy="29" r="2.6" fill="%s"/>'
) % (C, C, A, SH, AD, SH, SH)

W["aigle"] = sh() + (
 '<path d="M8 30c14-2 22 4 26 14l-14 4z" fill="%s"/>'
 '<path d="M88 30c-14-2-22 4-26 14l14 4z" fill="%s"/>'
 '<path d="M48 22c10 0 16 8 16 18 0 14-8 26-16 34-8-8-16-20-16-34 0-10 6-18 16-18z" fill="%s"/>'
 '<circle cx="42" cy="38" r="3.4" fill="%s"/>'
 '<circle cx="54" cy="38" r="3.4" fill="%s"/>'
 '<path d="M48 44l-6 6h12z" fill="%s"/>'
) % (TD, TD, "#7c4a21", C, C, A)

W["plume"] = sh() + (
 '<path d="M74 12c-30 2-48 20-48 42 0 8 4 14 10 16 22 2 38-24 38-58z" fill="%s"/>'
 '<path d="M74 12C58 30 42 48 30 70" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round"/>'
 '<path d="M66 22 50 34M60 34 44 46" stroke="%s" stroke-width="3" stroke-linecap="round" opacity=".8"/>'
 '<path d="M30 70l-10 12" stroke="%s" stroke-width="4" stroke-linecap="round"/>'
) % (TL, TD, TD, AD)

# ---------------- body ----------------
W["main"] = sh() + (
 '<path d="M28 52V26a6 6 0 0 1 12 0v20M40 46V20a6 6 0 0 1 12 0v26M52 46V24a6 6 0 0 1 12 0v24M64 48V34a6 6 0 0 1 12 0v22c0 14-10 24-24 24s-24-8-24-22V46a6 6 0 0 1 12 0" fill="%s"/>'
 '<path d="M28 56c0 14 8 22 20 22" stroke="%s" stroke-width="4" fill="none" opacity=".5"/>'
) % ("#f2b48a", AD)

W["doigt"] = sh() + (
 '<path d="M40 78V40a8 8 0 0 1 16 0v38" fill="%s"/>'
 '<path d="M56 60h10a6 6 0 0 1 0 12H56" fill="%s"/>'
 '<circle cx="48" cy="30" r="10" fill="%s"/>'
 '<path d="M48 12v8" stroke="%s" stroke-width="4" stroke-linecap="round"/>'
) % ("#f2b48a", "#f2b48a", "#f2b48a", A)

W["oreille"] = sh() + (
 '<path d="M34 18c16-6 30 4 30 22 0 12-6 18-6 26 0 10-8 16-16 16s-14-6-14-14" fill="none" stroke="%s" stroke-width="9" stroke-linecap="round"/>'
 '<path d="M44 34c8-2 12 2 12 8s-6 8-6 14" fill="none" stroke="%s" stroke-width="6" stroke-linecap="round" opacity=".8"/>'
 '<circle cx="26" cy="46" r="5" fill="%s"/>'
) % ("#f2b48a", "#c98a4b", A)

W["bouche"] = sh() + (
 '<path d="M14 50c10-12 22-16 34-16s24 4 34 16c-10 14-22 20-34 20s-24-6-34-20z" fill="%s"/>'
 '<path d="M14 50c10-6 22-8 34-8s24 2 34 8" stroke="%s" stroke-width="4" fill="none"/>'
 '<path d="M30 62c6 4 12 6 18 6s12-2 18-6" stroke="%s" stroke-width="4" fill="none" opacity=".7"/>'
) % (R, AD, C)

W["dent"] = sh() + (
 '<path d="M22 20c0-6 8-10 26-10s26 4 26 10c0 12-6 18-8 28-2 12-4 22-10 22s-6-14-8-14-2 14-8 14-8-10-10-22c-2-10-8-16-8-28z" fill="%s"/>'
 '<path d="M26 22c8 4 36 4 44 0" stroke="%s" stroke-width="4" fill="none" opacity=".6"/>'
) % (C, TL)

W["cheveux"] = sh() + (
 '<circle cx="48" cy="46" r="26" fill="%s"/>'
 '<path d="M22 40c-6 18 0 34 10 44M34 26c-8 16-6 40 4 54M48 22c-4 20-2 44 6 58M62 26c4 16 2 36-2 52M74 34c4 14 2 30-2 42" stroke="%s" stroke-width="7" stroke-linecap="round" fill="none"/>'
 '<circle cx="42" cy="48" r="3.4" fill="%s"/>'
 '<circle cx="58" cy="48" r="3.4" fill="%s"/>'
) % ("#f2b48a", "#5b3a1e", SH, SH)

W["coeur"] = sh() + (
 '<path d="M48 82S12 58 12 36a20 20 0 0 1 36-12 20 20 0 0 1 36 12c0 22-36 46-36 46z" fill="%s"/>'
 '<path d="M30 34a10 10 0 0 1 8-8" stroke="%s" stroke-width="6" fill="none" stroke-linecap="round" opacity=".8"/>'
) % (R, C)

W["sang"] = sh() + (
 '<path d="M48 10c18 22 26 34 26 44a26 26 0 0 1-52 0c0-10 8-22 26-44z" fill="%s"/>'
 '<path d="M38 48c-3 6-4 10-4 14" stroke="%s" stroke-width="6" fill="none" stroke-linecap="round" opacity=".85"/>'
) % ("#e11d48", C)

W["visage"] = sh() + (
 '<circle cx="48" cy="48" r="34" fill="%s"/>'
 '<circle cx="36" cy="42" r="5" fill="%s"/>'
 '<circle cx="60" cy="42" r="5" fill="%s"/>'
 '<path d="M48 48v10" stroke="%s" stroke-width="4" stroke-linecap="round" opacity=".7"/>'
 '<path d="M36 64c8 6 16 6 24 0" stroke="%s" stroke-width="5" fill="none" stroke-linecap="round"/>'
) % ("#f2b48a", SH, SH, "#c98a4b", SH)

W["ventre"] = sh() + (
 '<path d="M30 14h36v18c8 6 12 14 12 24 0 18-13 30-30 30S18 74 18 56c0-10 4-18 12-24z" fill="%s"/>'
 '<ellipse cx="48" cy="58" rx="16" ry="14" fill="%s" opacity=".85"/>'
 '<path d="M48 50v16" stroke="%s" stroke-width="4" stroke-linecap="round" opacity=".6"/>'
) % ("#f2b48a", TL, "#c98a4b")

W["epaule"] = sh() + (
 '<path d="M22 78V52c0-14 12-22 26-22s26 8 26 22v26" fill="%s"/>'
 '<path d="M14 56c-4 6-4 14 0 20" stroke="%s" stroke-width="8" fill="none" stroke-linecap="round"/>'
 '<circle cx="48" cy="26" r="14" fill="%s"/>'
 '<path d="M40 54c4 4 12 4 16 0" stroke="%s" stroke-width="5" fill="none" stroke-linecap="round"/>'
) % ("#f2b48a", "#f2b48a", "#f2b48a", A)

W["dos"] = sh() + (
 '<path d="M32 14h32l6 40-10 30H36L26 54z" fill="%s"/>'
 '<path d="M48 24v56" stroke="%s" stroke-width="4" opacity=".55"/>'
 '<circle cx="48" cy="32" r="3" fill="%s"/><circle cx="48" cy="46" r="3" fill="%s"/><circle cx="48" cy="60" r="3" fill="%s"/>'
) % ("#f2b48a", "#c98a4b", "#c98a4b", "#c98a4b", "#c98a4b")

W["cou"] = sh() + (
 '<circle cx="48" cy="34" r="24" fill="%s"/>'
 '<rect x="38" y="54" width="20" height="22" fill="%s"/>'
 '<path d="M18 84c4-10 14-16 30-16s26 6 30 16z" fill="%s"/>'
 '<circle cx="40" cy="32" r="3.6" fill="%s"/>'
 '<circle cx="56" cy="32" r="3.6" fill="%s"/>'
) % ("#f2b48a", "#f2b48a", I, SH, SH)

W["os"] = sh() + (
 '<path d="M30 62 62 30" stroke="%s" stroke-width="14" stroke-linecap="round"/>'
 '<circle cx="24" cy="68" r="10" fill="%s"/><circle cx="36" cy="80" r="10" fill="%s"/>'
 '<circle cx="72" cy="20" r="10" fill="%s"/><circle cx="60" cy="8" r="10" fill="%s"/>'
) % (C, C, C, C, C)

# ---------------- family ----------------
def _person(scale=1.0, col=T, hair="#5b3a1e"):
    return ('<circle cx="48" cy="28" r="14" fill="%s"/>'
            '<path d="M20 82c0-16 12-26 28-26s28 10 28 26z" fill="%s"/>'
            '<path d="M34 22a14 14 0 0 1 28 0c-8-4-20-4-28 0z" fill="%s"/>') % ("#f2b48a", col, hair)

W["pere"] = sh() + _person(col=I)
W["mere"] = sh() + (
 '<circle cx="48" cy="30" r="15" fill="%s"/>'
 '<path d="M20 82c0-16 12-26 28-26s28 10 28 26z" fill="%s"/>'
 '<path d="M30 26c0-12 8-18 18-18s18 6 18 18c-4-6-10-8-18-8s-14 2-18 8z" fill="%s"/>'
) % ("#f2b48a", R, "#5b3a1e")

W["enfant"] = sh() + (
 '<circle cx="48" cy="34" r="18" fill="%s"/>'
 '<path d="M26 82c0-13 10-21 22-21s22 8 22 21z" fill="%s"/>'
 '<circle cx="41" cy="32" r="3.4" fill="%s"/>'
 '<circle cx="55" cy="32" r="3.4" fill="%s"/>'
 '<path d="M42 42c4 3 8 3 12 0" stroke="%s" stroke-width="3.4" fill="none" stroke-linecap="round"/>'
) % ("#f2b48a", G, SH, SH, AD)

W["famille"] = sh() + (
 '<circle cx="30" cy="34" r="12" fill="%s"/>'
 '<path d="M10 82c0-12 9-20 20-20s20 8 20 20z" fill="%s"/>'
 '<circle cx="66" cy="34" r="12" fill="%s"/>'
 '<path d="M46 82c0-12 9-20 20-20s20 8 20 20z" fill="%s"/>'
 '<circle cx="48" cy="52" r="9" fill="%s"/>'
 '<path d="M36 82c0-8 6-13 12-13s12 5 12 13z" fill="%s"/>'
) % ("#f2b48a", I, "#f2b48a", R, "#f2b48a", A)

W["amitie"] = sh() + (
 '<circle cx="32" cy="38" r="13" fill="%s"/>'
 '<path d="M12 82c0-13 9-21 20-21s20 8 20 21z" fill="%s"/>'
 '<circle cx="64" cy="38" r="13" fill="%s"/>'
 '<path d="M44 82c0-13 9-21 20-21s20 8 20 21z" fill="%s"/>'
 '<path d="M48 44c-6-8-18-4-18 4 0 6 10 12 18 18 8-6 18-12 18-18 0-8-12-12-18-4z" fill="%s"/>'
) % ("#f2b48a", T, "#f2b48a", I, R)

W["personne-gee"] = sh() + (
 '<circle cx="42" cy="26" r="13" fill="%s"/>'
 '<path d="M28 82V50c0-8 6-14 14-14s14 6 14 14v32z" fill="%s"/>'
 '<path d="M56 40c8 4 12 12 12 22v20" stroke="%s" stroke-width="7" fill="none" stroke-linecap="round"/>'
 '<path d="M34 26a13 13 0 0 1 16 0" stroke="%s" stroke-width="6" fill="none" stroke-linecap="round"/>'
) % ("#f2b48a", I, AD, C)

W["grand-pere"] = sh() + (
 '<circle cx="48" cy="34" r="20" fill="%s"/>'
 '<path d="M30 44c0 12 8 20 18 20s18-8 18-20c0 6-8 10-18 10s-18-4-18-10z" fill="%s"/>'
 '<path d="M22 82c0-13 11-21 26-21s26 8 26 21z" fill="%s"/>'
 '<circle cx="41" cy="32" r="3.4" fill="%s"/>'
 '<circle cx="55" cy="32" r="3.4" fill="%s"/>'
) % ("#f2b48a", C, I, SH, SH)

W["roi"] = sh() + (
 '<path d="M12 66 10 26l20 12 18-22 18 22 20-12-2 40z" fill="%s"/>'
 '<rect x="12" y="66" width="72" height="14" rx="5" fill="%s"/>'
 '<circle cx="10" cy="24" r="5" fill="%s"/>'
 '<circle cx="48" cy="14" r="5" fill="%s"/>'
 '<circle cx="86" cy="24" r="5" fill="%s"/>'
 '<circle cx="48" cy="60" r="6" fill="%s"/>'
) % (A, AD, R, R, R, R)

# ---------------- food ----------------
W["lait"] = sh() + (
 '<path d="M34 20h28v10l8 12v36a6 6 0 0 1-6 6H32a6 6 0 0 1-6-6V42l8-12z" fill="%s"/>'
 '<rect x="34" y="16" width="28" height="8" rx="3" fill="%s"/>'
 '<path d="M26 50h44v28a6 6 0 0 1-6 6H32a6 6 0 0 1-6-6z" fill="%s"/>'
 '<path d="M36 62c4-4 8-4 12 0s8 4 12 0" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round" opacity=".6"/>'
) % (C, I, C, TL)

W["the"] = sh() + (
 '<path d="M16 40h52v12a22 22 0 0 1-22 22H38a22 22 0 0 1-22-22z" fill="%s"/>'
 '<path d="M68 44h8a10 10 0 0 1 0 20h-8" fill="none" stroke="%s" stroke-width="7"/>'
 '<path d="M30 32c0-8 8-10 8-18" stroke="%s" stroke-width="5" fill="none" stroke-linecap="round"/>'
 '<path d="M46 32c0-8 8-10 8-18" stroke="%s" stroke-width="5" fill="none" stroke-linecap="round"/>'
 '<path d="M12 80h64" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
 '<path d="M78 22c8 4 10 12 8 18-8-2-11-10-8-18z" fill="%s"/>'
) % (T, TD, C, C, AD, G)

W["miel"] = sh() + (
 '<path d="M30 34h36l6 30a10 10 0 0 1-10 12H34a10 10 0 0 1-10-12z" fill="%s"/>'
 '<rect x="28" y="24" width="40" height="12" rx="5" fill="%s"/>'
 '<path d="M34 52h28M32 64h32" stroke="%s" stroke-width="4" opacity=".55"/>'
 '<path d="M48 78c0-8 4-12 10-14-2 8-4 12-10 14z" fill="%s"/>'
) % (A, AD, AD, TD)

W["viande"] = sh() + (
 '<path d="M64 18c14 0 22 10 22 22 0 16-12 26-28 26-8 0-14-2-20-6L20 78a8 8 0 0 1-12-10l18-20c-2-6-2-12 0-18 4-8 14-12 26-12z" fill="%s"/>'
 '<path d="M70 26c6 2 10 8 10 14" stroke="%s" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>'
 '<circle cx="34" cy="34" r="7" fill="%s"/>'
) % ("#e11d48", C, C)

W["pomme"] = sh() + (
 '<path d="M48 26c14 0 26 12 26 26S62 82 48 82 22 66 22 52s12-26 26-26z" fill="%s"/>'
 '<path d="M48 26c0-8 4-14 12-16 0 10-4 16-12 16z" fill="%s"/>'
 '<path d="M48 24V12" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
 '<path d="M34 40c-4 4-6 8-6 12" stroke="%s" stroke-width="5" fill="none" stroke-linecap="round" opacity=".6"/>'
) % ("#e11d48", G, AD, C)

W["ananas"] = sh() + (
 '<path d="M48 30c14 0 24 12 24 28s-10 26-24 26-24-10-24-26 10-28 24-28z" fill="%s"/>'
 '<path d="M40 34 36 76M56 34l4 42M48 30v48" stroke="%s" stroke-width="4" opacity=".55"/>'
 '<path d="M48 28c-8-4-12-10-12-18 8 0 12 6 12 18z" fill="%s"/>'
 '<path d="M48 28c8-4 12-10 12-18-8 0-12 6-12 18z" fill="%s"/>'
 '<path d="M48 28c-2-8 0-14 4-18 2 8 0 14-4 18z" fill="%s"/>'
) % (A, AD, G, G, "#65a30d")

# ---------------- school, place, object ----------------
W["ecole"] = sh() + (
 '<path d="M48 12 84 28v6H12v-6z" fill="%s"/>'
 '<rect x="18" y="36" width="60" height="40" rx="5" fill="%s"/>'
 '<rect x="38" y="54" width="20" height="22" rx="3" fill="%s"/>'
 '<rect x="24" y="44" width="10" height="10" rx="2" fill="%s"/>'
 '<rect x="62" y="44" width="10" height="10" rx="2" fill="%s"/>'
 '<rect x="46" y="16" width="4" height="12" fill="%s"/>'
 '<circle cx="48" cy="14" r="4" fill="%s"/>'
) % (ID, T, C, TL, TL, AD, A)

W["stylo"] = sh() + (
 '<path d="M64 8l24 24-52 52H12V60z" fill="%s"/>'
 '<path d="M56 16l24 24" stroke="%s" stroke-width="5"/>'
 '<path d="M12 60l16 16-16 8z" fill="%s"/>'
 '<path d="M12 84l12-8-4-4z" fill="%s"/>'
) % (I, ID, A, AD)

W["ecriture"] = sh() + (
 '<path d="M18 14h40a8 8 0 0 1 8 8v56a8 8 0 0 1-8 8H18z" fill="%s"/>'
 '<path d="M26 30h24M26 42h24M26 54h16" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
 '<path d="M62 22l20 20-30 30H34l-2-18z" fill="%s"/>'
) % (C, TL, A)

W["lecture"] = sh() + (
 '<path d="M8 26h32a8 8 0 0 1 8 8v42H16a8 8 0 0 1-8-8z" fill="%s"/>'
 '<path d="M88 26H56a8 8 0 0 0-8 8v42h32a8 8 0 0 0 8-8z" fill="%s"/>'
 '<path d="M16 34h24v32H16z" fill="%s" opacity=".9"/>'
 '<path d="M56 34h24v32H56z" fill="%s" opacity=".9"/>'
 '<circle cx="70" cy="20" r="10" fill="%s"/>'
 '<path d="M74 24l8 8" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
) % (ID, ID, C, C, A, AD)

W["maison"] = sh() + (
 '<path d="M10 44 48 16l38 28z" fill="%s"/>'
 '<rect x="18" y="44" width="60" height="36" rx="5" fill="%s"/>'
 '<rect x="40" y="58" width="16" height="22" rx="4" fill="%s"/>'
 '<rect x="24" y="52" width="11" height="11" rx="2" fill="%s"/>'
 '<rect x="61" y="52" width="11" height="11" rx="2" fill="%s"/>'
) % (ID, T, AD, TL, TL)

W["mur"] = sh() + (
 '<rect x="10" y="24" width="76" height="52" rx="4" fill="%s"/>'
 '<path d="M10 42h76M10 60h76M34 24v18M60 24v18M24 42v18M48 42v18M72 42v18" stroke="%s" stroke-width="4"/>'
 '<path d="M10 78h76" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
) % ("#cbd5e1", "#94a3b8", TD)

W["chaise"] = sh() + (
 '<path d="M26 12h12v44H26z" fill="%s"/>'
 '<rect x="26" y="46" width="48" height="12" rx="4" fill="%s"/>'
 '<path d="M30 58v22M70 58v22" stroke="%s" stroke-width="7" stroke-linecap="round"/>'
 '<path d="M26 28h10" stroke="%s" stroke-width="5" stroke-linecap="round" opacity=".6"/>'
) % (I, T, AD, C)

W["route"] = sh() + (
 '<path d="M32 84 42 16h12l10 68z" fill="%s"/>'
 '<path d="M48 24v10M48 44v10M48 64v10" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
 '<path d="M6 84h36M54 84h36" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
) % ("#334155", A, TD)

W["pont"] = sh() + (
 '<path d="M6 60c14-24 32-36 42-36s28 12 42 36" fill="none" stroke="%s" stroke-width="10" stroke-linecap="round"/>'
 '<rect x="4" y="60" width="88" height="10" rx="4" fill="%s"/>'
 '<path d="M20 70v14M48 70v14M76 70v14" stroke="%s" stroke-width="7" stroke-linecap="round"/>'
 '<path d="M6 84h84" stroke="%s" stroke-width="5" stroke-linecap="round" opacity=".6"/>'
) % (T, C, AD, TD)

W["village"] = sh() + (
 '<path d="M8 48 24 34l16 14z" fill="%s"/>'
 '<rect x="12" y="48" width="24" height="30" rx="3" fill="%s"/>'
 '<path d="M44 40 62 24l18 16z" fill="%s"/>'
 '<rect x="48" y="40" width="28" height="38" rx="3" fill="%s"/>'
 '<rect x="58" y="58" width="9" height="20" rx="2" fill="%s"/>'
 '<path d="M4 78h88" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
) % (AD, T, AD, TD, A, TD)

W["ville"] = sh() + (
 '<rect x="10" y="34" width="20" height="46" rx="3" fill="%s"/>'
 '<rect x="34" y="16" width="24" height="64" rx="3" fill="%s"/>'
 '<rect x="62" y="42" width="24" height="38" rx="3" fill="%s"/>'
 '<path d="M38 24h4M46 24h4M38 34h4M46 34h4M38 44h4M46 44h4" stroke="%s" stroke-width="3"/>'
 '<path d="M16 42h8M16 52h8M68 50h12M68 60h12" stroke="%s" stroke-width="3" opacity=".7"/>'
 '<path d="M4 80h88" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
) % (TD, T, I, C, C, AD)

W["culture"] = sh() + (
 '<path d="M24 80V44a24 24 0 0 1 48 0v36z" fill="%s"/>'
 '<path d="M36 80V46a12 12 0 0 1 24 0v34z" fill="%s"/>'
 '<path d="M48 10l4 10 10 1-7 7 2 10-9-5-9 5 2-10-7-7 10-1z" fill="%s"/>'
 '<path d="M18 82h60" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
) % (TD, "#020617", A, TD)

W["instrument-de-musique"] = sh() + (
 '<path d="M38 16c14 0 22 10 22 24 0 10-4 18-4 26 0 8 4 12 4 12H28s6-6 6-16c0-8-4-14-4-22 0-14 8-24 8-24z" fill="%s"/>'
 '<path d="M40 40c6-2 10 2 10 8s-4 10-10 10" fill="none" stroke="%s" stroke-width="4"/>'
 '<path d="M60 20c10 4 14 14 12 26" fill="none" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
 '<circle cx="76" cy="60" r="12" fill="%s"/>'
 '<path d="M86 60V30" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
) % (AD, C, A, A, AD)

def svg(name, cls="wi"):
    body = W.get(name)
    if not body:
        return ''
    return '<svg class="%s" viewBox="0 0 96 96" aria-hidden="true">%s</svg>' % (cls, body)
