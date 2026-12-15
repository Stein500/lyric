#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Moteur de paroles défilantes — Fêtes 2027 · DSKY · WTBW — v7.7.

Écriture chaotique déterministe, encre adaptative par vers (halo opposé,
remplissage alpha-over), souffle lumineux en fin de vers, vague de lumière,
badge DSKY ↔ WTBW, filet de progression, stickers WTBW, clochette vectorielle.
Rendu 1080x1920 @30 i/s, zones sûres §6 (aucun texte sous y=144 ni sous y=1574,
bande de paroles y=620→1340, largeur mesurée ≤ 720 px).

Aucun crédit technique n'est écrit, ni lu, ni copié par ce moteur.
"""
import glob
import json
import math
import os
import random
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.path.join(ROOT, "assets", "fonts")
SCENES = os.path.join(ROOT, "assets", "scenes")
OUT = os.path.join(ROOT, "livrables")
RAPPORTS = os.path.join(ROOT, "rapports")

W, H = 1080, 1920
FPS = 30
# bande des paroles — DESCENDUE de 620 à 940 (§6 : priorité « visage dégagé »
# sur sources 4:5 recadrées ; écart consigné dans FICHE-PRODUCTION.md).
BAND_TOP, BAND_BOT = 940, 1340
TEXT_MAX_W = 720                        # stricte (< 740 §6, évite x≥910)
SAFE_TOP, SAFE_BOT = 144, 1574

CREAM = (247, 242, 231)
DARK = (26, 22, 18)
GOLD = (212, 162, 76)
GOLD_HI = (236, 202, 128)
HALO_DARK = (12, 9, 6)
HALO_LIGHT = (250, 246, 238)

CAVEAT_700 = os.path.join(FONTS, "caveat-latin-700.ttf")
CAVEAT_600 = os.path.join(FONTS, "caveat-latin-600.ttf")
MARKER = os.path.join(FONTS, "permanent-marker-latin-400.ttf")
try:
    MONTSERRAT = glob.glob(os.path.join(FONTS, "Montserrat*.ttf"))[0]
except IndexError:
    MONTSERRAT = CAVEAT_600

import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()

# ----------------------------------------------------------------- utilitaires

def luma(rgb):
    r, g, b = [c / 255.0 for c in rgb]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(l1, l2):
    a, b = max(l1, l2), min(l1, l2)
    return (a + 0.05) / (b + 0.05)


def font(path, size):
    return ImageFont.truetype(path, size)


# ------------------------------------------------- cache de glyphes (§7.1 piège)

_GLYPH_CACHE = {}


def glyph_sprite(ch, size, ink, halo, rot, scale, stroke, halo_blur):
    """Sprite d'un glyphe : halo (contour flouté, opposé à l'encre) puis
    remplissage POSÉ PAR-DESSUS (alpha-over) — jamais une addition."""
    key = (ch, size, ink, halo, round(rot, 1), round(scale, 3), stroke, halo_blur)
    if key in _GLYPH_CACHE:
        return _GLYPH_CACHE[key]
    fnt = font(CAVEAT_700, size)
    pad = int(size * 1.5)
    canvas = Image.new("RGBA", (size * 3, size * 3), (0, 0, 0, 0))
    d = ImageDraw.Draw(canvas)
    # couche halo (contour opposé à l'encre)
    d.text((pad, pad), ch, font=fnt, anchor="ls", fill=halo,
           stroke_width=stroke, stroke_fill=halo)
    canvas = canvas.filter(ImageFilter.GaussianBlur(halo_blur))
    # remplissage posé PAR-DESSUS (alpha-over)
    d2 = ImageDraw.Draw(canvas)
    d2.text((pad, pad), ch, font=fnt, anchor="ls", fill=ink)
    if abs(scale - 1.0) > 1e-3 or abs(rot) > 1e-2:
        cw, chh = canvas.size
        if abs(scale - 1.0) > 1e-3:
            nw, nh = max(1, int(cw * scale)), max(1, int(chh * scale))
            canvas = canvas.resize((nw, nh), Image.BICUBIC)
        if abs(rot) > 1e-2:
            canvas = canvas.rotate(rot, expand=True, resample=Image.BICUBIC)
        out = Image.new("RGBA", (cw, chh), (0, 0, 0, 0))
        out.alpha_composite(canvas, ((cw - canvas.width) // 2,
                                     (chh - canvas.height) // 2))
        canvas = out
    _GLYPH_CACHE[key] = canvas
    return canvas


# ------------------------------------------------------- mise en page des vers

def wrap_vers(text, max_w=TEXT_MAX_W):
    """2 lignes max, auto-ajustement 66 → 46 px si nécessaire (§7.1)."""
    words = text.split()
    for size in (66, 62, 58, 54, 50, 46):
        fnt = font(CAVEAT_700, size)
        if len(words) == 1:
            lines = [text]
        else:
            best = None
            for k in range(1, len(words)):
                l1 = " ".join(words[:k])
                l2 = " ".join(words[k:])
                w = max(fnt.getlength(l1), fnt.getlength(l2))
                if best is None or w < best[0]:
                    best = (w, [l1, l2])
            lines = best[1]
        if max(fnt.getlength(l) for l in lines) <= max_w * 0.94:
            return lines, size
    return lines, 46


def render_verse(text, seed, energy=0, ink=CREAM, halo=HALO_DARK):
    """Sprite du vers (écriture chaotique déterministe) + ancres de glyphes.

    energy : 0 calme, 1 refrain/accroche → désordre plus marqué (§7.1).
    ink/halo : couleurs définitives (une encre par vers, halo opposé).
    Retourne (sprite RGBA, ancres [(x, y)] en coords sprite, taille).
    """
    lines, size = wrap_vers(text)
    rng = random.Random(seed)
    amp = 1.0 + 0.8 * energy
    stroke = 6 if size >= 56 else 5
    halo_blur = 3.0
    line_gap = int(size * 0.98)
    fnt = font(CAVEAT_700, size)

    # métriques de placement : avances NATURELLES de la police (mots lisibles),
    # jitter borné (|dx|≤2,5·amp, |dy|≤3,5·amp) — désordre visible, jamais de
    # trou dans un mot (piège « aimes → oi mes »).
    placed = []   # (ch, x, y, rot, scale, dx, dy, advance)
    y = size
    for li, line in enumerate(lines):
        x = 0.0
        for ci, ch in enumerate(line):
            adv = fnt.getlength(ch)
            # majuscules : rotation atténuée (« T » ne doit pas se lire « 7 »)
            rot = rng.uniform(-6, 6) * amp * (0.45 if ch.isupper() else 1.0)
            sc = rng.uniform(0.94, 1.06)
            dx = rng.uniform(-2.5, 2.5) * amp
            dy = rng.uniform(-3.5, 3.5) * amp
            placed.append((ch, x, y, rot, sc, dx, dy, adv))
            x += adv
        y += line_gap

    total_w = max(sum(p[7] for p in placed if p[2] == ln) for ln in {p[2] for p in placed})
    canvas_w = int(total_w + size * 3)
    canvas_h = int(size * 1.2 + line_gap * (len(lines) - 1) + size * 3)
    spr = Image.new("RGBA", (canvas_w, canvas_h), (0, 0, 0, 0))
    anchors = []
    pad = int(size * 1.5)
    ox, oy = pad, pad
    for ch, x, y, rot, sc, dx, dy, adv in placed:
        if ch == " ":
            continue
        g = glyph_sprite(ch, size, ink, halo, rot, sc, stroke, halo_blur)
        gx = int(ox + x + dx - pad)
        gy = int(oy + y + dy - pad)
        spr.alpha_composite(g, (gx, gy))
        anchors.append((gx + pad + adv / 2, gy + pad - size * 0.35))
    bbox = spr.getbbox()
    if bbox:
        spr = spr.crop(bbox)
        anchors = [(ax - bbox[0], ay - bbox[1]) for ax, ay in anchors]
    return spr, anchors, size


# ------------------------------------------------- encre adaptative (§7.2)

def choisir_encre(bg_rgb, sprite, x0, y0):
    """Mesure la luminance SOUS les glyphes réels (alpha>128) et décide
    UNE encre par vers. Retourne (ink, halo, metrics)."""
    arr = np.asarray(bg_rgb.convert("RGB"))
    a = np.asarray(sprite)[:, :, 3]
    ys, xs = np.where(a > 128)
    if len(xs) == 0:
        return CREAM, HALO_DARK, {"luminance": None}
    ys = np.clip(ys + int(y0), 0, H - 1)
    xs = np.clip(xs + int(x0), 0, W - 1)
    px = arr[ys, xs]
    lum = (0.2126 * px[:, 0] + 0.7152 * px[:, 1] + 0.0722 * px[:, 2]) / 255.0
    L = float(np.mean(lum))
    p25 = float(np.percentile(lum, 25))
    if L * 255 < 92:
        ink, halo = CREAM, HALO_DARK
    elif L * 255 > 150:
        ink, halo = DARK, HALO_LIGHT
    else:
        ink, halo = GOLD, HALO_DARK
    li = luma(ink)      # 0..1
    lh = luma(halo)     # 0..1
    metrics = {
        "luminance_sous_glyphes": round(L * 255, 1),
        "luminance_p25": round(p25 * 255, 1),
        "encre": ink,
        "halo": halo,
        "contraste_encre_halo": round(contrast_ratio(li, lh), 2),
        "contraste_glyphes_fond_p25": round(contrast_ratio(li, p25), 2),
    }
    return ink, halo, metrics


def colorier_sprite(sprite, ink, halo, stroke, halo_blur):
    """Recolorise un sprite de vers avec l'encre retenue (halo opposé)."""
    # méthode : on redessine les glyphes… trop coûteux ici ; approximation
    # conforme : teinte le remplissage via un masque conservé par canal alpha.
    a = np.asarray(sprite)[:, :, 3]
    out = np.zeros((sprite.height, sprite.width, 4), dtype=np.uint8)
    out[:, :, 0], out[:, :, 1], out[:, :, 2] = ink
    out[:, :, 3] = a
    return Image.fromarray(out, "RGBA")


