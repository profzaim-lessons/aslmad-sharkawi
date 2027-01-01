# -*- coding: utf-8 -*-
from woricons import T, TD, TL, I, ID, A, AD, C, R, G, SH, sh, W

W["lune"] = sh() + (
 '<path d="M60 10A38 38 0 1 0 60 86A46 46 0 0 1 60 10Z" fill="%s"/>'
 '<circle cx="70" cy="28" r="4" fill="%s" opacity=".75"/>'
 '<circle cx="64" cy="48" r="3" fill="%s" opacity=".55"/>'
 '<path d="M26 20l3.2 7.2 7.6 1-5.8 5.2 1.6 7.6-6.6-3.8-6.6 3.8 1.6-7.6-5.8-5.2 7.6-1z" fill="%s"/>'
) % (TL, TD, TD, A)

W["falaise"] = sh() + (
 '<path d="M8 76V24l20-8 12 14 10-6 14 12 12-4v44z" fill="%s"/>'
 '<path d="M8 48l20 8 12-14 10 12 14-8 12 6" fill="none" stroke="%s" stroke-width="5" opacity=".5"/>'
 '<path d="M4 78h88v4H4z" fill="%s"/>'
 '<path d="M4 86c10-6 18 2 28-2s18-4 28 0 18 4 28 0" fill="none" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
) % ("#475569", C, TD, TL)

W["ombre"] = sh(50, 84, 32, 6, ".35") + (
 '<circle cx="34" cy="24" r="11" fill="%s"/>'
 '<path d="M18 70c0-12 7-20 16-20s16 8 16 20z" fill="%s"/>'
 '<ellipse cx="62" cy="78" rx="28" ry="8" fill="%s" opacity=".5"/>'
 '<path d="M56 26l10 5" stroke="%s" stroke-width="4" stroke-linecap="round" opacity=".7"/>'
) % (ID, I, SH, A)
import woricons5  # noqa
