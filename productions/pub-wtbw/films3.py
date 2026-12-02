#!/usr/bin/env python3
"""Trois films · une seule chanson chacun · trois directions artistiques.

    python3 films3.py --audio          # fabrique les 3 bandes (extrait + normalisation)
    python3 films3.py --stills force   # contrôle visuel de quelques cartes
    python3 films3.py                  # rend les 3 films

Les paroles sont lues dans les .txt (format LRC) : chaque carte apparaît exactement
quand la ligne est chantée. Signature « DSKY WTBW » présente sur chaque plan.
"""
import json
import os
import re
import subprocess
import sys

import numpy as np
import shutil

import imageio_ffmpeg

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1920
FPS = 30
OV = 1.09                      # marge de recadrage pour le lent travelling
BW, BH = int(W * OV), int(H * OV)

ROOT = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(ROOT, "..", ".."))
FONT = os.path.join(REPO, "productions", "imelda-13-novembre")
ASSETS = os.path.join(ROOT, "assets3")
CACHE = os.path.join(ROOT, "cache")
LIV = os.path.join(ROOT, "livrables")
FFMPEG = os.environ.get("FFMPEG") or shutil.which("ffmpeg") or imageio_ffmpeg.get_ffmpeg_exe()
os.makedirs(CACHE, exist_ok=True)
os.makedirs(LIV, exist_ok=True)

CREAM = (0xFB, 0xF6, 0xEC)
INK = (0x16, 0x12, 0x10)
GOLD = (0xC8, 0xA1, 0x6B)
TERRA = (0xC4, 0x79, 0x5C)
WHITE = (0xFF, 0xFF, 0xFF)
ACCENT = (0xD9, 0xA6, 0xA0)          # réglé par film (série « fleurs »)
VEIL = (0x22, 0x14, 0x18)


# ---------------------------------------------------------------- typographie
def F(name, size):
    return ImageFont.truetype(os.path.join(FONT, name), size)


def tracked_w(d, txt, font, tr):
    if not txt:
        return 0
    return sum(d.textlength(c, font=font) for c in txt) + tr * (len(txt) - 1)


def tracked(d, xy, txt, font, fill, tr=0.0, anchor_mid=False):
    x, y = xy
    if anchor_mid:
        x -= tracked_w(d, txt, font, tr) / 2
    for c in txt:
        d.text((x, y), c, font=font, fill=fill)
        x += d.textlength(c, font=font) + tr
    return x


def wrap(d, txt, font, maxw):
    words, lines, cur = txt.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit(d, txt, fontname, maxw, sizes, maxlines=3):
    for s in sizes:
        f = F(fontname, s)
        ls = wrap(d, txt, f, maxw)
        if len(ls) <= maxlines:
            return f, ls, s
    return f, ls, s


# ---------------------------------------------------------------------- image
def load_bg(name):
    im = Image.open(os.path.join(ASSETS, name + ".jpg")).convert("RGB")
    sw = im.width
    sh = int(sw * BH / BW)
    if sh > im.height:
        sh = im.height
        sw = int(sh * BW / BH)
    im = im.crop(((im.width - sw) // 2, (im.height - sh) // 2,
                  (im.width + sw) // 2, (im.height + sh) // 2))
    return im.resize((BW, BH), Image.LANCZOS)


def grade(im, design):
    a = np.asarray(im).astype(np.float32) / 255.0
    if design == "force":
        g = (0.30 * a[..., 0] + 0.59 * a[..., 1] + 0.11 * a[..., 2])
        g = np.clip((g - 0.5) * 1.40 + 0.42, 0, 1) * 0.82
        g = np.clip(g, 0, 1) ** 0.96
        a = np.stack([g * 0.95, g * 0.96, g * 1.03], -1)          # noir très légèrement bleu
    elif design == "sourire":
        g = a.mean(-1, keepdims=True)
        a = a * 0.82 + g * 0.18                       # couleurs gardées, un peu de moelleux
        a = (a - 0.44) * 1.22 + 0.47
        a[..., 0] = np.clip(a[..., 0] * 1.10, 0, 1)   # balance chaude
        a[..., 1] = np.clip(a[..., 1] * 1.04, 0, 1)
        a[..., 2] = np.clip(a[..., 2] * 0.90, 0, 1)
        a = np.clip(a, 0, 1) ** 0.95
    elif design in ("petales", "aurore"):
        import importlib
        mb = importlib.import_module("marielle_birthday")
        return mb.grade_petales(im) if design == "petales" else mb.grade_aurore(im)
    elif design == "fleur":
        a = a * 0.93 + 0.055
        a = (a - 0.5) * 1.07 + 0.5
        g = a.mean(-1, keepdims=True)
        a = a * 0.94 + g * 0.06
        a[..., 0] = np.clip(a[..., 0] * 1.03, 0, 1)
        a[..., 1] = np.clip(a[..., 1] * 0.99, 0, 1)
        a[..., 2] = np.clip(a[..., 2] * 0.99, 0, 1)
        a = np.clip(a, 0, 1) ** 0.97
    else:                                                          # aube
        a = np.clip(a * 1.05 + 0.035, 0, 1)
        a[..., 0] = np.clip(a[..., 0] * 1.03, 0, 1)
        a[..., 2] = np.clip(a[..., 2] * 0.97, 0, 1)
        a = a ** 0.96
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))