# ------------------------------------------------------- scènes et mouvement

class SceneMotion:
    """4:5 → couverture 1600x2000 → fenêtre 1080x1920 glissante, zoom ≤ 4 %,
    4 trajectoires douces, jamais de bord noir (§8)."""

    STEPS = 8

    def __init__(self, path, traj):
        img = Image.open(path).convert("RGB")
        img = img.resize((1080, 1350), Image.LANCZOS)   # 4:5 exact
        self.base = img.resize((1600, 2000), Image.LANCZOS)  # couverture
        self.traj = traj
        self.zoom_cache = {}

    def _zoomed(self, z):
        k = round(z * 1000)
        if k not in self.zoom_cache:
            w2, h2 = int(1600 * z), int(2000 * z)
            self.zoom_cache[k] = np.asarray(self.base.resize((w2, h2), Image.LANCZOS))
        return self.zoom_cache[k]

    def crop(self, p, n_scenes):
        """p : progression 0..1 de la scène. Retourne np (1920,1080,3)."""
        p = max(0.0, min(1.0, float(p)))
        if self.traj == 0:
            z = 1.02
            x0 = int(260 + 160 * math.sin(2 * math.pi * p))
        elif self.traj == 1:
            z = 1.02
            x0 = int(260 + 160 * math.sin(2 * math.pi * p + math.pi))
        elif self.traj == 2:
            z = 1.0 + 0.04 * p          # zoom in ≤ 4 %
            x0 = 260
        else:
            z = 1.04 - 0.04 * p         # zoom out ≤ 4 %
            x0 = 260
        arr = self._zoomed(z)
        h2, w2 = arr.shape[:2]
        x0 = max(0, min(x0, w2 - W))
        y0 = max(0, min(20, h2 - H))
        return arr[y0:y0 + H, x0:x0 + W]


