#!/usr/bin/env python3
"""QUATRE FILMS · quatre formats · quatre mouvements de texte.

A. ENTRE TES MAINS   1080×1080  — la ligne entière monte et s'efface
B. DÈS LE DÉBUT      1080×1350  — lettre par lettre
C. CALM IN OFF DOWN  1080×1920  — mot par mot, corps 128 px
D. GBÈTCHÉ VIVI      1920×1080  — glissement horizontal (entrée droite, sortie gauche)

Les fonds viennent de tous les dossiers d'images (assets3 → assets7).

    python3 priere4.py --stills
    python3 priere4.py a b        # seulement certains
    python3 priere4.py            # les quatre
"""
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw

import films3 as E

HERE = os.path.dirname(os.path.abspath(__file__))
CREAM = (0xFB, 0xF6, 0xEC)
GOLD = (0xD9, 0xB3, 0x76)
INK = (0x0A, 0x07, 0x05)


def asset(folder, name):
    return os.path.join(HERE, folder, name + ".jpg")


def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


# ------------------------------------------------------------------ fichiers
FILMS = [
    dict(key="a", size=(1080, 1080), title="ENTRE TES MAINS", motion="lines",
         track="Entre tes mains.mp3", lrc="Entre tes mains.txt", cut=(4.6, 45.8),
         photos=[("assets7", "new-03"), ("assets6", "pri-03"), ("assets6", "pri-01"), ("assets7", "new-05")],
         out="FILM-PRIERE-A-1x1.mp4"),
    dict(key="b", size=(1080, 1350), title="DÈS LE DÉBUT", motion="letters",
         track="Dès le début.mp3", lrc="Dès le début- Jésus-Christ sauveur.txt", cut=(28.6, 50.0),
         photos=[("assets6", "pri-02"), ("assets7", "new-01"), ("assets7", "new-06"), ("assets6", "pri-04")],
         out="FILM-PRIERE-B-4x5.mp4"),
    dict(key="c", size=(1080, 1920), title="CALM IN OFF DOWN", motion="words", mode="cool",
         track="Calm_in _off_down Daïsky.m4a", lrc="Calm in off down.txt", cut=(23.9, 52.2),
         photos=[("assets7", "new-04"), ("assets7", "new-02"), ("assets6", "pri-05"), ("assets4", "flo-03")],
         out="FILM-PRIERE-C-9x16.mp4"),
    dict(key="d", size=(1920, 1080), title="GBÈTCHÉ VIVI", motion="push", mode="color",
         track="Gbètché vivi.mp3", lrc="Gbètché vivi - Bandit positif.txt", cut=(13.3, 44.4),
         photos=[("assets7", "new-02"), ("assets7", "new-06"), ("assets5", "pet-04"), ("assets7", "new-05")],
         out="FILM-PRIERE-D-16x9.mp4"),
]


# --------------------------------------------------------------------- fonds
def grade(im, mode="gold"):
    a = np.asarray(im).astype("float32") / 255.0
    g = (0.30 * a[..., 0] + 0.59 * a[..., 1] + 0.11 * a[..., 2])
    if mode == "cool":
        a = np.stack([g * 0.86, g * 0.90, g * 1.02], -1)
        a = np.clip((a - 0.46) * 1.22 + 0.36, 0, 1) * 0.80
    elif mode == "color":
        a = np.clip((a - 0.44) * 1.16 + 0.44, 0, 1)
        a[..., 0] = np.clip(a[..., 0] * 1.10, 0, 1)
        a[..., 2] = np.clip(a[..., 2] * 0.92, 0, 1)
        a = a * 0.80
    else:
        a = np.stack([g * 1.07, g * 0.99, g * 0.83], -1)
        a = np.clip((a - 0.46) * 1.18 + 0.36, 0, 1) * 0.84
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype("uint8"))


