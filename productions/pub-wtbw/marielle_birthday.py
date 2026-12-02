#!/usr/bin/env python3
"""MARIELLE · 3 DÉCEMBRE 2026 — deux films et deux couvertures.

Film 1 « PÉTALES » : sombre, or, chandelle — « Calm in off down ».
Film 2 « AURORE »  : clair, crème, terracotta — « Gbètché vivi ».

Les deux portent `DSKY WTBW` en bas de chaque plan, sigle à gauche.

    python3 marielle_birthday.py --stills
    python3 marielle_birthday.py --audio
    python3 marielle_birthday.py
"""
import os
import sys

import films3 as E
from PIL import Image, ImageDraw

E.ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets5")

CREAM = (0xFB, 0xF6, 0xEC)
INK = (0x1E, 0x16, 0x12)
GOLD = (0xD8, 0xB4, 0x7A)
TERRA = (0xC4, 0x79, 0x5C)


# ------------------------------------------------------------------ réglages
def grade_petales(im):
    import numpy as np
    a = np.asarray(im).astype("float32") / 255.0
    a = (a - 0.48) * 1.22 + 0.40
    a[..., 0] = a[..., 0] * 1.08
    a[..., 1] = a[..., 1] * 1.00
    a[..., 2] = a[..., 2] * 0.86
    a = a * 0.80
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype("uint8"))


def grade_aurore(im):
    import numpy as np
    a = np.asarray(im).astype("float32") / 255.0
    a = a * 1.06 + 0.045
    a[..., 0] = a[..., 0] * 1.03
    a[..., 2] = a[..., 2] * 0.97
    a = np.clip(a, 0, 1) ** 0.96
    return Image.fromarray((a * 255).astype("uint8"))