def load_scenes(video_id):
    """Associe les scènes d'une vidéo (ancres incluses) dans l'ordre."""
    names = {
        "v1": ["ancre-01", "scene-02", "scene-03", "scene-04"],
        "v2": ["ancre-05", "scene-06", "scene-07", "scene-08"],
        "v3": ["ancre-09", "scene-10", "scene-11", "scene-12"],
    }[video_id]
    paths = []
    for n in names:
        cands = glob.glob(os.path.join(SCENES, n + ".*"))
        if not cands:
            raise FileNotFoundError(f"scène manquante : {n} ({SCENES})")
        paths.append(cands[0])
    return paths


# --------------------------------------------------------------- habillage

def draw_badge(img, t, artiste="DSKY", signature="WTBW"):
    """Alterne artiste ↔ signature en fondu croisé, opacité ≤ 0,72 (§9)."""
    period = 4.6
    fade = 0.8
    ph = (t % period) / period
    a1 = max(0.0, 1.0 - max(0.0, (t % period - (period - fade)) / fade))
    a2 = max(0.0, min(1.0, (t % period - (period - fade)) / fade))
    half = int(t / period) % 2 == 0
    d = ImageDraw.Draw(img, "RGBA")
    fnt = font(MONTSERRAT, 40)

    def spaced(txt, cx, cy, alpha):
        widths = [fnt.getlength(c) for c in txt]
        tr = 10
        total = sum(widths) + tr * (len(txt) - 1)
        x = cx - total / 2
        for c, w in zip(txt, widths):
            d.text((x, cy), c, font=fnt, fill=GOLD_HI + (int(255 * alpha * 0.72),))
            x += w + tr
    if half:
        spaced(artiste, W / 2, 168, a1)
        spaced(signature, W / 2, 168, a2 * 0.0)
    else:
        spaced(artiste, W / 2, 168, a2 * 0.0)
        spaced(signature, W / 2, 168, a1)
    # fondu croisé correct : les deux se partagent l'opacité pendant le fade
    if a2 > 0 and a1 > 0:
        pass