def bake(im, design):
    """Voile + vignettage cuits dans l'image (ils suivent le travelling)."""
    y = np.linspace(0, 1, BH)[:, None]
    x = np.linspace(-1, 1, BW)[None, :]
    if design == "force":
        veil = np.clip((y - 0.18) / 0.82, 0, 1) ** 1.25 * 0.72
        base = np.array([0.03, 0.03, 0.04], np.float32)
    elif design == "sourire":
        veil = np.clip((y - 0.30) / 0.70, 0, 1) ** 1.3 * 0.62
        base = np.array([0.09, 0.06, 0.04], np.float32)
    elif design == "petales":
        veil = np.clip((y - 0.22) / 0.78, 0, 1) ** 1.3 * 0.62
        base = np.array([0.05, 0.03, 0.02], np.float32)
    elif design == "aurore":
        veil = np.clip((y - 0.30) / 0.70, 0, 1) ** 1.25 * 0.74
        base = np.array([0.98, 0.96, 0.92], np.float32)
    elif design == "fleur":
        veil = np.clip((y - 0.26) / 0.74, 0, 1) ** 1.35 * 0.52
        base = np.array(VEIL, np.float32) / 255.0
    else:
        veil = np.clip((y - 0.42) / 0.58, 0, 1) ** 1.4 * 0.80
        base = np.array([0.98, 0.96, 0.91], np.float32)
    a = np.asarray(im).astype(np.float32) / 255.0
    a = a * (1 - veil[..., None]) + base * veil[..., None]
    r = np.sqrt((x * 1.02) ** 2 + ((y - 0.46) * 1.28) ** 2)
    vk = {"force": 0.55, "sourire": 0.55, "aube": 0.32, "fleur": 0.46,
          "petales": 0.58, "aurore": 0.30}[design]
    vig = np.clip((r - 0.62) / 0.95, 0, 1) ** 1.5 * vk
    a = a * (1 - vig[..., None])
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))


# ------------------------------------------------------------------- couches
def sigil(d, cx, cy, r, col, width=2):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=width)
    st = r * 0.46
    d.line([cx, cy - st, cx, cy + st], fill=col, width=width)
    d.line([cx - st * 0.42, cy - st * 0.42, cx + st * 0.42, cy + st * 0.42], fill=col, width=width)
    d.line([cx - st * 0.42, cy + st * 0.42, cx + st * 0.42, cy - st * 0.42], fill=col, width=width)


