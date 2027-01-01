# -*- coding: utf-8 -*-
"""Word icons v4 — batch A: everyday objects, actions, people, animals."""
from woricons import T, TD, TL, I, ID, A, AD, C, R, G, SH, sh, W

# --- objects / nature ---
W["porte"] = sh() + (
 '<rect x="18" y="12" width="60" height="72" rx="8" fill="%s"/>'
 '<rect x="26" y="20" width="44" height="56" rx="5" fill="%s"/>'
 '<path d="M26 20h44v56H26z" fill="none" stroke="%s" stroke-width="3" opacity=".5"/>'
 '<circle cx="62" cy="50" r="4" fill="%s"/>'
 '<path d="M40 32h16M40 44h16M40 56h10" stroke="%s" stroke-width="4" stroke-linecap="round" opacity=".65"/>'
) % (AD, "#a16207", AD, A, AD)

W["nuage"] = sh() + (
 '<circle cx="32" cy="40" r="17" fill="%s"/>'
 '<circle cx="56" cy="32" r="21" fill="%s"/>'
 '<circle cx="74" cy="44" r="14" fill="%s"/>'
 '<rect x="16" y="42" width="66" height="22" rx="11" fill="%s"/>'
 '<circle cx="40" cy="34" r="8" fill="%s" opacity=".5"/>'
) % (TL, C, TL, C, "#fff")

W["herbe"] = sh() + (
 '<path d="M12 82c8-26 18-40 30-42-2 20-10 34-22 42z" fill="%s"/>'
 '<path d="M84 82c-8-26-18-40-30-42 2 20 10 34 22 42z" fill="%s"/>'
 '<path d="M48 82V44c0-12 4-22 10-28 2 18-2 34-10 44z" fill="%s"/>'
 '<path d="M48 82c-6-10-10-22-10-34 8 6 12 18 10 34z" fill="%s"/>'
 '<path d="M8 84h80" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
) % (TD, TD, T, G, AD)

W["eclair"] = sh() + (
 '<circle cx="34" cy="30" r="16" fill="%s"/>'
 '<circle cx="58" cy="24" r="18" fill="%s"/>'
 '<rect x="20" y="32" width="56" height="16" rx="8" fill="%s"/>'
 '<path d="M54 44 38 72h12l-6 20 22-30H52l8-18z" fill="%s"/>'
) % (TL, C, C, A)

W["livre"] = sh() + (
 '<rect x="20" y="12" width="56" height="72" rx="7" fill="%s"/>'
 '<rect x="20" y="12" width="14" height="72" rx="7" fill="%s"/>'
 '<path d="M40 26h26M40 38h26M40 50h18" stroke="%s" stroke-width="4" stroke-linecap="round"/>'
 '<path d="M58 62l6 6 12-14" stroke="%s" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
) % (I, ID, C, A)

W["pain"] = sh() + (
 '<path d="M14 54c0-16 12-26 34-26s34 10 34 26-12 26-34 26-34-10-34-26z" fill="%s"/>'
 '<path d="M24 44c6-6 14-9 24-9s18 3 24 9" stroke="%s" stroke-width="4" fill="none" opacity=".7"/>'
 '<path d="M34 38l-4 16M48 36v18M62 38l4 16" stroke="%s" stroke-width="4" stroke-linecap="round" opacity=".7"/>'
) % ("#d97706", "#92400e", "#92400e")

W["sel"] = sh() + (
 '<path d="M28 40h40l6 34a8 8 0 0 1-8 8H30a8 8 0 0 1-8-8z" fill="%s"/>'
 '<rect x="26" y="28" width="44" height="12" rx="5" fill="%s"/>'
 '<circle cx="40" cy="58" r="2.6" fill="%s"/><circle cx="52" cy="62" r="2.6" fill="%s"/><circle cx="60" cy="54" r="2.6" fill="%s"/>'
 '<circle cx="46" cy="70" r="2.6" fill="%s"/>'
) % (C, TL, "#94a3b8", "#94a3b8", "#94a3b8", "#94a3b8")

W["chiffre"] = sh() + (
 '<rect x="12" y="24" width="72" height="48" rx="10" fill="%s"/>'
 '<path d="M28 38v20M42 38l8 20M58 38h10l-10 20h12" stroke="%s" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
) % (ID, A)

# --- animals ---
W["cheval"] = sh() + (
 '<path d="M26 30c0-10 8-16 18-16 4-6 10-6 12 0 8 4 12 12 12 22 0 8-4 14-10 18l-4 26H38l-2-20c-6-6-10-16-10-30z" fill="%s"/>'
 '<path d="M56 14c8 2 12 8 12 16-4-2-8-6-12-16z" fill="%s"/>'
 '<circle cx="44" cy="30" r="3.4" fill="%s"/>'
 '<path d="M62 22c4 2 6 6 6 10" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round" opacity=".7"/>'
) % ("#a16207", "#78350f", SH, C)

W["oiseau"] = sh() + (
 '<path d="M62 30c12 0 20 10 20 22 0 14-12 24-26 24-12 0-20-6-26-14l-14 4 8-14c-2-4-2-8 0-12l-8-12 16 2c6-8 16-10 26-10z" fill="%s"/>'
 '<circle cx="66" cy="34" r="4" fill="%s"/>'
 '<path d="M84 40l10 4-10 6z" fill="%s"/>'
 '<path d="M40 52c8 6 18 8 28 6" stroke="%s" stroke-width="4" fill="none" opacity=".5"/>'
) % (T, SH, A, TD)