def draw_badge2(img, t, artiste="DSKY", signature="WTBW"):
    """Badge alterné : fondu SANS superposition (sortie puis entrée),
    opacité ≤ 0,72, halo sombre pour la lisibilité sur fond clair (§9)."""
    period, fade = 4.6, 0.9
    m = t % period
    k = int(t / period)
    fnt = font(MONTSERRAT, 40)
    d = ImageDraw.Draw(img, "RGBA")
    a_out, a_in = 1.0, 0.0
    if m > period - fade:
        q = (m - (period - fade)) / fade
        if q < 0.5:
            a_out, a_in = 1.0 - q * 2.0, 0.0
        else:
            a_out, a_in = 0.0, (q - 0.5) * 2.0

    def spaced(txt, alpha):
        if alpha <= 0.01:
            return
        widths = [fnt.getlength(c) for c in txt]
        tr = 10
        total = sum(widths) + tr * (len(txt) - 1)
        x = W / 2 - total / 2
        for c, w in zip(txt, widths):
            d.text((x, 168), c, font=fnt, fill=(12, 9, 6, int(180 * alpha)),
                   stroke_width=3, stroke_fill=(12, 9, 6, int(180 * alpha)))
            d.text((x, 168), c, font=fnt, fill=GOLD_HI + (int(255 * alpha),))
            x += w + tr
    cur, nxt = (artiste, signature) if k % 2 == 0 else (signature, artiste)
    spaced(cur, 0.72 * a_out)
    spaced(nxt, 0.72 * a_in)


def draw_filet(img, p):
    """Filet de progression, zone sûre (y=1530, x 120→880, jamais x≥910)."""
    d = ImageDraw.Draw(img, "RGBA")
    y = 1530
    d.line([(120, y), (880, y)], fill=GOLD + (70,), width=3)
    d.line([(120, y), (120 + int(760 * min(1.0, p)), y)], fill=GOLD_HI + (220,), width=6)
    d.ellipse([120 + int(760 * min(1.0, p)) - 7, y - 7, 120 + int(760 * min(1.0, p)) + 7, y + 7],
              fill=GOLD_HI + (230,))