def layer_force(title, l1, l2, end=False):
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    fk = F("Montserrat.ttf", 25)
    tracked(d, (84, 250), title, fk, (235, 232, 226, 210), 5.2)
    d.line([84, 292, 84 + 132, 292], fill=(255, 255, 255, 190), width=2)
    if end:
        f1 = F("PlayfairDisplay.ttf", 96)
        tracked(d, (84, 790), "DSKY", f1, (255, 255, 255, 255), 4)
        f2 = F("PlayfairDisplay-Italic.ttf", 96)
        d.text((84, 900), "WTBW", font=f2, fill=(255, 255, 255, 240))
        f3 = F("Montserrat.ttf", 27)
        tracked(d, (86, 1030), "WOLOF TECHSTEIN BEAT WÊ", f3, (232, 226, 214, 205), 6)
        return L
    BASE = 1236
    if l1:
        f1, ls, s = fit(d, l1.upper(), "PlayfairDisplay.ttf", 880, [112, 100, 90, 78, 66, 56], 3)
        lh = int(s * 1.12)
        n2 = len(wrap(d, l2, F("PlayfairDisplay-Italic.ttf", 58), 890)) if l2 else 0
        total = len(ls) * lh + (26 + 36 + 62 + n2 * 74 if l2 else 26 + 36)
        y = BASE - total
        for ln in ls:
            d.text((84, y), ln, font=f1, fill=(255, 255, 255, 255))
            y += lh
        d.line([84, y + 26, 84 + 210, y + 26], fill=(255, 255, 255, 175), width=3)
        y += 62
    else:
        y = 900
    if l2:
        f2 = F("PlayfairDisplay-Italic.ttf", 58)
        for ln in wrap(d, l2, f2, 890)[:3]:
            d.text((84, y), ln, font=f2, fill=(236, 231, 222, 240))
            y += 74
    tracked(d, (100, 1776), "DSKY WTBW", F("Montserrat.ttf", 34), (0, 0, 0, 190), 7.2)
    sigil(d, 66, 1791, 20, (255, 255, 255, 240), 2)
    tracked(d, (100, 1772), "DSKY WTBW", F("Montserrat.ttf", 34), (255, 255, 255, 255), 7.2)
    return L


