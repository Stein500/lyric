#!/usr/bin/env python3
"""Série « FLEURS » · quatre films, une chanson chacun, images de fleurs féminines.

Réutilise le moteur de films3.py (typographie, grain, travelling, montage audio).
Chaque film a sa palette : rose poudré, lilas, ivoire, bordeaux.

    python3 films4.py --stills          # planches de contrôle
    python3 films4.py --audio           # bandes seules
    python3 films4.py                   # les 4 films
"""
import os
import sys

import films3 as E

E.ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets4")

CREAM = E.CREAM
INK = (0x22, 0x16, 0x14)

FILMS = [
    dict(key="rose", design="fleur", title="TU ES TROP BELLE",
         track="Tu es trop belle.mp3", lrc="Tu es trop belle.txt",
         first=19.95, last=44.00, tail=3.0,
         photos=["flo-01", "flo-05", "flo-06", "flo-01"],
         accent=(0xE0, 0xB0, 0xA8), veil=(0x2A, 0x14, 0x18)),
    dict(key="lilas", design="fleur", title="NONVI KONOU",
         track="Nonvi Konou.mp3", lrc="Nonvi konou.txt",
         first=15.61, last=33.11, tail=3.2,
         photos=["flo-03", "flo-08", "flo-02", "flo-03"],
         accent=(0xC6, 0xAE, 0xD6), veil=(0x1E, 0x16, 0x28)),
    dict(key="ivoire", design="fleur", title="ENTRE TES MAINS",
         track="Entre tes mains.mp3", lrc="Entre tes mains.txt",
         first=10.03, last=33.31, tail=3.5,
         photos=["flo-04", "flo-05", "flo-08", "flo-04"],
         accent=(0xF0, 0xE7, 0xD8), veil=(0x22, 0x1C, 0x17)),
    dict(key="bordeaux", design="fleur", title="DÈS LE DÉBUT",
         track="Dès le début.mp3", lrc="Dès le début- Jésus-Christ sauveur.txt",
         first=19.43, last=37.53, tail=3.5,
         photos=["flo-07", "flo-02", "flo-06", "flo-07"],
         accent=(0xC2, 0x5A, 0x50), veil=(0x24, 0x10, 0x0F)),
]


def layer_fleur(title, l1, l2, end=False):
    from PIL import Image, ImageDraw
    A = E.ACCENT
    L = Image.new("RGBA", (E.W, E.H), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    # cadre intérieur double, très fin
    for inset, alpha in ((46, 120), (58, 70)):
        d.rectangle([inset, inset, E.W - inset, E.H - inset],
                    outline=A + (alpha,), width=1)
    # titre en haut
    E.tracked(d, (E.W // 2, 136), title, E.F("Montserrat.ttf", 23), A + (232,), 8.2, anchor_mid=True)
    E.tracked(d, (E.W // 2, 176), "DSKY WTBW", E.F("Montserrat.ttf", 17),
              A + (150,), 6.0, anchor_mid=True)
    if end:
        f1 = E.F("PlayfairDisplay.ttf", 104)
        E.tracked(d, (E.W // 2, 880), "DSKY WTBW", f1, CREAM + (255,), 6, anchor_mid=True)
        d.line([E.W // 2 - 90, 1044, E.W // 2 + 90, 1044], fill=A + (220,), width=2)
        E.tracked(d, (E.W // 2, 1082), title, E.F("Montserrat.ttf", 26), A + (235,), 7, anchor_mid=True)
    else:
        BASE = 1430
        blocks = []
        if l1:
            f1, ls, sz = E.fit(d, l1, "PlayfairDisplay.ttf", 860, [86, 78, 70, 62, 54], 3)
            blocks.append((f1, ls, int(sz * 1.16), CREAM + (255,)))
        if l2:
            f2 = E.F("PlayfairDisplay-Italic.ttf", 60)
            soft = tuple(int(a * 0.35 + c * 0.65) for a, c in zip(A, CREAM))
            blocks.append((f2, E.wrap(d, l2, f2, 800)[:3], 76, soft + (250,)))
        tot = sum(len(b[1]) * b[2] for b in blocks) + 74 * (len(blocks) - 1 if blocks else 0)
        y = BASE - tot
        for k, (f, ls, lh, col) in enumerate(blocks):
            if k:
                y += 26
                d.line([E.W // 2 - 70, y, E.W // 2 + 70, y], fill=A + (215,), width=2)
                y += 48
            for ln in ls:
                tw = d.textlength(ln, font=f)
                d.text(((E.W - tw) / 2 + 2, y + 3), ln, font=f, fill=(0, 0, 0, 115))
                d.text(((E.W - tw) / 2, y), ln, font=f, fill=col)
                y += lh
    E.sigil(d, E.W // 2 - 106, 1791, 19, A + (240,), 2)
    E.tracked(d, (E.W // 2 - 72, 1777), "DSKY WTBW", E.F("Montserrat.ttf", 30), A + (250,), 7.0)
    return L


E.LAYER["fleur"] = layer_fleur


def prepared(film):
    E.ACCENT = film["accent"]
    E.VEIL = film["veil"]


def main():
    args = sys.argv[1:]
    stills_only = "--stills" in args
    audio_only = "--audio" in args
    keys = [a for a in args if not a.startswith("-")] or [f["key"] for f in FILMS]
    for film in FILMS:
        if film["key"] not in keys:
            continue
        prepared(film)
        cards, t0, t1 = E.build_cards(film)
        film["cstart"] = t0
        dur = t1 - t0
        print(film["key"], "%.2f s" % dur, len(cards), "cartes")
        if stills_only:
            E.stills(film, cards, t0, t1)
            continue
        if audio_only:
            print(" audio", E.build_audio(film, dur))
            continue
        audio = os.path.join(E.CACHE, "one_%s.m4a" % film["key"])
        if not os.path.exists(audio):
            E.build_audio(film, dur)
        out = os.path.join(E.LIV, "FILM-FLEUR-%s-9x16.mp4" % film["key"].upper())
        E.render(film, cards, t0, t1, audio, out)


if __name__ == "__main__":
    main()