def prep(path, W, H, mode="gold"):
    im = Image.open(path).convert("RGB")
    tw, th = W, H
    sw, sh = im.size
    s = max(tw / sw, th / sh)
    im = im.resize((int(sw * s + 1), int(sh * s + 1)), Image.LANCZOS)
    left = (im.width - tw) // 2
    top = (im.height - th) // 2
    im = im.crop((left, top, left + tw, top + th))
    a = np.asarray(grade(im, mode)).astype("float32") / 255.0
    y = np.linspace(0, 1, H)[:, None]
    x = np.linspace(0, 1, W)[None, :]
    if mode == "cool":
        base = np.array([0.03, 0.04, 0.06])
        veil = np.clip((y - 0.26) / 0.74, 0, 1) ** 1.3 * 0.64
    else:
        base = np.array([0.04, 0.03, 0.02])
        veil = np.clip((y - 0.26) / 0.74, 0, 1) ** 1.3 * 0.64
    a = a * (1 - veil[..., None]) + base * veil[..., None]
    r = np.sqrt(((x - 0.5) * 1.15) ** 2 + ((y - 0.46) * 1.2) ** 2)
    vig = np.clip((r - 0.60) / 0.95, 0, 1) ** 1.5 * 0.55
    a = a * (1 - vig[..., None])
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype("uint8")).convert("RGBA")


# --------------------------------------------------------------------- texte
def layout(d, text, font, maxw):
    words = text.split()
    out, line, w, lines = [], [], 0.0, []
    space = d.textlength(" ", font=font)
    for wd in words:
        ww = d.textlength(wd, font=font)
        if line and w + space + ww > maxw:
            lines.append((line, w))
            line, w = [wd], ww
        else:
            w = w + (space + ww if line else ww)
            line.append(wd)
    if line:
        lines.append((line, w))
    return lines


def card_layout(d, text, W, H, base):
    maxw = W * 0.84
    maxl = 4 if H / W > 1.35 else 3
    for s in (base, int(base * 0.9), int(base * 0.8), int(base * 0.7), int(base * 0.62)):
        f = E.F("PlayfairDisplay.ttf", s)
        ls = layout(d, text, f, maxw)
        if len(ls) <= maxl:
            break
    lh = int(s * 1.30)
    rows = []
    y = 0
    for words, width in ls:
        x = (W - width) / 2
        for wd in words:
            adv = d.textlength(wd, font=f)
            rows.append((wd, x, y))
            x += adv + d.textlength(" ", font=f)
        y += lh
    return dict(f=f, rows=rows, h=y, lh=lh)


def draw_text(layer, card, t, style, W, H, base_y):
    d = ImageDraw.Draw(layer)
    t0, t1 = card["t0"], card["t1"]
    if t < t0:
        return
    cl = card["lay"]
    prog = (t - t0) / max(0.4, t1 - t0)
    drift = int(12 * min(1.0, prog))
    if style == "lines":
        a = ease((t - t0) / 0.55)
        dy = int(52 * (1 - a)) + drift
        for wd, x, y in cl["rows"]:
            d.text((x + 2, base_y + y + dy + 3), wd, font=cl["f"], fill=(0, 0, 0, int(150 * a)))
            d.text((x, base_y + y + dy), wd, font=cl["f"], fill=CREAM + (int(255 * a),))
    elif style == "letters":
        i = 0
        for wd, x, y in cl["rows"]:
            for ch in wd:
                adv = d.textlength(ch, font=cl["f"])
                a = ease((t - t0 - i * 0.028) / 0.32)
                if a > 0:
                    dy = int(26 * (1 - a)) + drift
                    d.text((x + 2, base_y + y + dy + 3), ch, font=cl["f"], fill=(0, 0, 0, int(150 * a)))
                    d.text((x, base_y + y + dy), ch, font=cl["f"], fill=CREAM + (int(255 * a),))
                x += adv
                i += 1
    elif style == "words":
        n = len(cl["rows"])
        span = max(1.0, (t1 - t0) * 0.76)
        for k, (wd, x, y) in enumerate(cl["rows"]):
            t_app = t0 + span * (k / max(1, n))
            age = t - t_app
            if age < 0:
                continue
            a = ease(age / 0.28)
            dy = int(20 * (1 - a)) + drift
            col = GOLD if age < 0.5 else CREAM
            d.text((x + 2, base_y + y + dy + 3), wd, font=cl["f"], fill=(0, 0, 0, int(160 * a)))
            d.text((x, base_y + y + dy), wd, font=cl["f"], fill=col + (int(255 * a),))
    elif style == "push":
        a = ease((t - t0) / 0.45)
        dx = int((1 - a) * W * 0.6)
        for wd, x, y in cl["rows"]:
            d.text((x + dx + 2, base_y + y + 3), wd, font=cl["f"], fill=(0, 0, 0, int(160 * a)))
            d.text((x + dx, base_y + y), wd, font=cl["f"], fill=CREAM + (int(255 * a),))