W["poisson"] = sh() + (
 '<path d="M18 48c12-16 30-24 46-24 14 0 22 10 22 24s-8 24-22 24c-16 0-34-8-46-24z" fill="%s"/>'
 '<path d="M18 48 4 30v36z" fill="%s"/>'
 '<circle cx="70" cy="42" r="4" fill="%s"/>'
 '<path d="M46 36c8 4 8 20 0 24" stroke="%s" stroke-width="4" fill="none" opacity=".6"/>'
) % (TL, TD, SH, TD)

# --- people ---
W["eleve"] = sh() + (
 '<circle cx="48" cy="28" r="14" fill="%s"/>'
 '<path d="M22 82c0-14 12-24 26-24s26 10 26 24z" fill="%s"/>'
 '<path d="M28 30 48 20l20 10-20 10z" fill="%s"/>'
 '<path d="M64 30v12" stroke="%s" stroke-width="3.4" stroke-linecap="round"/>'
) % ("#f2b48a", I, A, A)

W["soeur"] = sh() + (
 '<circle cx="48" cy="30" r="15" fill="%s"/>'
 '<path d="M20 82c0-15 12-25 28-25s28 10 28 25z" fill="%s"/>'
 '<path d="M32 26c0-11 7-17 16-17s16 6 16 17c-4-6-9-8-16-8s-12 2-16 8z" fill="%s"/>'
 '<path d="M28 44c4 4 10 6 20 6s16-2 20-6" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round" opacity=".6"/>'
) % ("#f2b48a", R, "#5b3a1e", "#5b3a1e")

W["frere"] = sh() + (
 '<circle cx="48" cy="30" r="15" fill="%s"/>'
 '<path d="M20 82c0-15 12-25 28-25s28 10 28 25z" fill="%s"/>'
 '<path d="M33 24a15 15 0 0 1 30 0c-8-4-22-4-30 0z" fill="%s"/>'
 '<circle cx="42" cy="32" r="3.2" fill="%s"/>'
 '<circle cx="54" cy="32" r="3.2" fill="%s"/>'
) % ("#f2b48a", T, "#5b3a1e", SH, SH)

W["tete"] = sh() + (
 '<circle cx="48" cy="44" r="30" fill="%s"/>'
 '<path d="M26 30c0-12 10-20 22-20s22 8 22 20c-6-6-13-9-22-9s-16 3-22 9z" fill="%s"/>'
 '<circle cx="38" cy="44" r="4" fill="%s"/>'
 '<circle cx="58" cy="44" r="4" fill="%s"/>'
 '<path d="M40 60c5 4 11 4 16 0" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round"/>'
) % ("#f2b48a", "#5b3a1e", SH, SH, AD)

W["oeil"] = sh() + (
 '<path d="M8 48c12-18 26-26 40-26s28 8 40 26c-12 18-26 26-40 26S20 66 8 48z" fill="%s"/>'
 '<circle cx="48" cy="48" r="16" fill="%s"/>'
 '<circle cx="48" cy="48" r="7" fill="%s"/>'
 '<circle cx="54" cy="42" r="3" fill="%s"/>'
) % (C, I, SH, C)

W["pied"] = sh() + (
 '<path d="M34 12c8 0 12 8 12 20 0 10 4 14 8 20 6 8 6 20-4 26-12 6-26 0-28-12-2-10 4-16 4-26 0-16 2-28 8-28z" fill="%s"/>'
 '<circle cx="30" cy="34" r="3.4" fill="%s"/>'
 '<circle cx="40" cy="28" r="3" fill="%s"/>'
 '<path d="M22 74h26" stroke="%s" stroke-width="4" stroke-linecap="round" opacity=".5"/>'
) % ("#f2b48a", AD, AD, AD)

# --- actions ---
W["manger"] = sh() + (
 '<path d="M10 40h20c0-14 8-24 18-24s18 10 18 24h20v10H10z" fill="%s"/>'
 '<path d="M14 50h68c0 16-14 28-34 28S14 66 14 50z" fill="%s"/>'
 '<path d="M36 30c4-6 20-6 24 0" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round" opacity=".6"/>'
) % (AD, "#c98a4b", "#92400e")

W["boire"] = sh() + (
 '<path d="M24 20h48l-6 56a8 8 0 0 1-8 8H38a8 8 0 0 1-8-8z" fill="%s"/>'
 '<path d="M28 44h40l-3 32a6 6 0 0 1-6 6H37a6 6 0 0 1-6-6z" fill="%s"/>'
 '<path d="M72 34c10 2 14 8 14 16s-6 14-14 14" fill="none" stroke="%s" stroke-width="6"/>'
 '<path d="M34 26c4-8 24-8 28 0" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round" opacity=".7"/>'
) % (C, TL, TD, TD)

W["dormir"] = sh() + (
 '<circle cx="34" cy="40" r="18" fill="%s"/>'
 '<path d="M22 44c4 6 10 8 16 6" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round"/>'
 '<path d="M56 18h20l-20 20h20" stroke="%s" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
 '<path d="M60 50h16l-16 16h16" stroke="%s" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity=".8"/>'
 '<path d="M8 80h80" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
) % (TL, ID, I, I, ID)
import woricons6  # noqa