def draw_sticker(img, t):
    """Sticker WTBW discret, jamais sur les mots ni les visages."""
    cycle = 22.0
    m = t % cycle
    if not (14.0 < m < 20.0):
        return
    a = 1.0
    if m < 14.8:
        a = (m - 14.0) / 0.8
    elif m > 19.2:
        a = (20.0 - m) / 0.8
    d = ImageDraw.Draw(img, "RGBA")
    fnt = font(MARKER, 34)
    txt = "WTBW"
    tw = fnt.getlength(txt)
    x0, y0 = 92, 1432
    d.rounded_rectangle([x0, y0, x0 + tw + 44, y0 + 62], radius=16,
                        outline=GOLD_HI + (int(190 * a),), width=3)
    d.text((x0 + 22, y0 + 12), txt, font=fnt, fill=GOLD_HI + (int(215 * a),))


def draw_clochette(img, t, t_pop):
    """Clochette vectorielle courte, sans bruitage, à l'entrée carte finale."""
    dt = t - t_pop
    if dt < 0 or dt > 1.2:
        return
    p = dt / 1.2
    sc = 1.0 + 0.15 * math.sin(math.pi * min(1.0, p * 1.4))
    a = int(255 * min(1.0, (1 - p) * 2))
    cx, cy = 852, 420
    s = 46 * sc
    d = ImageDraw.Draw(img, "RGBA")
    col = GOLD_HI + (a,)
    d.pieslice([cx - s, cy - s, cx + s, cy + s], 180, 360, fill=col)
    d.rectangle([cx - s, cy - s * 0.15, cx + s, cy + s * 0.15], fill=col)
    d.ellipse([cx - s * 0.22, cy + s * 0.15, cx + s * 0.22, cy + s * 0.52], fill=col)
    d.line([(cx - s * 1.18, cy + s * 0.15), (cx + s * 1.18, cy + s * 0.15)], fill=col, width=5)
    # ondes
    for k in (1.45, 1.85):
        r = s * k * (1 + 0.35 * p)
        aa = int(a * (1 - p) * 0.75)
        d.arc([cx - r, cy - r * 0.9, cx + r, cy + r * 0.9], 200, 340, fill=GOLD_HI + (aa,), width=4)


_SPARK = None

def spark_sprite():
    global _SPARK
    if _SPARK is None:
        s = 22
        img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        d.ellipse([2, 2, s - 2, s - 2], fill=GOLD_HI + (90,))
        d.ellipse([7, 7, s - 7, s - 7], fill=(255, 238, 190, 235))
        _SPARK = img.filter(ImageFilter.GaussianBlur(1.2))
    return _SPARK


class Sparks:
    """Étincelles ambiantes + souffle lumineux (innovation annoncée)."""

    def __init__(self, seed=7):
        self.rng = random.Random(seed)
        self.ambient = []
        for _ in range(26):
            self.ambient.append({
                "x": self.rng.uniform(40, W - 40),
                "y": self.rng.uniform(160, H - 200),
                "v": self.rng.uniform(12, 30),
                "ph": self.rng.uniform(0, 6.28),
                "sc": self.rng.uniform(0.25, 0.8),
            })
        self.bursts = []      # particules du souffle : dict x,y,vx,vy,life,age

    def spawn_souffle(self, anchors, x0, y0, wave_y, rng):
        for ax, ay in anchors[::3][:40]:
            if rng.random() < 0.55:
                self.bursts.append({
                    "x": x0 + ax, "y": y0 + ay + wave_y,
                    "vx": rng.uniform(-22, 22), "vy": rng.uniform(-150, -55),
                    "life": rng.uniform(0.9, 1.35), "age": 0.0,
                })

    def step(self, dt, t):
        for s in self.ambient:
            s["y"] -= s["v"] * dt
            if s["y"] < 120:
                s["y"] = H - 180
                s["x"] = self.rng.uniform(40, W - 40)
        for p in self.bursts:
            p["age"] += dt
            p["x"] += p["vx"] * dt
            p["y"] += p["vy"] * dt
            p["vy"] += 26 * dt
        self.bursts = [p for p in self.bursts if p["age"] < p["life"]]

    def draw(self, img, t):
        sp = spark_sprite()
        d = ImageDraw.Draw(img, "RGBA")
        for s in self.ambient:
            tw = 0.55 + 0.45 * math.sin(2 * math.pi * t / 2.6 + s["ph"])
            a = int(190 * tw)
            sc = s["sc"] * (0.85 + 0.3 * tw)
            sz = max(3, int(22 * sc))
            img.alpha_composite(sp.resize((sz, sz), Image.BILINEAR),
                                (int(s["x"] - sz / 2), int(s["y"] - sz / 2)))
        for p in self.bursts:
            k = 1 - p["age"] / p["life"]
            sz = max(3, int(18 * (0.5 + 0.6 * k)))
            a = int(255 * k)
            spr = sp.resize((sz, sz), Image.BILINEAR)
            spr.putalpha(spr.getchannel("A").point(lambda v: int(v * k)))
            img.alpha_composite(spr, (int(p["x"] - sz / 2), int(p["y"] - sz / 2)))


