# -*- coding: utf-8 -*-
"""Batch C: adjectives and colours."""
from woricons import T, TD, TL, I, ID, A, AD, C, R, G, SH, sh, W

W["nouveau"] = sh() + (
 '<path d="M40 14l6 16 16 6-16 6-6 16-6-16-16-6 16-6z" fill="%s"/>'
 '<path d="M68 52l4 10 10 4-10 4-4 10-4-10-10-4 10-4z" fill="%s"/>'
 '<circle cx="24" cy="62" r="6" fill="%s"/>'
) % (A, T, I)

W["petit"] = sh() + (
 '<rect x="10" y="26" width="26" height="26" rx="6" fill="%s" opacity=".35"/>'
 '<rect x="44" y="44" width="14" height="14" rx="4" fill="%s"/>'
 '<path d="M46 24h30M46 32h20" stroke="%s" stroke-width="4" stroke-linecap="round" opacity=".5"/>'
) % (TD, T, TD)

W["grand"] = sh() + (
 '<rect x="8" y="20" width="20" height="20" rx="5" fill="%s" opacity=".35"/>'
 '<rect x="34" y="20" width="54" height="54" rx="10" fill="%s"/>'
 '<path d="M46 40h30M46 52h20" stroke="%s" stroke-width="4" stroke-linecap="round" opacity=".55"/>'
) % (TD, T, TD)

W["long"] = sh() + (
 '<rect x="8" y="40" width="60" height="14" rx="7" fill="%s"/>'
 '<path d="M68 47h18" stroke="%s" stroke-width="7" stroke-linecap="round"/>'
 '<path d="M78 39l9 8-9 8" stroke="%s" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
 '<rect x="8" y="62" width="24" height="10" rx="5" fill="%s" opacity=".4"/>'
) % (T, T, T, TD)

W["noir"] = sh() + (
 '<circle cx="48" cy="46" r="28" fill="%s"/>'
 '<circle cx="40" cy="38" r="7" fill="%s" opacity=".35"/>'
 '<path d="M30 78h36" stroke="%s" stroke-width="6" stroke-linecap="round" opacity=".5"/>'
) % ("#0b1220", C, TD)

W["blanc"] = sh() + (
 '<circle cx="48" cy="46" r="28" fill="%s"/>'
 '<path d="M32 34a20 20 0 0 1 14-8" stroke="%s" stroke-width="6" fill="none" stroke-linecap="round" opacity=".8"/>'
 '<path d="M30 78h36" stroke="%s" stroke-width="6" stroke-linecap="round" opacity=".5"/>'
) % (C, "#fff", TD)

W["sombre"] = sh() + (
 '<circle cx="48" cy="46" r="28" fill="%s"/>'
 '<path d="M58 22A24 24 0 1 0 58 70a20 20 0 0 1 0-48z" fill="%s"/>'
 '<circle cx="68" cy="34" r="3" fill="%s"/>'
) % ("#1e1b4b", ID, A)

W["rouge"] = sh() + (
 '<circle cx="48" cy="46" r="28" fill="%s"/>'
 '<path d="M32 34a20 20 0 0 1 12-7" stroke="%s" stroke-width="6" fill="none" stroke-linecap="round" opacity=".7"/>'
 '<path d="M30 78h36" stroke="%s" stroke-width="6" stroke-linecap="round" opacity=".5"/>'
) % ("#e11d48", "#fff", TD)

W["vieux"] = sh() + (
 '<path d="M22 14h52v12c0 12-10 22-22 24v8c12 2 22 12 22 24v6H22v-6c0-12 10-22 22-24v-8c-12-2-22-12-22-24z" fill="%s"/>'
 '<path d="M22 26h52" stroke="%s" stroke-width="4" opacity=".5"/>'
 '<path d="M26 74h44" stroke="%s" stroke-width="4" opacity=".5"/>'
 '<circle cx="48" cy="46" r="6" fill="%s"/>'
) % (AD, "#78350f", "#78350f", A)
