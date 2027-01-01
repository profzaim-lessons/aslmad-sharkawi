# -*- coding: utf-8 -*-
"""Batch B + fixes for horse, bird, pupil."""
from woricons import T, TD, TL, I, ID, A, AD, C, R, G, SH, sh, W

# horse: head profile with mane
W["cheval"] = sh() + (
 '<path d="M20 44c0-14 10-24 24-24 6 0 10 2 14 6l10-6-4 14c4 6 6 12 6 20 0 6-2 12-6 16l-2 20H36l-2-18c-8-6-14-16-14-28z" fill="%s"/>'
 '<path d="M58 20c8 4 12 10 12 18-6-2-10-8-12-18z" fill="%s"/>'
 '<circle cx="38" cy="36" r="4" fill="%s"/>'
 '<path d="M20 44c-6 2-10 8-10 14 6-2 10-8 10-14z" fill="%s"/>'
 '<path d="M52 60c6 2 10 6 12 12" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round" opacity=".6"/>'
) % ("#a16207", "#78350f", SH, "#78350f", C)

# bird: body + wing + beak + tail
W["oiseau"] = sh() + (
 '<ellipse cx="46" cy="54" rx="26" ry="20" fill="%s"/>'
 '<circle cx="66" cy="36" r="14" fill="%s"/>'
 '<path d="M78 36l12 5-12 6z" fill="%s"/>'
 '<circle cx="70" cy="32" r="3.4" fill="%s"/>'
 '<path d="M30 48c10-4 18 2 20 12-8 4-16 0-20-12z" fill="%s"/>'
 '<path d="M22 60 6 52l6 18z" fill="%s"/>'
 '<path d="M44 74v10M56 74v10" stroke="%s" stroke-width="4" stroke-linecap="round"/>'
) % (T, T, A, SH, TD, TD, AD)

# pupil: child with satchel
W["eleve"] = sh() + (
 '<circle cx="46" cy="28" r="14" fill="%s"/>'
 '<path d="M22 82c0-14 11-24 24-24s24 10 24 24z" fill="%s"/>'
 '<rect x="58" y="42" width="20" height="26" rx="6" fill="%s"/>'
 '<path d="M64 42v-6a8 8 0 0 1 8-8" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round"/>'
 '<path d="M62 56h12" stroke="%s" stroke-width="4" stroke-linecap="round"/>'
) % ("#f2b48a", I, A, AD, AD)

# speak
W["parler"] = sh() + (
 '<path d="M12 26h44a8 8 0 0 1 8 8v22a8 8 0 0 1-8 8H34L18 76V64h-6a8 8 0 0 1-8-8V34a8 8 0 0 1 8-8z" fill="%s"/>'
 '<circle cx="26" cy="45" r="4" fill="%s"/><circle cx="40" cy="45" r="4" fill="%s"/><circle cx="54" cy="45" r="4" fill="%s"/>'
 '<path d="M72 30c8 4 12 12 12 22s-4 18-12 22" stroke="%s" stroke-width="5" fill="none" stroke-linecap="round"/>'
) % (T, C, C, C, A)

# learn
W["apprendre"] = sh() + (
 '<rect x="18" y="14" width="56" height="60" rx="8" fill="%s"/>'
 '<path d="M26 26h32M26 38h32M26 50h20" stroke="%s" stroke-width="4" stroke-linecap="round"/>'
 '<circle cx="70" cy="64" r="16" fill="%s"/>'
 '<path d="M62 64l6 6 11-12" stroke="%s" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
) % (C, TD, A, "#78350f")

# say
W["dire"] = sh() + (
 '<path d="M14 24h40a10 10 0 0 1 10 10v18a10 10 0 0 1-10 10H34L18 74V62h-4a10 10 0 0 1-10-10V34a10 10 0 0 1 10-10z" fill="%s"/>'
 '<path d="M24 38h24M24 48h16" stroke="%s" stroke-width="4" stroke-linecap="round"/>'
 '<path d="M74 32c8 6 8 26 0 32" stroke="%s" stroke-width="5" fill="none" stroke-linecap="round"/>'
) % (I, C, A)

