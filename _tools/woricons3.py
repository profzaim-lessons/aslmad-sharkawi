# -*- coding: utf-8 -*-
"""Fixes for the weaker word icons (v4)."""
from woricons import T, TD, TL, I, ID, A, AD, C, R, G, SH, sh, W

# moon: fat crescent + star
W["lune"] = sh() + (
 '<path d="M62 10a38 38 0 1 0 0 76 30 30 0 0 1 0-76z" fill="%s"/>'
 '<circle cx="72" cy="30" r="4" fill="%s" opacity=".8"/>'
 '<circle cx="66" cy="52" r="3" fill="%s" opacity=".6"/>'
 '<path d="M24 22l3.4 7.6 8 1-6 5.6 1.6 8-7-4-7 4 1.6-8-6-5.6 8-1z" fill="%s"/>'
) % (TL, TD, TD, A)

# eagle: head + spread wing + beak
W["aigle"] = sh() + (
 '<path d="M6 44c16-8 30-4 38 8l-10 10-16-4z" fill="%s"/>'
 '<path d="M90 44c-16-8-30-4-38 8l10 10 16-4z" fill="%s"/>'
 '<circle cx="48" cy="40" r="18" fill="%s"/>'
 '<path d="M48 50l-8 10 8 6 8-6z" fill="%s"/>'
 '<circle cx="40" cy="34" r="4" fill="%s"/>'
 '<circle cx="56" cy="34" r="4" fill="%s"/>'
 '<path d="M42 20c4-6 8-6 12 0" stroke="%s" stroke-width="5" fill="none" stroke-linecap="round"/>'
) % (TD, TD, "#7c4a21", A, C, C, AD)

# shadow: figure + cast shadow on ground
W["ombre"] = sh(52, 84, 34, 6, ".4") + (
 '<circle cx="38" cy="24" r="12" fill="%s"/>'
 '<path d="M20 74c0-13 8-22 18-22s18 9 18 22z" fill="%s"/>'
 '<ellipse cx="66" cy="76" rx="24" ry="9" fill="%s" opacity=".45"/>'
 '<path d="M56 20l12 6" stroke="%s" stroke-width="4" stroke-linecap="round" opacity=".7"/>'
) % (I, ID, SH, A)

# cliff: rock face over water
W["falaise"] = sh() + (
 '<path d="M8 76V22l22-8 10 14 12-6 14 10 12-4v48z" fill="%s"/>'
 '<path d="M8 46l22 8 10-14 12 12 14-8 12 6" fill="none" stroke="%s" stroke-width="5" opacity=".55"/>'
 '<path d="M8 76h80v6H8z" fill="%s"/>'
 '<path d="M6 84c10-6 18 4 28 0s18-6 28 0 18 4 28 0" fill="none" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
) % (TD, C, TL, TL)

# oasis: palm over water
W["oasis"] = sh() + (
 '<ellipse cx="48" cy="72" rx="40" ry="14" fill="%s"/>'
 '<ellipse cx="48" cy="70" rx="26" ry="8" fill="%s" opacity=".85"/>'
 '<path d="M44 70V30" stroke="%s" stroke-width="8" stroke-linecap="round"/>'
 '<path d="M44 32c-10-8-22-6-30 2 12 6 22 4 30-2z" fill="%s"/>'
 '<path d="M44 32c10-8 22-6 30 2-12 6-22 4-30-2z" fill="%s"/>'
 '<path d="M44 30c-2-12 4-20 14-22 0 12-6 20-14 22z" fill="%s"/>'
 '<circle cx="44" cy="28" r="5" fill="%s"/>'
) % (TL, TD, AD, TD, T, TD, AD)

# hair: head with flowing strands
W["cheveux"] = sh() + (
 '<circle cx="48" cy="52" r="24" fill="%s"/>'
 '<path d="M24 52c-2-22 10-34 24-34s26 12 24 34c-2-10-8-16-14-18-4 8-18 10-26 4-4 2-6 8-8 14z" fill="%s"/>'
 '<path d="M22 54c-4 10-4 20 0 28M74 54c4 10 4 20 0 28" stroke="%s" stroke-width="6" fill="none" stroke-linecap="round"/>'
 '<circle cx="40" cy="54" r="3.4" fill="%s"/>'
 '<circle cx="56" cy="54" r="3.4" fill="%s"/>'
) % ("#f2b48a", "#5b3a1e", "#5b3a1e", SH, SH)

