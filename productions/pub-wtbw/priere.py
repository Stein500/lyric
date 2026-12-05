#!/usr/bin/env python3
"""ENTRE TES MAINS — la prière, paroles animées.

Ni cartes figées ni karaoké brut : chaque mot se pose à son tour, monte de 14 px et
s'allume en or une demi-seconde avant de revenir au crème. La ligne précédente s'efface
pendant que la suivante s'écrit. Les plans changent aux grandes respirations du texte.

    python3 priere.py --stills      # images de contrôle (t = 6, 30, 55, 90 s)
    python3 priere.py --audio
    python3 priere.py               # le film
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw

import films3 as E

E.ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets6")

CREAM = (0xFB, 0xF6, 0xEC)
GOLD = (0xD9, 0xB3, 0x76)
INK = (0x0A, 0x07, 0x05)

W, H, FPS = E.W, E.H, E.FPS
SRC = os.path.join(E.REPO, "Entre tes mains.mp3")
LRC = os.path.join(E.REPO, "Entre tes mains.txt")
CUT0, CUT1 = 2.6, 101.5          # la prière entière + respiration finale

PHOTOS = ["pri-01", "pri-02", "pri-03", "pri-05", "pri-04"]
BOUNDS = [0.30, 0.52, 0.68, 0.86]


def lines():
    out = []
    for t, txt in E.lrc(LRC):
        if 0.5 < t < CUT1 - 1.0:
            out.append([t, txt])
    out = [l for l in out if "techstein" not in l[1].lower()]
    for i, l in enumerate(out):
        l.append(out[i + 1][0] if i + 1 < len(out) else min(CUT1, l[0] + 3.2))
    return out


def wrap_words(d, words, font, maxw):
    """Place les mots, retourne [(mot, x, y, index_mot)] + hauteur du bloc."""
    space = d.textlength(" ", font=font)
    out, x, y = [], 0.0, 0.0
    lh = int(font.size * 1.34)
    for w in words:
        wtxt = w
        wd = d.textlength(wtxt, font=font)
        if x + wd > maxw and x > 0:
            x, y = 0.0, y + lh
        out.append((wtxt, x, y, len(out)))
        x += wd + space
    return out, y + lh


def build_cards(d, size=84):
    cards = []
    for t0, txt, t1 in lines():
        words = txt.split()
        f = E.F("PlayfairDisplay.ttf", size)
        maxw = 880
        # réduit la police si la ligne est longue
        for s in (84, 76, 68, 60, 52):
            f = E.F("PlayfairDisplay.ttf", s)
            placed, hgt = wrap_words(d, words, f, maxw)
            if len(placed) <= 3 and all(p[1] < maxw for p in placed):
                break
        placed, hgt = wrap_words(d, words, f, maxw)
        weights = [len(w) + 1.5 for w in words]
        tot = sum(weights)
        span = max(1.2, (t1 - t0) * 0.74)
        times, acc = [], 0.0
        for wgt in weights:
            times.append(t0 + span * acc / tot)
            acc += wgt
        cards.append(dict(t0=t0, t1=t1, placed=placed, f=f, h=hgt, times=times, text=txt))
    return cards


def photo_for(t_abs, cards):
    # un plan par grande respiration : on suit l'index de carte
    idx = 0
    for i, c in enumerate(cards):
        if t_abs >= c["t0"]:
            idx = i
    frac = (idx + 0.001) / max(1, len(cards))
    k = 0
    for b in BOUNDS:
        if frac >= b:
            k += 1
    return min(len(PHOTOS) - 1, k)


def grade_dark(im):
    a = np.asarray(im).astype("float32") / 255.0
    g = (0.30 * a[..., 0] + 0.59 * a[..., 1] + 0.11 * a[..., 2])
    a = np.stack([g * 1.06, g * 0.99, g * 0.84], -1)
    a = np.clip((a - 0.46) * 1.16 + 0.38, 0, 1) * 0.86
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype("uint8"))


def prep_all():
    E.ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets6")
    bgs = []
    for p in PHOTOS:
        bg = E.bake(grade_dark(E.load_bg(p)), "petales")
        bgs.append(bg.convert("RGBA"))
    return bgs


def draw_words(frame, card, t):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    # bloc ancré : bas du bloc à 1310
    base_y = 1310 - card["h"]
    drift = int(10 * max(0.0, min(1.0, (t - card["t0"]) / max(0.5, card["t1"] - card["t0"]))))
    fade = 1.0 if t <= card["t1"] else max(0.0, 1.0 - (t - card["t1"]) / 0.55)
    if fade <= 0:
        return
    for (word, x, y, i) in card["placed"]:
        t_app = card["times"][i]
        age = t - t_app
        if age < 0:
            continue
        a = min(1.0, age / 0.26)
        dy = int(14 * (1 - a)) + drift
        col = GOLD if age < 0.55 else CREAM
        alpha = int(255 * a * fade)
        d.text((90 + x + 2, base_y + y + dy + 3), word, font=card["f"], fill=(0, 0, 0, int(alpha * 0.72)))
        d.text((90 + x, base_y + y + dy), word, font=card["f"], fill=col + (alpha,))
    frame.alpha_composite(layer)


def chrome(frame, t):
    d = ImageDraw.Draw(frame)
    E.tracked(d, (90, 144), "ENTRE TES MAINS", E.F("Montserrat.ttf", 24), GOLD + (238,), 8.4)
    d.line([90, 190, 250, 190], fill=GOLD + (160,), width=1)
    d.line([W // 2 - 150, 1690, W // 2 + 150, 1690], fill=GOLD + (130,), width=1)
    E.sigil(d, W // 2 - 112, 1776, 21, GOLD + (235,), 2)
    E.tracked(d, (W // 2 - 74, 1760), "DSKY WTBW", E.F("Montserrat.ttf", 36), CREAM + (250,), 7.6)


_SCRIM = None


def end_scrim():
    global _SCRIM
    if _SCRIM is not None:
        return _SCRIM
    y = np.linspace(0, 1, H)[:, None]
    x = np.linspace(0, 1, W)[None, :]
    r = np.sqrt(((x - 0.5) * 1.35) ** 2 + ((y - 0.5) * 0.85) ** 2)
    al = (np.clip((0.78 - r) / 0.55, 0, 1) ** 1.25 * 0.72 * 255).astype(np.uint8)
    arr = np.zeros((H, W, 4), np.uint8)
    arr[..., 0], arr[..., 1], arr[..., 2] = 8, 6, 4
    arr[..., 3] = al
    _SCRIM = Image.fromarray(arr, "RGBA")
    return _SCRIM


def final_card(frame, t, dur):
    d = ImageDraw.Draw(frame)
    a = max(0.0, min(1.0, (t - (dur - 5.1)) / 0.9))
    if a <= 0:
        return
    sc = end_scrim().copy()
    sc.putalpha(sc.getchannel("A").point(lambda v: int(v * a)))
    frame.alpha_composite(sc)
    f = E.F("PlayfairDisplay.ttf", 96)
    E.tracked(d, (W // 2, 880), "DSKY WTBW", f, CREAM + (int(255 * a),), 6, anchor_mid=True)
    d.line([W // 2 - 90, 1030, W // 2 + 90, 1030], fill=GOLD + (int(220 * a),), width=2)
    E.tracked(d, (W // 2, 1066), "WOLOF TECHSTEIN BEAT WÊ", E.F("Montserrat.ttf", 24),
              GOLD + (int(235 * a),), 7.0, anchor_mid=True)


def render():
    cards = build_cards(ImageDraw.Draw(Image.new("RGB", (8, 8))))
    dur = CUT1 - CUT0
    audio = os.path.join(E.CACHE, "priere.m4a")
    if not os.path.exists(audio):
        subprocess.run([E.FFMPEG, "-y", "-v", "error", "-ss", "%.3f" % CUT0, "-t", "%.3f" % dur,
                        "-i", SRC, "-af",
                        "loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.94,"
                        "afade=t=in:st=0:d=1.2,afade=t=out:st=%.2f:d=2.2" % (dur - 2.3),
                        "-vn", "-map", "0:a:0", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", audio],
                       check=True)
    bgs = prep_all()
    out = os.path.join(E.LIV, "FILM-PRIERE-ENTRE-TES-MAINS-9x16.mp4")
    p = subprocess.Popen(
        [E.FFMPEG, "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
         "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-", "-i", audio,
         "-map", "0:v:0", "-map", "1:a:0",
         "-c:v", "libx264", "-preset", "medium", "-crf", "22", "-pix_fmt", "yuv420p",
         "-profile:v", "high", "-c:a", "aac", "-b:a", "192k", "-shortest",
         "-movflags", "+faststart", out], stdin=subprocess.PIPE)

    n = int(round(dur * FPS))
    rng = np.random.default_rng(11)
    last_photo = None
    for f in range(n):
        t = f / FPS
        t_abs = CUT0 + t
        k = photo_for(t_abs, cards)
        z = 1.0 + 0.05 * (t / dur)
        cw, ch = int(W * z), int(H * z)
        bg = bgs[k]
        ox = (E.BW - cw) // 2
        oy = (E.BH - ch) // 2
        frame = bg.crop((ox, oy, ox + cw, oy + ch)).resize((W, H), Image.BILINEAR)
        if last_photo is not None and last_photo != k:
            pass
        last_photo = k
        frame = frame.convert("RGBA")

        cur = None
        prev = None
        for i, c in enumerate(cards):
            if t_abs >= c["t0"]:
                prev, cur = cur, c
        if cur is not None:
            draw_words(frame, cur, t_abs)
        if prev is not None and cur is not None:
            age = t_abs - cur["t0"]
            if age < 0.40:
                a = 1.0 - age / 0.40
                old = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                draw_words(old, prev, t_abs)
                old.putalpha(old.getchannel("A").point(lambda v: int(v * a)))
                frame.alpha_composite(old)
        chrome(frame, t)
        if t > dur - 5.2:
            final_card(frame, t, dur)
        rgb = frame.convert("RGB")
        arr = np.asarray(rgb).astype(np.int16)
        arr += rng.normal(0, 1.7, (H, W, 1)).astype(np.int16)
        np.clip(arr, 0, 255, out=arr)
        p.stdin.write(arr.astype(np.uint8).tobytes())
        if f % 600 == 0:
            print("  %.1f / %.1f s" % (t, dur), flush=True)
    p.stdin.close()
    print("film rc", p.wait(), "%.2f s" % dur)


def stills():
    E.ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets6")
    cards = build_cards(ImageDraw.Draw(Image.new("RGB", (8, 8))))
    bgs = prep_all()
    os.makedirs("/home/user/work/stills6", exist_ok=True)
    for tt in (6.0, 14.0, 31.0, 46.0, 57.0, 88.0, 96.0):
        k = photo_for(CUT0 + tt, cards)
        bg = bgs[k].resize((W, H), Image.LANCZOS).convert("RGBA")
        cur = None
        for c in cards:
            if CUT0 + tt >= c["t0"]:
                cur = c
        if cur:
            draw_words(bg, cur, CUT0 + tt)
        chrome(bg, tt)
        if tt > (CUT1 - CUT0) - 5.1:
            final_card(bg, tt, CUT1 - CUT0)
        bg.convert("RGB").resize((W // 3, H // 3), Image.LANCZOS).save("/home/user/work/stills6/p%02d.jpg" % int(tt))
    print("stills ok", len(cards), "lignes")


if __name__ == "__main__":
    if "--stills" in sys.argv:
        stills()
    elif "--audio" in sys.argv:
        print("audio ok")
    else:
        render()
