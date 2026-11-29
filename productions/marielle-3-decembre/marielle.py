#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""MARIELLE · 3 DÉCEMBRE 2026 — série « calme & couleur ».

10 visuels passe-partout (aucune personne), 1 film 9:16 de 24 s, 1 couverture.
Les fonds sont des natures mortes / paysages photographiques ; la typographie est
posée par le moteur (PIL), jamais par un modèle d'image.

Usage : python3 marielle.py [--stills]
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, "/home/user/lyric/productions/imelda-13-novembre")
sys.path.insert(0, "/home/user/lyric/productions/pub-wtbw")
import engine as E  # noqa: E402

OUT = "/home/user/lyric/productions/marielle-3-decembre"
ASSETS = f"{OUT}/assets"
LIV = f"{OUT}/livrables"
FF = __import__("imageio_ffmpeg").get_ffmpeg_exe()

CREAM = np.array([0.984, 0.965, 0.925], dtype=np.float32)   # #FBF6EC
TERRA = np.array([0.769, 0.475, 0.361], dtype=np.float32)   # #C4795C
DUSK = np.array([0.122, 0.094, 0.075], dtype=np.float32)    # #1F1813

CARDS = [
    ("mar-01", "LE CALME AUSSI", "est un cadeau.", "MARIELLE · POUR TOI"),
    ("mar-02", "PRENDRE LE TEMPS.", "Le matin t'appartient.", "3 DÉCEMBRE"),
    ("mar-03", "RIEN À PROUVER.", "Juste respirer.", "MARIELLE"),
    ("mar-04", "TU ES DE CES PERSONNES", "qui rassurent.", "POUR CELLE QUI ÉCOUTE"),
    ("mar-05", "LE CHEMIN EST LONG.", "Marche à ton rythme.", "MARIELLE"),
    ("mar-06", "IL Y A DES JOURS", "qui sourient tout seuls.", "3 DÉCEMBRE"),
    ("mar-07", "CE QUI RESTE", "quand on ferme les yeux.", "MARIELLE"),
    ("mar-08", "LA PLUIE N'A JAMAIS", "annulé le printemps.", "MARIELLE"),
    ("mar-09", "LE MONDE EST GRAND.", "Tu y as ta place.", "3 DÉCEMBRE 2026"),
    ("mar-10", "3 DÉCEMBRE 2026", "Joyeux anniversaire, Marielle.", "WTBW"),
]

FILM = [
    ("mar-09", "POUR TOI, MARIELLE", "3 décembre", "DOUCE ANNÉE"),
    ("mar-04", "TU ES DE CES PERSONNES", "qui rassurent.", "CE N'EST PAS PEU"),
    ("mar-03", "RIEN À PROUVER.", "Juste respirer.", "UN AN DE PLUS"),
    ("mar-06", "IL Y A DES JOURS", "qui sourient tout seuls.", "AUJOURD'HUI, C'EST TOI"),
    ("mar-05", "LE CHEMIN EST LONG.", "Marche à ton rythme.", "ON EST LÀ"),
    ("mar-10", "JOYEUX ANNIVERSAIRE,", "Marielle.", "WTBW · 3 DÉCEMBRE 2026"),
]


def load(name, w, h):
    im = Image.open(f"{ASSETS}/{name}.jpg").convert("RGB")
    k = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * k + 0.5), int(im.height * k + 0.5)), Image.LANCZOS)
    x = (im.width - w) // 2
    y = int((im.height - h) * 0.42)
    return np.asarray(im.crop((x, y, x + w, y + h)), dtype=np.float32) / 255.0


def scrim(f, y0=0.42, strength=0.66):
    h, w = f.shape[:2]
    g = np.clip((np.linspace(0, 1, h, dtype=np.float32) - y0) / max(1e-3, 1 - y0), 0, 1) ** 1.35
    f = f * (1 - (g * strength)[:, None, None]) + DUSK * (g * strength)[:, None, None]
    return f


def vignette(f, k=0.34):
    h, w = f.shape[:2]
    yy = np.linspace(-1, 1, h, dtype=np.float32)[:, None]
    xx = np.linspace(-1, 1, w, dtype=np.float32)[None, :]
    r = np.sqrt(xx ** 2 + yy ** 2) / 1.42
    return f * (1 - k * r[..., None] ** 2)


def text_alpha(txt, kind, size, track_r, w, maxw=0.86, min_size=14):
    s = size
    while s > min_size:
        fnt = E.font(kind, s)
        if E.tracked_width(fnt, txt, s * track_r) <= w * maxw:
            break
        s = int(s * 0.95)
    fnt = E.font(kind, s)
    im = Image.new("L", (w, int(s * 1.6)), 0)
    d = ImageDraw.Draw(im)
    tw = E.tracked_width(fnt, txt, s * track_r)
    E.draw_tracked(d, ((w - tw) / 2, s * 0.9), txt, fnt, s * track_r, fill=255)
    return np.asarray(im, dtype=np.float32) / 255.0