# ice: bright block with shine
W["glace"] = sh() + (
 '<rect x="18" y="26" width="60" height="50" rx="10" fill="%s"/>'
 '<rect x="18" y="26" width="30" height="50" rx="10" fill="%s" opacity=".55"/>'
 '<path d="M28 40l16 10M28 54l24 14" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
 '<path d="M66 16l14 8-14 8z" fill="%s"/>'
 '<path d="M18 76h60" stroke="%s" stroke-width="5" stroke-linecap="round" opacity=".7"/>'
) % (TL, C, C, A, TD)

# garden: fence + flowers + sun
W["jardin"] = sh() + (
 '<circle cx="76" cy="20" r="8" fill="%s"/>'
 '<path d="M6 74V52h84v22z" fill="%s"/>'
 '<path d="M14 52V36l6-8 6 8v16M34 52V36l6-8 6 8v16M54 52V36l6-8 6 8v16M74 52V36l6-8 6 8v16" fill="none" stroke="%s" stroke-width="6" stroke-linejoin="round"/>'
 '<circle cx="30" cy="76" r="7" fill="%s"/>'
 '<circle cx="62" cy="76" r="7" fill="%s"/>'
 '<circle cx="30" cy="76" r="3" fill="%s"/>'
 '<circle cx="62" cy="76" r="3" fill="%s"/>'
) % (A, TD, AD, R, I, A, A)

# music: note + instrument body
W["instrument-de-musique"] = sh() + (
 '<path d="M30 68V22l34-8v12L38 32v30" fill="%s"/>'
 '<ellipse cx="26" cy="70" rx="14" ry="11" fill="%s"/>'
 '<ellipse cx="60" cy="62" rx="14" ry="11" fill="%s"/>'
 '<path d="M64 22l20 6v12l-20-6z" fill="%s"/>'
 '<path d="M78 28v22" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
) % (C, T, T, A, AD)

# shoulder / back / belly: clearer silhouettes
W["epaule"] = sh() + (
 '<circle cx="52" cy="24" r="13" fill="%s"/>'
 '<path d="M20 78c0-16 12-26 26-26s22 8 26 20l-14 6c-2-6-6-10-12-10s-12 4-12 10z" fill="%s"/>'
 '<circle cx="30" cy="46" r="12" fill="%s"/>'
 '<path d="M30 58c8 0 14 4 18 10" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round"/>'
) % ("#f2b48a", "#f2b48a", A, AD)

W["dos"] = sh() + (
 '<path d="M28 78c0-30 6-52 20-52s20 22 20 52z" fill="%s"/>'
 '<path d="M48 30v46" stroke="%s" stroke-width="4" opacity=".5"/>'
 '<circle cx="48" cy="38" r="3.4" fill="%s"/><circle cx="48" cy="50" r="3.4" fill="%s"/><circle cx="48" cy="62" r="3.4" fill="%s"/>'
 '<path d="M24 62c-6 2-10 8-10 16M72 62c6 2 10 8 10 16" stroke="%s" stroke-width="7" fill="none" stroke-linecap="round"/>'
) % ("#f2b48a", "#c98a4b", "#c98a4b", "#c98a4b", "#c98a4b", "#f2b48a")

W["ventre"] = sh() + (
 '<path d="M32 12h32v20c6 6 10 16 10 26 0 14-11 24-26 24S22 72 22 58c0-10 4-20 10-26z" fill="%s"/>'
 '<circle cx="48" cy="58" r="15" fill="%s" opacity=".9"/>'
 '<path d="M48 52v12" stroke="%s" stroke-width="4" stroke-linecap="round" opacity=".6"/>'
) % ("#f2b48a", TL, "#c98a4b")
import woricons4  # noqa: E402,F401  (later overrides win)
