# -*- coding: utf-8 -*-
"""Batch E: last words — open, colours, shapes, numbers, knowledge, horn, bride."""
from woricons import T, TD, TL, I, ID, A, AD, C, R, G, SH, sh, W

W["ouvrir"] = sh() + (
 '<path d="M18 16h30v64H18z" fill="%s"/>'
 '<path d="M24 22h18v52H24z" fill="%s" opacity=".35"/>'
 '<path d="M54 16h24v64H54z" fill="%s"/>'
 '<circle cx="70" cy="48" r="3.4" fill="%s"/>'
 '<path d="M44 48h8" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
) % (TD, C, T, A, A)

W["vert"] = sh() + (
 '<circle cx="48" cy="46" r="28" fill="%s"/>'
 '<path d="M34 58c0-16 10-26 26-28-2 16-10 26-26 28z" fill="%s"/>'
 '<path d="M36 62c6-8 12-14 20-20" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round" opacity=".7"/>'
) % ("#16a34a", "#22c55e", C)

W["jaune"] = sh() + (
 '<circle cx="48" cy="46" r="28" fill="%s"/>'
 '<circle cx="48" cy="46" r="12" fill="%s" opacity=".55"/>'
 '<path d="M48 10v8M48 74v8M12 46h8M76 46h8M22 20l6 6M68 66l6 6M74 20l-6 6M28 66l-6 6" stroke="%s" stroke-width="4" stroke-linecap="round"/>'
) % (A, C, AD)

W["rond"] = sh() + (
 '<circle cx="48" cy="46" r="30" fill="none" stroke="%s" stroke-width="9"/>'
 '<circle cx="48" cy="46" r="8" fill="%s"/>'
 '<path d="M48 46l26-16" stroke="%s" stroke-width="4" stroke-linecap="round" opacity=".7"/>'
) % (T, A, C)

W["un"] = sh() + (
 '<circle cx="48" cy="46" r="28" fill="%s" opacity=".25"/>'
 '<circle cx="48" cy="46" r="16" fill="%s"/>'
 '<path d="M26 76h44" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
) % (TD, T, TD)

W["quatre"] = sh() + (
 '<circle cx="34" cy="32" r="11" fill="%s"/><circle cx="62" cy="32" r="11" fill="%s"/>'
 '<circle cx="34" cy="62" r="11" fill="%s"/><circle cx="62" cy="62" r="11" fill="%s"/>'
) % (T, TD, TD, T)

W["savoir"] = sh() + (
 '<circle cx="44" cy="34" r="20" fill="%s"/>'
 '<path d="M44 22a12 12 0 0 1 0 24 16 16 0 0 0 0-24z" fill="%s" opacity=".5"/>'
 '<path d="M34 56h20l-3 10H37z" fill="%s"/>'
 '<path d="M74 20l4 8 8 4-8 4-4 8-4-8-8-4 8-4z" fill="%s"/>'
) % (I, C, TD, A)

W["corne"] = sh() + (
 '<path d="M22 62c0-18 14-30 30-30 10 0 18 4 22 10-10-2-16 2-18 8-2 8 4 14 12 16-6 6-14 8-22 8-14 0-24-6-24-12z" fill="%s"/>'
 '<path d="M30 56c6 4 14 6 22 4" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round" opacity=".7"/>'
 '<circle cx="34" cy="50" r="3" fill="%s"/>'
) % ("#e7e5e4", AD, SH)

W["mariee"] = sh() + (
 '<circle cx="48" cy="36" r="12" fill="%s"/>'
 '<path d="M34 52h28l6 26H28z" fill="%s"/>'
 '<path d="M30 30 48 12l18 18-8 6-10-8-10 8z" fill="%s"/>'
 '<circle cx="48" cy="26" r="3.4" fill="%s"/>'
) % ("#fda4af", C, C, A)