# under
W["sous"] = sh() + (
 '<rect x="24" y="16" width="48" height="16" rx="5" fill="%s"/>'
 '<rect x="16" y="38" width="64" height="8" rx="4" fill="%s"/>'
 '<circle cx="48" cy="60" r="9" fill="%s"/>'
 '<path d="M48 68v10" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
 '<path d="M34 74h28" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
) % (I, TD, A, A, A)

# day
W["jour"] = sh() + (
 '<circle cx="48" cy="44" r="18" fill="%s"/>'
 '<g stroke="%s" stroke-width="6" stroke-linecap="round">'
 '<path d="M48 12v8"/><path d="M48 68v8"/><path d="M14 44h8"/><path d="M74 44h8"/>'
 '<path d="M24 20l6 6"/><path d="M66 62l6 6"/><path d="M72 20l-6 6"/><path d="M30 62l-6 6"/></g>'
 '<path d="M12 84h72" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
) % (A, A, TD)

# butterfly
W["papillon"] = sh() + (
 '<path d="M48 34c-6-14-20-20-30-14-8 6-6 22 6 28-12 6-14 22-6 28 10 6 24 0 30-14z" fill="%s"/>'
 '<path d="M48 34c6-14 20-20 30-14 8 6 6 22-6 28 12 6 14 22 6 28-10 6-24 0-30-14z" fill="%s"/>'
 '<path d="M48 30v40" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
 '<path d="M48 30c-2-8-6-12-12-14M48 30c2-8 6-12 12-14" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round"/>'
) % (I, T, "#1e1b4b", "#1e1b4b")

# man / woman / girl
W["homme"] = sh() + (
 '<circle cx="48" cy="28" r="15" fill="%s"/>'
 '<path d="M20 82c0-15 12-25 28-25s28 10 28 25z" fill="%s"/>'
 '<path d="M33 22a15 15 0 0 1 30 0c-8-4-22-4-30 0z" fill="%s"/>'
) % ("#f2b48a", ID, "#5b3a1e")

W["femme"] = sh() + (
 '<circle cx="48" cy="30" r="15" fill="%s"/>'
 '<path d="M28 82 40 58h16l12 24z" fill="%s"/>'
 '<path d="M30 26c0-12 8-18 18-18s18 6 18 18c-4-6-10-8-18-8s-14 2-18 8z" fill="%s"/>'
 '<circle cx="42" cy="32" r="3" fill="%s"/><circle cx="54" cy="32" r="3" fill="%s"/>'
) % ("#f2b48a", R, "#5b3a1e", SH, SH)

W["fille"] = sh() + (
 '<circle cx="48" cy="32" r="16" fill="%s"/>'
 '<path d="M30 82 40 60h16l10 22z" fill="%s"/>'
 '<path d="M28 30c0-13 8-20 20-20s20 7 20 20c-4-8-10-10-20-10s-16 2-20 10z" fill="%s"/>'
 '<path d="M28 34c-4 8-4 16 0 22M68 34c4 8 4 16 0 22" stroke="%s" stroke-width="5" fill="none" stroke-linecap="round"/>'
) % ("#f2b48a", G, "#5b3a1e", "#5b3a1e")

# nose
W["nez"] = sh() + (
 '<path d="M52 14c0 16 4 26 12 34 6 6 4 14-4 16H36c-8-2-10-10-4-16 6-6 8-10 8-18" fill="none" stroke="%s" stroke-width="9" stroke-linecap="round"/>'
 '<circle cx="34" cy="60" r="5" fill="%s"/>'
 '<circle cx="58" cy="60" r="5" fill="%s"/>'
 '<path d="M34 72c8 4 20 4 28 0" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round" opacity=".6"/>'
) % ("#f2b48a", AD, AD, AD)
import woricons7  # noqa