# ------------------------------------------------------------------- couches
def layer_petales(title, l1, l2, end=False):
    L = Image.new("RGBA", (E.W, E.H), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    # filet supérieur + date
    d.line([E.W // 2 - 120, 150, E.W // 2 - 26, 150], fill=GOLD + (190,), width=1)
    d.line([E.W // 2 + 26, 150, E.W // 2 + 120, 150], fill=GOLD + (190,), width=1)
    E.tracked(d, (E.W // 2, 136), "3 DÉCEMBRE 2026", E.F("Montserrat.ttf", 21), GOLD + (235,), 7.0, anchor_mid=True)

    if end:
        E.tracked(d, (E.W // 2, 760), "JOYEUX", E.F("PlayfairDisplay.ttf", 62), CREAM + (240,), 10, anchor_mid=True)
        E.tracked(d, (E.W // 2, 856), "ANNIVERSAIRE", E.F("PlayfairDisplay.ttf", 62), CREAM + (240,), 10, anchor_mid=True)
        f = E.F("PlayfairDisplay-Italic.ttf", 96)
        tw = d.textlength("Marielle.", font=f)
        d.text(((E.W - tw) / 2, 980), "Marielle.", font=f, fill=GOLD + (255,))
    else:
        BASE = 1300
        blocks = []
        if l1:
            if l1 == "MARIELLE":
                blocks.append((E.F("PlayfairDisplay.ttf", 124), ["MARIELLE"], 150, CREAM + (255,)))
            else:
                f1, ls, sz = E.fit(d, l1, "PlayfairDisplay.ttf", 860, [92, 84, 76, 68, 58], 3)
                blocks.append((f1, ls, int(sz * 1.18), CREAM + (255,)))
        if l2:
            f2 = E.F("PlayfairDisplay-Italic.ttf", 66)
            soft = tuple(int(g * 0.35 + c * 0.65) for g, c in zip(GOLD, CREAM))
            blocks.append((f2, E.wrap(d, l2, f2, 820)[:3], 84, soft + (250,)))
        tot = sum(len(b[1]) * b[2] for b in blocks) + (52 if len(blocks) > 1 else 0)
        y = BASE - tot
        for k, (f, ls, lh, col) in enumerate(blocks):
            if k:
                y += 26
            for ln in ls:
                tw = d.textlength(ln, font=f)
                d.text(((E.W - tw) / 2 + 2, y + 3), ln, font=f, fill=(0, 0, 0, 130))
                d.text(((E.W - tw) / 2, y), ln, font=f, fill=col)
                y += lh

    # signature en bas, sigle + nom
    d.line([E.W // 2 - 150, 1690, E.W // 2 + 150, 1690], fill=GOLD + (150,), width=1)
    E.sigil(d, E.W // 2 - 112, 1776, 21, GOLD + (245,), 2)
    E.tracked(d, (E.W // 2 - 74, 1760), "DSKY WTBW", E.F("Montserrat.ttf", 36), CREAM + (255,), 7.6)
    return L


def layer_aurore(title, l1, l2, end=False):
    L = Image.new("RGBA", (E.W, E.H), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    E.tracked(d, (E.W // 2, 128), "MARIELLE · 3 DÉCEMBRE", E.F("Montserrat.ttf", 21), TERRA + (240,), 7.0, anchor_mid=True)

    if end:
        E.tracked(d, (E.W // 2, 720), "BON", E.F("PlayfairDisplay.ttf", 58), INK + (250,), 10, anchor_mid=True)
        E.tracked(d, (E.W // 2, 812), "ANNIVERSAIRE", E.F("PlayfairDisplay.ttf", 58), INK + (250,), 10, anchor_mid=True)
        f = E.F("PlayfairDisplay-Italic.ttf", 100)
        tw = d.textlength("Marielle.", font=f)
        d.text(((E.W - tw) / 2, 936), "Marielle.", font=f, fill=(0x8E, 0x4A, 0x32, 255))
    else:
        BASE = 1290
        blocks = []
        if l1:
            f1, ls, sz = E.fit(d, l1, "PlayfairDisplay.ttf", 860, [88, 80, 72, 64, 56], 3)
            blocks.append((f1, ls, int(sz * 1.17), INK + (255,)))
        if l2:
            f2 = E.F("PlayfairDisplay-Italic.ttf", 64)
            blocks.append((f2, E.wrap(d, l2, f2, 820)[:3], 82, (0x8E, 0x4A, 0x32, 252)))
        tot = sum(len(b[1]) * b[2] for b in blocks) + (46 if len(blocks) > 1 else 0)
        y = BASE - tot
        for k, (f, ls, lh, col) in enumerate(blocks):
            if k:
                y += 22
            for ln in ls:
                tw = d.textlength(ln, font=f)
                d.text(((E.W - tw) / 2 + 2, y + 3), ln, font=f, fill=(255, 255, 255, 120))
                d.text(((E.W - tw) / 2, y), ln, font=f, fill=col)
                y += lh

    d.line([E.W // 2 - 150, 1690, E.W // 2 + 150, 1690], fill=TERRA + (190,), width=1)
    E.sigil(d, E.W // 2 - 112, 1776, 21, TERRA + (245,), 2)
    E.tracked(d, (E.W // 2 - 74, 1760), "DSKY WTBW", E.F("Montserrat.ttf", 36), INK + (255,), 7.6)
    return L


E.LAYER["petales"] = layer_petales
E.LAYER["aurore"] = layer_aurore

FILMS = [
    dict(key="petales", design="petales", title="MARIELLE",
         track="Calm_in _off_down Daïsky.m4a", start=25.5, dur=27.6,
         photos=["pet-01", "pet-03", "pet-02", "pet-01", "pet-03"],
         lines=[("Il y a des femmes", "qui n'ont pas besoin de bruit pour éclairer."),
                ("Tu es de celles-là.", ""),
                ("Une année de plus,", "et toujours la même lumière."),
                ("Ce que tu donnes", "ne se perd jamais."),
                ("Ce soir,", "on éteint tout le reste.")]),
    dict(key="aurore", design="aurore", title="MARIELLE",
         track="Gbètché vivi.mp3", start=12.6, dur=27.2,
         photos=["pet-04", "pet-02", "pet-04", "pet-03"], cover_photo="pet-04",
         lines=[("Certaines personnes", "arrivent comme le matin."),
                ("Sans bruit.", "Et tout s'éclaire."),
                ("Tu as traversé l'année", "avec ta douceur intacte."),
                ("Que cette année", "te rende tout ce que tu offres."),
                ("Aujourd'hui,", "c'est ton jour.")]),
]


def cards_for(film):
    dur = film["dur"]
    n = len(film["lines"])
    head, tail = 3.4, 4.6
    body = dur - head - tail
    cards = [dict(t0=0.0, t1=head, l1="MARIELLE", l2="3 décembre 2026", end=False, title=film["title"])]
    for i, (a, b) in enumerate(film["lines"]):
        t0 = head + body * i / n
        t1 = head + body * (i + 1) / n
        cards.append(dict(t0=t0, t1=t1, l1=a, l2=b, end=False, title=film["title"]))
    cards.append(dict(t0=dur - tail, t1=dur, l1="", l2="", end=True, title=film["title"]))
    return cards, 0.0, dur


# ------------------------------------------------------------------ silhouette
def cover(film, photo, W=1080, H=1350, dark=True):
    """Couverture : le prénom d'abord, la marque discrète en bas."""
    import numpy as np
    bg = E.prep(photo, film["design"]).resize((W, H), Image.LANCZOS).convert("RGBA")
    a = np.asarray(bg.convert("RGB")).astype("float32") / 255.0
    yy = np.linspace(0, 1, H)[:, None]
    if dark:
        k = np.clip((yy - 0.28) / 0.72, 0, 1) ** 1.15 * 0.88
        a = a * (1 - k[..., None]) + np.array([0.05, 0.03, 0.02]) * k[..., None]
        ink, acc = CREAM, GOLD
    else:
        k = np.clip((yy - 0.40) / 0.60, 0, 1) ** 1.25 * 0.62
        a = a * (1 - k[..., None]) + np.array([0.98, 0.96, 0.92]) * k[..., None]
        ink, acc = INK, (0x8E, 0x4A, 0x32)
    bg = Image.fromarray((np.clip(a, 0, 1) * 255).astype("uint8")).convert("RGBA")
    d = ImageDraw.Draw(bg)
    sc = H / 1350.0

    E.tracked(d, (W // 2, int(0.088 * H)), "JOYEUX ANNIVERSAIRE", E.F("Montserrat.ttf", int(21 * sc)),
              acc + (230,), 8.0 * sc, anchor_mid=True)

    f = E.F("PlayfairDisplay.ttf", int(118 * sc))
    E.tracked(d, (W // 2, int(0.330 * H)), "MARIELLE", f, ink + (255,), 6.0 * sc, anchor_mid=True)

    fi = E.F("PlayfairDisplay-Italic.ttf", int(64 * sc))
    tw = d.textlength("3 décembre 2026", font=fi)
    d.text(((W - tw) / 2, int(0.452 * H)), "3 décembre 2026", font=fi, fill=acc + (255,))

    d.line([W // 2 - 110 * sc, int(0.532 * H), W // 2 + 110 * sc, int(0.532 * H)], fill=acc + (205,), width=max(1, int(2 * sc)))

    E.tracked(d, (W // 2, int(0.552 * H)), "UNE CHANSON POUR TOI", E.F("Montserrat.ttf", int(22 * sc)),
              ink + (240,), 7.2 * sc, anchor_mid=True)

    E.sigil(d, W // 2 - int(104 * sc), int(0.938 * H), int(19 * sc), acc + (245,), max(1, int(2 * sc)))
    E.tracked(d, (W // 2 - int(70 * sc), int(0.923 * H)), "DSKY WTBW",
              E.F("Montserrat.ttf", int(30 * sc)), ink + (255,), 6.8 * sc)
    return bg.convert("RGB")


def main():
    args = sys.argv[1:]
    stills_only = "--stills" in args
    audio_only = "--audio" in args
    keys = [a for a in args if not a.startswith("-")] or [f["key"] for f in FILMS]
    for film in FILMS:
        if film["key"] not in keys:
            continue
        cards, t0, t1 = cards_for(film)
        d = film["dur"]
        audio = os.path.join(E.CACHE, "mari_%s.m4a" % film["key"])
        if audio_only or not os.path.exists(audio):
            import subprocess
            subprocess.run([E.FFMPEG, "-y", "-v", "error", "-ss", "%.3f" % film["start"], "-t", "%.3f" % d,
                            "-i", os.path.join(E.REPO, film["track"]),
                            "-af", "loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.93,"
                                   "afade=t=in:st=0:d=0.4,afade=t=out:st=%.2f:d=1.6" % (d - 1.7),
                            "-vn", "-map", "0:a:0", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", audio],
                           check=True)
        if audio_only:
            print(" audio", film["key"])
            continue
        if stills_only:
            E.stills(film, cards, t0, t1)
            continue
        out = os.path.join(E.LIV, "FILM-MARIELLE-%s-9x16.mp4" % film["key"].upper())
        E.render(film, cards, t0, t1, audio, out)
        # couvertures
        dark = film["design"] == "petales"
        for Hh in (1920, 1350):
            c = cover(film, film["photos"][0], 1080, Hh, dark)
            p = os.path.join(E.LIV, "COVER-MARIELLE-%s-1080x%d.jpg" % (film["key"].upper(), Hh))
            c.save(p, quality=92, subsampling=1)
            print("  cover", os.path.basename(p))


if __name__ == "__main__":
    main()