def blit(f, a, color, y, op=1.0, shadow=0.0):
    h, w = a.shape
    y = int(y)
    ya, yb = max(0, y), min(f.shape[0], y + h)
    if ya >= yb:
        return
    if shadow > 0:
        bl = Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(max(2, h // 14)))
        sa = np.asarray(bl, dtype=np.float32) / 255.0 * shadow
        s_ = sa[ya - y:yb - y][..., None]
        f[ya:yb] = f[ya:yb] * (1 - np.clip(s_ * 1.5, 0, 0.85))
    sub = (a[ya - y:yb - y] * op)[..., None]
    f[ya:yb] = f[ya:yb] * (1 - sub) + np.array(color, dtype=np.float32) * sub


def rule(f, y, w=120, color=TERRA, op=0.85):
    W = f.shape[1]
    y = int(y)
    f[y:y + 2, (W - w) // 2:(W + w) // 2] = color * op


def grain(f, seed, sigma=0.007):
    rng = np.random.default_rng(seed)
    return np.clip(f + rng.normal(0, sigma, f.shape[:2])[..., None], 0, 1)


def card(name, l1, l2, kicker, w=1080, h=1350, scale=1.0):
    f = vignette(scrim(load(name, w, h)))
    s1, s2 = int(h * 0.076 * scale), int(h * 0.062 * scale)
    a1 = text_alpha(l1, "pf", s1, 0.10, w, 0.88)
    a2 = text_alpha(l2, "pfi", s2, 0.08, w, 0.88)
    block = a1.shape[0] + int(s2 * 0.42) + a2.shape[0]
    y = int(h * 0.825) - block // 2
    blit(f, a1, CREAM, y, 0.99, shadow=0.55)
    y += a1.shape[0] + int(s2 * 0.42)
    blit(f, a2, CREAM, y, 0.95, shadow=0.5)
    rule(f, y + a2.shape[0] + int(h * 0.046), int(w * 0.11), TERRA, 0.9)
    ak = text_alpha(kicker, "m", int(h * 0.018 * scale), 0.42, w, 0.7)
    blit(f, ak, CREAM, y + a2.shape[0] + int(h * 0.050), 0.72, shadow=0.4)
    return grain(f, abs(hash(name + l1)) % 1000)


def cover(name, l1, l2, kicker):
    return card(name, l1, l2, kicker, 1080, 1920, 1.0)


def write(f, path, q=94):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    Image.fromarray((np.clip(f, 0, 1) * 255 + 0.5).astype(np.uint8)).save(path, quality=q, subsampling=1)
    return path


def film():
    W, H, FPS = 1080, 1920, 30
    import json
    meta = json.load(open(f"{OUT}/cache/bed_marielle.json"))
    dur = round(float(meta["duration"]) - 0.1, 2)
    seg = dur / len(FILM)
    base = [card(n, a, b, k, W, H, 1.18) for n, a, b, k in FILM]
    base = [np.asarray(Image.fromarray((np.clip(f, 0, 1) * 255).astype(np.uint8)).resize(
        (int(W * 1.08), int(H * 1.08)), Image.LANCZOS), dtype=np.float32) / 255.0 for f in base]

    if "--stills" in sys.argv:
        os.makedirs(f"{OUT}/stills", exist_ok=True)
        for i, f in enumerate(base):
            Image.fromarray((np.clip(f, 0, 1) * 255 + .5).astype(np.uint8)).save(f"{OUT}/stills/f{i}.jpg", quality=90)
        print("stills ok", len(base))
        return

    dst = f"{LIV}/FILM-MARIELLE-9x16.mp4"
    cmd = [FF, "-y", "-hide_banner", "-loglevel", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-i", f"{OUT}/cache/bed_marielle.m4a",
           "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-pix_fmt", "yuv420p",
           "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
           "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", dst]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    n = int(dur * FPS)
    rng = np.random.default_rng(3)
    XF = 0.55
    for k in range(n):
        t = k / FPS
        i = min(len(base) - 1, int(t / seg))
        u = (t - i * seg) / seg
        f = base[i]
        ox = int((f.shape[1] - W) * (0.35 + 0.3 * u))
        oy = int((f.shape[0] - H) * (0.30 + 0.2 * u))
        f = f[oy:oy + H, ox:ox + W]
        if i + 1 < len(base):
            tt = t - (i * seg + seg - XF)
            if tt > 0:
                a = min(1.0, tt / XF)
                g = base[i + 1]
                ox = int((g.shape[1] - W) * 0.35)
                oy = int((g.shape[0] - H) * 0.30)
                g = g[oy:oy + H, ox:ox + W]
                f = f * (1 - a) + g * a
        fade = min(1.0, t / 0.6, (dur - t) / 0.8)
        f = np.clip(f, 0, 1) * fade
        f = np.clip(f + rng.normal(0, 0.006, (H, W, 1)), 0, 1)
        p.stdin.write((f * 255 + 0.5).astype(np.uint8).tobytes())
        if k % 150 == 0:
            print(k, n, flush=True)
    p.stdin.close()
    p.wait()
    print("exit", p.returncode, dst)


def main():
    os.makedirs(f"{LIV}/visuels", exist_ok=True)
    n = 0
    for i, (name, l1, l2, k) in enumerate(CARDS, 1):
        write(card(name, l1, l2, k), f"{LIV}/visuels/MARIELLE-{i:02d}-1080x1350.jpg")
        n += 1
    write(cover(*CARDS[9]), f"{LIV}/COVER-MARIELLE-1080x1920.jpg")
    n += 1
    print("images ok", n)
    film()


if __name__ == "__main__":
    main()