def layer_sourire(title, l1, l2, end=False):
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    if end:
        sigil(d, W // 2, 700, 62, GOLD + (235,), 3)
        f1 = F("PlayfairDisplay.ttf", 104)
        tracked(d, (W // 2, 830), "DSKY WTBW", f1, CREAM + (255,), 6, anchor_mid=True)
        f3 = F("Montserrat.ttf", 26)
        tracked(d, (W // 2, 1000), "WOLOF TECHSTEIN BEAT WÊ", f3, GOLD + (225,), 7, anchor_mid=True)
        return L
    fk = F("Montserrat.ttf", 24)
    tracked(d, (W // 2, 236), title, fk, GOLD + (225,), 7.5, anchor_mid=True)
    d.line([W // 2 - 60, 278, W // 2 + 60, 278], fill=GOLD + (200,), width=2)
    BASE = 1500
    fl = F("PlayfairDisplay.ttf", 66) if l1 else None
    f2p = F("PlayfairDisplay-Italic.ttf", 62)
    n1 = len(wrap(d, l1, fl, 900)) if l1 else 0
    n2p = len(wrap(d, l2, f2p, 860)[:3]) if l2 else 0
    tot = n1 * 78 + (n2p * 82 + 96 if n2p else 0)
    y = BASE - tot
    if l1:
        f1, ls, s = fit(d, l1, "PlayfairDisplay.ttf", 900, [86, 78, 70, 62], 3)
        for ln in ls:
            tw = d.textlength(ln, font=f1)
            d.text(((W - tw) / 2, y), ln, font=f1, fill=CREAM + (255,))
            y += int(s * 1.16)
    d.line([W // 2 - 110, y + 26, W // 2 + 110, y + 26], fill=GOLD + (235,), width=3)
    y += 64
    if l2:
        f2 = F("PlayfairDisplay-Italic.ttf", 66)
        for ln in wrap(d, l2, f2, 860)[:3]:
            tw = d.textlength(ln, font=f2)
            d.text(((W - tw) / 2, y), ln, font=f2, fill=(0xF2, 0xE3, 0xC9, 245))
            y += 78
    tracked(d, (W // 2 - 138, 1776), "DSKY WTBW", F("Montserrat.ttf", 34), (0, 0, 0, 190), 7.2)
    sigil(d, W // 2 - 172, 1791, 20, GOLD + (245,), 2)
    tracked(d, (W // 2 - 138, 1772), "DSKY WTBW", F("Montserrat.ttf", 34), CREAM + (255,), 7.2)
    return L


def paper_band(y0=1250, fade=54, col=CREAM):
    arr = np.zeros((H, W, 4), np.uint8)
    arr[..., 0], arr[..., 1], arr[..., 2] = col
    al = np.clip((np.arange(H) - (y0 - fade)) / float(fade), 0, 1)
    arr[..., 3] = np.broadcast_to((al * 255).astype(np.uint8)[:, None], (H, W))
    return Image.fromarray(arr, "RGBA")


def layer_aube(title, l1, l2, end=False):
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    d.rectangle([0, 0, W, 92], fill=CREAM + (255,))
    tracked(d, (W // 2, 33), title, F("Montserrat.ttf", 22), (0x3A, 0x2C, 0x22, 220), 7, anchor_mid=True)
    L.alpha_composite(paper_band())
    d.line([0, 1252, W, 1252], fill=(0xC4, 0x79, 0x5C, 120), width=2)
    Y0, Y1 = 1250, H
    ink = (0x24, 0x1B, 0x15, 255)
    if end:
        f1 = F("PlayfairDisplay.ttf", 100)
        tracked(d, (W // 2, 1380), "DSKY WTBW", f1, ink, 5, anchor_mid=True)
        d.line([W // 2 - 60, 1530, W // 2 + 60, 1530], fill=(0xC4, 0x79, 0x5C, 235), width=2)
        tracked(d, (W // 2, 1572), "MERCI D'AVOIR ÉCOUTÉ", F("Montserrat.ttf", 25), (0x7A, 0x53, 0x3B, 240), 6.5, anchor_mid=True)
    else:
        blocks = []
        if l1:
            f1, ls, sz = fit(d, l1, "PlayfairDisplay.ttf", 900, [88, 80, 72, 64, 56], 3)
            blocks.append(("l1", f1, ls, int(sz * 1.14)))
        if l2:
            f2 = F("PlayfairDisplay-Italic.ttf", 62)
            blocks.append(("l2", f2, wrap(d, l2, f2, 880)[:3], 74))
        tot = sum(len(b[2]) * b[3] for b in blocks) + (len(blocks) - 1) * 26
        y = Y0 + 40 + (Y1 - Y0 - 40 - 150 - tot) // 2
        for kind, f, ls, lh in blocks:
            for ln in ls:
                tw = d.textlength(ln, font=f)
                col = ink if kind == "l1" else (0x7A, 0x4A, 0x33, 250)
                d.text(((W - tw) / 2, y), ln, font=f, fill=col)
                y += lh
            y += 26
    d.line([W // 2 - 46, H - 118, W // 2 + 46, H - 118], fill=(0xC4, 0x79, 0x5C, 220), width=2)
    tracked(d, (W // 2, H - 100), "DSKY WTBW", F("Montserrat.ttf", 30), (0x38, 0x21, 0x16, 255), 7.5, anchor_mid=True)
    return L


LAYER = {"force": layer_force, "sourire": layer_sourire, "aube": layer_aube}


def text_scrim(bg, design):
    """Voile local derrière le bloc de texte ; dosé selon la luminosité de la zone."""
    a = np.asarray(bg.convert("L")).astype(np.float32)
    k = float(np.clip((a[600:1300, :].mean() / 255.0 - 0.16) / 0.55, 0.0, 1.0))
    y = np.linspace(0, 1, H)[:, None]
    x = np.linspace(0, 1, W)[None, :]
    if design == "force":
        v = np.clip((y - 0.20) / 0.42, 0, 1) ** 0.9
        vtop = np.clip((0.24 - y) / 0.24, 0, 1) * 0.85
        bot = np.clip((y - 0.90) / 0.10, 0, 1) * 0.72
        al = np.maximum(np.maximum(v, vtop), bot) * (0.30 + 0.58 * k)
        col = (8, 7, 6)
    elif design == "sourire":
        band = np.clip((y - 0.34) / 0.34, 0, 1) ** 1.25          # bas de l'image
        top = np.clip((0.20 - y) / 0.20, 0, 1) * 0.55
        bot = np.clip((y - 0.90) / 0.10, 0, 1) * 0.72
        al = np.maximum(np.maximum(band, top), bot) * (0.34 + 0.52 * k)
        col = (12, 8, 4)
    elif design in ("petales", "aurore"):
        rise = np.clip((y - 0.20) / 0.26, 0, 1)
        fall = np.clip((0.94 - y) / 0.20, 0, 1)
        al = (rise * fall) ** 0.95 * (0.34 + 0.40 * k)
        col = (10, 6, 4) if design == "petales" else (250, 246, 238)
    elif design == "fleur":
        rise = np.clip((y - 0.24) / 0.26, 0, 1)
        fall = np.clip((0.92 - y) / 0.20, 0, 1)
        bot = np.clip((y - 0.90) / 0.10, 0, 1) * 0.68
        al = np.maximum((rise * fall) ** 0.95 * (0.40 + 0.44 * k), bot)
        col = VEIL
    else:                                        # aube : bande papier dessinée dans la carte
        al = np.zeros((H, W), np.float32)
        col = (252, 248, 239)
    arr = np.zeros((H, W, 4), np.uint8)
    arr[..., 0], arr[..., 1], arr[..., 2] = col
    arr[..., 3] = (np.clip(al, 0, 1) * 255).astype(np.uint8)
    return Image.fromarray(arr, "RGBA")


# ------------------------------------------------------------------- montage
def lrc(path):
    out = []
    txt = open(path, encoding="utf-8", errors="ignore").read()
    for m in re.finditer(r"\[(\d+):(\d+(?:\.\d+)?)\]\s*([^\[\n]+)", txt):
        t = int(m.group(1)) * 60 + float(m.group(2))
        line = m.group(3).replace("\u200e", "").strip()
        if line and not line.lower().startswith("wolof"):
            out.append((t, line))
    return out


FILMS = [
    dict(key="force", design="force", title="JE ME RELÈVE TOUJOURS",
         track="je me relève toujours 3.mp3", lrc="Je me relève toujours.txt",
         first=67.52, last=91.70, tail=3.4,
         photos=["for-01", "for-03", "for-02", "for-01", "for-03"]),
    dict(key="sourire", design="sourire", title="NOUKIKO TCHÉ WÊ",
         track="Noukiko tché wê.mp3", lrc="Noukiko.txt",
         first=16.19, last=41.43, tail=3.2,
         photos=["sou-02", "sou-01", "sou-03", "sou-02"]),
    dict(key="aube", design="aube", title="LE GOÛT BON DE LA VIE",
         track="Le goût bon de la vie.mp3", lrc="le goût bon de la vie.txt",
         first=13.28, last=29.59, tail=4.0,
         photos=["aub-01", "aub-03", "aub-02", "aub-01"]),
]
LEAD = 3.3


def build_cards(film):
    lines = [(t, s) for t, s in lrc(os.path.join(REPO, film["lrc"]))
             if film["first"] - 0.01 <= t <= film["last"] + 0.01]
    t0 = film["first"] - LEAD
    t1 = film["last"] + film["tail"]
    cards = [dict(t0=t0, t1=film["first"], l1="", l2="", end=False)]
    i = 0
    while i < len(lines):
        t, txt = lines[i]
        if i + 1 < len(lines) and lines[i + 1][0] - t < 2.35 and len(txt) + len(lines[i + 1][1]) < 82:
            nxt = lines[i + 1]
            cards.append(dict(t0=t, t1=min(t1, nxt[0] + 1.9), l1=txt, l2=nxt[1], end=False))
            i += 2
        else:
            cards.append(dict(t0=t, t1=min(t1, (lines[i + 1][0] if i + 1 < len(lines) else t1)),
                              l1=txt, l2="", end=False))
            i += 1
    cards.append(dict(t0=cards[-1]["t1"], t1=t1, l1="", l2="", end=True))
    for c in cards:
        c["title"] = film["title"]
    return cards, t0, t1


def build_audio(film, duration):
    srct = os.path.join(REPO, film["track"])
    dst = os.path.join(CACHE, "one_%s.m4a" % film["key"])
    subprocess.run(
        [FFMPEG, "-y", "-v", "error", "-ss", "%.3f" % film["cstart"], "-t", "%.3f" % duration,
         "-i", srct,
         "-af", "loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.92,"
                "afade=t=in:st=0:d=0.35,afade=t=out:st=%.2f:d=1.4" % (duration - 1.5),
         "-vn", "-map", "0:a:0",
         "-c:a", "aac", "-b:a", "192k", "-ar", "44100", dst], check=True)
    return dst


def prep(name, design):
    bg = bake(grade(load_bg(name), design), design)
    sc = text_scrim(bg.resize((W, H), Image.BILINEAR), design)
    bg = bg.convert("RGBA")
    bg.alpha_composite(sc.resize((BW, BH), Image.BILINEAR))
    return bg.convert("RGB")


def render(film, cards, t0, t1, audio, out):
    dur = t1 - t0
    design = film["design"]
    bgs = [prep(p, design) for p in film["photos"]]
    layers = [LAYER[design](c["title"], c["l1"], c["l2"], c["end"]) for c in cards]
    idx = [bgs[k % len(bgs)] for k in range(len(cards))]

    p = subprocess.Popen(
        [FFMPEG, "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
         "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-", "-i", audio,
         "-map", "0:v:0", "-map", "1:a:0",
         "-c:v", "libx264", "-preset", "medium", "-crf", "22", "-pix_fmt", "yuv420p",
         "-profile:v", "high", "-c:a", "aac", "-b:a", "192k", "-shortest",
         "-movflags", "+faststart", out],
        stdin=subprocess.PIPE)

    n = int(round(dur * FPS))
    rng = np.random.default_rng(7)
    for f in range(n):
        t = t0 + f / FPS
        k = max(0, min(len(cards) - 1, next((j for j, c in enumerate(cards) if t < c["t1"]), len(cards) - 1)))
        c = cards[k]
        local = max(0.0, min(1.0, (t - c["t0"]) / max(0.1, c["t1"] - c["t0"])))
        z = 1.0 + 0.055 * local
        cw, ch = int(W * z), int(H * z)
        bg = idx[k]
        ox = (BW - cw) // 2 + int(6 * local)
        oy = (BH - ch) // 2 - int(8 * local)
        frame = bg.crop((ox, oy, ox + cw, oy + ch)).resize((W, H), Image.BILINEAR)
        # fondu enchaîné de fond avec la carte précédente
        if k > 0 and t - c["t0"] < 0.55:
            wk = (t - c["t0"]) / 0.55
            pbg = idx[k - 1]
            pl = max(0.0, min(1.0, (t - cards[k - 1]["t0"]) / max(0.1, cards[k - 1]["t1"] - cards[k - 1]["t0"])))
            pz = 1.0 + 0.055 * pl
            pcw, pch = int(W * pz), int(H * pz)
            prev = pbg.crop(((BW - pcw) // 2, (BH - pch) // 2,
                             (BW - pcw) // 2 + pcw, (BH - pch) // 2 + pch)).resize((W, H), Image.BILINEAR)
            frame = Image.blend(prev, frame, wk)
        # texte : apparition douce
        alpha = max(0.0, min(1.0, (t - c["t0"]) / 0.32))
        if alpha > 0:
            lay = layers[k]
            if alpha < 1:
                lay = lay.copy()
                a = lay.getchannel("A").point(lambda v: int(v * alpha))
                lay.putalpha(a)
            frame = frame.convert("RGBA")
            frame.alpha_composite(lay)
            frame = frame.convert("RGB")
        arr = np.asarray(frame).astype(np.int16)
        arr += rng.normal(0, 1.9, (H, W, 1)).astype(np.int16)
        np.clip(arr, 0, 255, out=arr)
        p.stdin.write(arr.astype(np.uint8).tobytes())
    p.stdin.close()
    rc = p.wait()
    print("  film", os.path.basename(out), "rc", rc, "%.2f s" % dur)
    return rc


def stills(film, cards, t0, t1):
    design = film["design"]
    bgs = [prep(p, design) for p in film["photos"]]
    os.makedirs("/home/user/work/stills3", exist_ok=True)
    for k, c in enumerate(cards):
        if k % 2 and k not in (len(cards) - 1,):
            continue
        bg = bgs[k % len(bgs)].resize((W, H), Image.LANCZOS)
        lay = LAYER[design](c["title"], c["l1"], c["l2"], c["end"])
        bg = bg.convert("RGBA")
        bg.alpha_composite(lay)
        bg.convert("RGB").resize((W // 3, H // 3), Image.LANCZOS).save(
            "/home/user/work/stills3/%s-%02d.jpg" % (film["key"], k))
    print(" stills", film["key"], len(cards))


def main():
    args = sys.argv[1:]
    audio_only = "--audio" in args
    do_stills = "--stills" in args
    keys = [a for a in args if not a.startswith("-")] or [f["key"] for f in FILMS]
    for film in FILMS:
        if film["key"] not in keys:
            continue
        cards, t0, t1 = build_cards(film)
        film["cstart"] = t0
        dur = t1 - t0
        print(film["key"], "%.2f s" % dur, len(cards), "cartes")
        if do_stills:
            stills(film, cards, t0, t1)
            continue
        if audio_only:
            print(" audio", build_audio(film, dur))
            continue
        audio = os.path.join(CACHE, "one_%s.m4a" % film["key"])
        if not os.path.exists(audio):
            build_audio(film, dur)
        out = os.path.join(LIV, "FILM-%s-9x16.mp4" % film["key"].upper())
        render(film, cards, t0, t1, audio, out)


if __name__ == "__main__":
    main()