def fade_out(layer, card, t, style, W, H, base_y):
    """La carte précédente sort en douceur."""
    age = t - card["t1"]
    if age < 0 or age > 0.5:
        return
    a = 1 - age / 0.5
    tmp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw_text(tmp, card, card["t1"], style, W, H, base_y)
    if style == "push":
        px = int(-W * 0.55 * (1 - a))
        tmp = tmp.transform(tmp.size, Image.AFFINE, (1, 0, -px, 0, 1, 0))
    tmp.putalpha(tmp.getchannel("A").point(lambda v: int(v * a)))
    layer.alpha_composite(tmp)


# ------------------------------------------------------------------- décors
def star(d, cx, cy, r, col):
    pts = []
    for i in range(8):
        ang = -np.pi / 2 + i * np.pi / 4
        rr = r if i % 2 == 0 else r * 0.38
        pts.append((cx + rr * np.cos(ang), cy + rr * np.sin(ang)))
    d.polygon(pts, fill=col)


def heart(d, cx, cy, r, col):
    d.ellipse([cx - r, cy - r * 0.92, cx, cy + r * 0.12], fill=col)
    d.ellipse([cx, cy - r * 0.92, cx + r, cy + r * 0.12], fill=col)
    d.polygon([(cx - r * 0.99, cy - r * 0.02), (cx + r * 0.99, cy - r * 0.02), (cx, cy + r * 1.15)], fill=col)


def chrome(frame, film, t):
    W, H = film["size"]
    d = ImageDraw.Draw(frame)
    s = W / 1080.0
    m = int(0.075 * W)
    fs = max(18, int(22 * s))
    E.tracked(d, (m, int(H * 0.055)), film["title"], E.F("Montserrat.ttf", fs), GOLD + (235,), 7.6 * s)
    d.line([m, int(H * 0.055) + int(fs * 2.1), m + int(120 * s), int(H * 0.055) + int(fs * 2.1)],
           fill=GOLD + (150,), width=1)
    star(d, W - m - int(8 * s), int(H * 0.062), int(9 * s), GOLD + (200,))

    sig = max(26, int(36 * s))
    tw = 0
    for ch in "DSKY WTBW":
        tw += d.textlength(ch, font=E.F("Montserrat.ttf", sig)) + 7.6 * s
    x0 = (W - tw - 34 * s) / 2
    y0 = H - int(0.052 * H) - sig
    E.sigil(d, x0 + 10 * s, y0 + sig * 0.45, 0.58 * sig, GOLD + (240,), max(1, int(2 * s)))
    E.tracked(d, (x0 + 34 * s, y0), "DSKY WTBW", E.F("Montserrat.ttf", sig), CREAM + (252,), 7.6 * s)


# ------------------------------------------------------------------ montage
def build(film):
    cards = []
    lines = [x for x in E.lrc(os.path.join(E.REPO, film["lrc"])) if film["cut"][0] <= x[0] < film["cut"][1]]
    if not lines:
        raise SystemExit("aucune ligne pour " + film["key"])
    return lines