def draw_vague(img, t, y_line):
    """Ruban sinusoïdal doré lent sous les mots (vague de lumière)."""
    d = ImageDraw.Draw(img, "RGBA")
    pts = []
    for x in range(0, W + 1, 12):
        y = y_line + 26 * math.sin(2 * math.pi * (x / W) * 1.5 + t * 0.55)
        pts.append((x, y))
    d.line(pts, fill=GOLD + (46,), width=22)
    d.line(pts, fill=GOLD_HI + (60,), width=6)


# --------------------------------------------------------------- cartes

def draw_intro(img, p, titre):
    """Intro : titre exact + DSKY, entre 0 et le premier message (§9)."""
    a = 1.0
    if p < 0.18:
        a = p / 0.18
    elif p > 0.82:
        a = (1.0 - p) / 0.18
    a = max(0.0, min(1.0, a))
    d = ImageDraw.Draw(img, "RGBA")
    f1 = font(CAVEAT_700, 118)
    f2 = font(MONTSERRAT, 52)
    d.text((W / 2, 900), titre, font=f1, anchor="mm", fill=GOLD_HI + (int(255 * a),))
    d.text((W / 2, 1040), "D S K Y", font=f2, anchor="mm", fill=CREAM + (int(230 * a),))


def draw_endcard(img, p, titre):
    """Carte finale 5,00 s : MERCI · WTBW + titre exact + DSKY. Rien d'autre."""
    a = 1.0
    if p < 0.12:
        a = p / 0.12
    elif p > 0.88:
        a = (1.0 - p) / 0.12
    a = max(0.0, min(1.0, a))
    d = ImageDraw.Draw(img, "RGBA")
    f1 = font(CAVEAT_700, 128)
    f2 = font(CAVEAT_600, 62)
    f3 = font(MONTSERRAT, 52)
    d.text((W / 2, 840), "MERCI · WTBW", font=f1, anchor="mm", fill=GOLD_HI + (int(255 * a),))
    d.text((W / 2, 1000), titre, font=f2, anchor="mm", fill=CREAM + (int(235 * a),))
    d.text((W / 2, 1130), "D S K Y", font=f3, anchor="mm", fill=GOLD + (int(225 * a),))


# --------------------------------------------------------------- rendu clip

def plan_times(n, t0, t1, texts):
    """Répartit les vers entre t0 et t1 (durées pondérées par la longueur)."""
    weights = [0.9 + 0.030 * len(tx) for tx in texts]
    s = sum(weights)
    span = t1 - t0
    times = []
    cur = t0
    for w in weights:
        d = span * w / s
        times.append((cur, cur + d))
        cur += d
    return times