def render(film):
    W, H = film["size"]
    lines = build(film)
    dur = film["cut"][1] - film["cut"][0]
    base = int(min(0.132 * W, 0.150 * H))
    d0 = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    cards = []
    for i, (t, txt) in enumerate(lines):
        t1 = lines[i + 1][0] if i + 1 < len(lines) else film["cut"][1]
        cards.append(dict(t0=t, t1=t1, text=txt, lay=card_layout(d0, txt, W, H, base)))
    # carton final
    last = cards[-1]
    cards.append(dict(t0=film["cut"][1], t1=film["cut"][1] + 4.2, text="", lay=None))

    bgs = [prep(asset(f, n), W, H, film.get("mode", "gold")) for f, n in film["photos"]]
    audio = os.path.join(E.CACHE, "p4_%s.m4a" % film["key"])
    if not os.path.exists(audio):
        subprocess.run([E.FFMPEG, "-y", "-v", "error", "-ss", "%.3f" % film["cut"][0], "-t", "%.3f" % dur,
                        "-i", os.path.join(E.REPO, film["track"]), "-af",
                        "loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.94,"
                        "afade=t=in:st=0:d=0.6,afade=t=out:st=%.2f:d=1.6" % (dur - 1.7),
                        "-vn", "-map", "0:a:0", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", audio],
                       check=True)
    total = dur + 4.2
    out = os.path.join(E.LIV, film["out"])
    p = subprocess.Popen(
        [E.FFMPEG, "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
         "-s", "%dx%d" % (W, H), "-r", "30", "-i", "-", "-i", audio,
         "-map", "0:v:0", "-map", "1:a:0", "-t", "%.3f" % total,
         "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-pix_fmt", "yuv420p",
         "-profile:v", "high", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out],
        stdin=subprocess.PIPE)
    rng = np.random.default_rng(hash(film["key"]) % 1000)
    n = int(total * 30)
    base_y = int(H * 0.55) - 0
    for fi in range(n):
        t = fi / 30.0
        t_abs = film["cut"][0] + t
        k = min(len(bgs) - 1, int((t / total) * len(bgs)))
        z = 1.0 + 0.05 * (t / total)
        cw, ch = int(W * z), int(H * z)
        ox = (bgs[k].width - cw) // 2
        oy = (bgs[k].height - ch) // 2
        frame = bgs[k].crop((ox, oy, ox + cw, oy + ch)).resize((W, H), Image.BILINEAR).convert("RGBA")

        cur, prev = None, None
        for c in cards:
            if t_abs >= c["t0"]:
                prev, cur = cur, c
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        if cur is not None and cur["lay"] is not None:
            by = int(H * 0.72) - cur["lay"]["h"]
            draw_text(layer, cur, t_abs, film["motion"], W, H, by)
        if prev is not None and prev["lay"] is not None and cur is not None:
            by = int(H * 0.72) - prev["lay"]["h"]
            fade_out(layer, prev, t_abs, film["motion"], W, H, by)
        frame.alpha_composite(layer)
        if t > total - 4.4:
            a = ease((t - (total - 4.4)) / 0.7)
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ovd = ImageDraw.Draw(ov)
            ovd.rectangle([0, 0, W, H], fill=(6, 5, 4, int(120 * a)))
            fs = int(min(0.130 * W, 0.145 * H))
            E.tracked(ovd, (W // 2, int(H * 0.42)), "DSKY WTBW", E.F("PlayfairDisplay.ttf", fs),
                      CREAM + (int(255 * a),), 5, anchor_mid=True)
            heart(ovd, W // 2, int(H * 0.60), int(fs * 0.22), GOLD + (int(240 * a),))
            E.tracked(ovd, (W // 2, int(H * 0.66)), "WOLOF TECHSTEIN BEAT WÊ", E.F("Montserrat.ttf", int(24 * W / 1080)),
                      GOLD + (int(240 * a),), 7 * W / 1080, anchor_mid=True)
            frame.alpha_composite(ov)
        chrome(frame, film, t)
        arr = np.asarray(frame.convert("RGB")).astype(np.int16)
        arr += rng.normal(0, 1.6, (H, W, 1)).astype(np.int16)
        np.clip(arr, 0, 255, out=arr)
        p.stdin.write(arr.astype(np.uint8).tobytes())
        if fi % 300 == 0:
            print("  %s %.0f/%.0f s" % (film["key"], t, total), flush=True)
    p.stdin.close()
    print("film", film["out"], "rc", p.wait(), "%.1f s" % total)


def stills():
    os.makedirs("/home/user/work/stills7", exist_ok=True)
    for film in FILMS:
        W, H = film["size"]
        lines = build(film)
        base = int(min(0.132 * W, 0.150 * H))
        d0 = ImageDraw.Draw(Image.new("RGB", (8, 8)))
        t, txt = lines[min(2, len(lines) - 1)]
        lay = card_layout(d0, txt, W, H, base)
        bg = prep(asset(*film["photos"][0]), W, H, film.get("mode", "gold"))
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        c = dict(t0=t, t1=t + 6, text=txt, lay=lay)
        draw_text(layer, c, t + 3.5, film["motion"], W, H, int(H * 0.72) - lay["h"])
        bg.alpha_composite(layer)
        chrome(bg, film, 0)
        sc = 340 / max(W, H)
        bg.convert("RGB").resize((int(W * sc), int(H * sc)), Image.LANCZOS).save(
            "/home/user/work/stills7/%s.jpg" % film["key"])
        print("still", film["key"], txt[:40], "police", lay["f"].size)


if __name__ == "__main__":
    if "--stills" in sys.argv:
        stills()
        sys.exit()
    keys = [a for a in sys.argv[1:] if not a.startswith("-")] or [f["key"] for f in FILMS]
    for f in FILMS:
        if f["key"] in keys:
            render(f)