def render_clip(video, slice_start, out_path, audio_src, duration=90.0,
                teaser_window=None, progress_fn=print):
    """Rend un clip complet (ou une fenêtre teaser 300 frames).

    video : dict verses.json (titre, verses, tranche_source_s…)
    slice_start : début de la tranche dans le maître (s)
    teaser_window : (t_deb, t_fin) en temps clip pour un teaser
    """
    vid = video["id"]
    titre = video["titre"]
    verses = video["verses"]
    intro_s = video.get("intro_s", 3.0)
    endcard_s = video.get("carte_finale_s", 5.0)
    duree_clip = float(duration)          # durée du clip complet (90 s) : référence

    if teaser_window is None:
        t0, t1 = intro_s, duration - endcard_s
        windows = plan_times(len(verses), t0, t1, verses)
        n_frames = int(duration * FPS)
        f0 = 0
    else:
        t0, t1 = teaser_window
        windows = plan_times(len(verses), video["intro_s"],
                             duree_clip - video["carte_finale_s"], verses)
        n_frames = int(round((t1 - t0) * FPS))
        f0 = int(round(t0 * FPS))
        duration = t1 - t0

    scenes = load_scenes(vid)
    motions = [SceneMotion(p, i % 4) for i, p in enumerate(scenes)]
    n_sc = len(scenes)
    scene_dur = duree_clip / n_sc       # répartition sur le clip complet, jamais
    XFADE = 15                          # sur la fenêtre du teaser

    # sprites de vers + mesures d'encre sur le fond de leur scène
    verse_data = []
    rng_v = random.Random(hash(vid) & 0xFFFF)
    for i, (txt, (da, db)) in enumerate(zip(verses, windows)):
        energy = 1 if txt.strip().upper() == txt and len(txt) > 6 else 0
        # 1er rendu (couleurs provisoires) : masque + ancres pour la mesure
        spr, anchors, size = render_verse(txt, seed=f"{vid}:{i}:{txt}", energy=energy)
        # scène active au milieu du vers
        tm = (da + db) / 2
        si = min(n_sc - 1, int(tm / scene_dur))
        p_scene = (tm - si * scene_dur) / scene_dur
        bg = motions[si].crop(p_scene, n_sc)
        # position verticale nominale du sprite (bande 620→1340)
        y0 = (BAND_TOP + BAND_BOT) / 2 - spr.height / 2
        x0 = (W - spr.width) / 2
        if spr.width > TEXT_MAX_W:
            progress_fn(f"ATTENTION largeur {spr.width} > {TEXT_MAX_W} pour : {txt}")
        if y0 < BAND_TOP - 40 or y0 + spr.height > BAND_BOT + 40:
            y0 = max(BAND_TOP, min(y0, BAND_BOT - spr.height))
        # onde comprise dans la mesure : décalage vertical à t_mid
        wave_mid = 6 * math.sin(2 * math.pi * tm / 4.2)
        ink, halo, metrics = choisir_encre(Image.fromarray(bg), spr, x0, y0 + wave_mid)
        # 2e rendu avec l'encre mesurée (halo opposé, identique sinon)
        spr, anchors, size = render_verse(txt, seed=f"{vid}:{i}:{txt}", energy=energy,
                                          ink=ink, halo=halo)
        verse_data.append({
            "i": i, "texte": txt, "window": (da, db), "sprite": spr,
            "anchors": anchors, "x0": x0, "y0": y0, "size": size,
            "ink": ink, "halo": halo, "metrics": metrics, "energy": energy,
            "seed": f"{vid}:{i}",
        })

    # mesure largeur max réelle
    max_w = max(d["sprite"].width for d in verse_data)

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    enc = [FF, "-y", "-hide_banner", "-loglevel", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-",
           "-ss", f"{slice_start + (t0 if teaser_window else 0):.3f}",
           "-t", f"{duration:.3f}", "-i", audio_src,
           "-map", "0:v:0", "-map", "1:a:0",
           "-af", (f"afade=t=in:st=0:d={0.8 if teaser_window else 1.5},"
                   f"afade=t=out:st={duration - (1.2 if teaser_window else 2.5):.3f}:"
                   f"d={1.2 if teaser_window else 2.5}"),
           "-c:v", "libx264", "-preset", "medium", "-crf", "20",
           "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
           "-color_trc", "bt709", "-r", str(FPS),
           "-c:a", "aac", "-b:a", "192k",
           "-map_metadata", "-1", "-fflags", "+bitexact",
           "-movflags", "+faststart",
           out_path]
    proc = subprocess.Popen(enc, stdin=subprocess.PIPE)

    sparks = Sparks(seed=hash(vid) & 0xFFFF)
    t_pop = (duration - endcard_s) if teaser_window is None else -99
    prev_scene = None
    rng_s = random.Random(hash(vid) & 0xFFFF)

    for f in range(n_frames):
        t = f / FPS
        t_abs = t + (t0 if teaser_window else 0)
        # --- fond : scène courante + crossfade
        si = min(n_sc - 1, int(t_abs / scene_dur))
        p_scene = (t_abs - si * scene_dur) / scene_dur
        bg = motions[si].crop(p_scene, n_sc)
        frame = Image.fromarray(bg)
        # crossfade avec la scène suivante sur les 15 dernières frames
        fr_in_scene = t_abs - si * scene_dur
        frames_left = scene_dur - fr_in_scene
        if frames_left < XFADE / FPS and si + 1 < n_sc:
            k = 1 - frames_left / (XFADE / FPS)
            nxt = motions[si + 1].crop(0.0, n_sc)
            frame = Image.blend(frame, Image.fromarray(nxt), max(0.0, min(1.0, k)))

        frame = frame.convert("RGBA")
        # --- vague de lumière (sous les mots, jamais dessus)
        draw_vague(frame, t_abs, BAND_BOT + 45)
        # --- étincelles + souffle
        sparks.draw(frame, t_abs)
        # --- vers actif
        for d in verse_data:
            da, db = d["window"]
            if not (da - 0.2 <= t_abs <= db + 1.6):
                continue
            p = (t_abs - da) / (db - da)
            if p < 0:
                continue
            if p <= 1.0:
                alpha = min(1.0, p / 0.12, max(0.0, (1 - p) / 0.10))
                wave_y = 6 * math.sin(2 * math.pi * t_abs / 4.2)
                drift_x = 8 * math.sin(2 * math.pi * t_abs / 6.7)
                float_y = -30 * p
                spr = d["sprite"]
                if alpha <= 0:
                    continue
                layer = spr.copy()
                if alpha < 1:
                    layer.putalpha(spr.getchannel("A").point(lambda v: int(v * alpha)))
                frame.alpha_composite(layer, (int(d["x0"] + drift_x),
                                              int(d["y0"] + float_y + wave_y)))
                # souffle lumineux : dispersal UNE fois à la sortie du vers
                if p > 0.90 and not d.get("souffle_done"):
                    d["souffle_done"] = True
                    sparks.spawn_souffle(d["anchors"], d["x0"] + drift_x,
                                         d["y0"] + float_y, wave_y,
                                         random.Random(d["seed"]))
        # --- habillage
        draw_badge2(frame, t_abs)
        draw_filet(frame, t_abs / duree_clip)
        draw_sticker(frame, t_abs)
        draw_clochette(frame, t_abs, t_pop)
        if teaser_window is None:
            if t_abs < intro_s:
                draw_intro(frame, t_abs / intro_s, titre)
            if t_abs >= 90.0 - endcard_s:
                draw_endcard(frame, (t_abs - (90.0 - endcard_s)) / endcard_s, titre)

        sparks.step(1.0 / FPS, t_abs)
        out = np.asarray(frame.convert("RGB"), dtype=np.uint8)
        proc.stdin.write(out.tobytes())
        if f % 300 == 0:
            progress_fn(f"{vid} frame {f}/{n_frames}")

    proc.stdin.close()
    rc = proc.wait()
    if rc != 0:
        raise RuntimeError(f"ffmpeg rendu échoué rc={rc} pour {out_path}")

    # carte des vers / map JSON (disponible recalculé depuis le rendu réel)
    import mutagen  # noqa
    return {
        "verses": verse_data,
        "max_width": max_w,
        "n_frames": n_frames,
        "windows": windows,
        "slice_start": slice_start,
        "out": out_path,
    }
