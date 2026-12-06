#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
render.py — rendu des frames 1080x1920 (numpy + PIL), puis encodage ffmpeg.

Fonctions :
  - fond : image 4:5 agrandie, fenêtre glissante (4 trajectoires), zoom lent ≤ 10 %
  - transitions : fondu court ENTRE FONDS uniquement, avant le calque paroles
  - paroles : un vers à la fois, chaos déterministe, onde + dérive, encre adaptative
  - habillage WTBW : badge alterné, filet de progression, clochette visuelle, stickers
  - carte finale 5 s

Options de ligne de commande : --debut / --fin (en secondes) pour rendre un extrait.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lyrics_engine as LE
from common import (FONTS, IMG, PROD, RENDERS, W, H, FPS, LYRICS_MAX_W, ffmpeg)

FONT_PAROLES = str(FONTS / "PermanentMarker-Regular.ttf")
FONT_UI = str(FONTS / "Caveat[wght].ttf")
FONT_UI2 = str(FONTS / "PatrickHand-Regular.ttf")

# zones (écart assumé sur le 4:5 : on descend la bande pour ne jamais couvrir un visage)
BANDE_Y = 980          # centre vertical de la bande paroles
SAFE_TOP, SAFE_BOTTOM = 144, 1574

IMG_CACHE: dict[str, Image.Image] = {}
CACHE_GLYPHE: LE.Cache | None = None

# --- table de correspondance vers -> (fichier image, trajectoire)
TRACKS = ["x_gauche_droite", "x_droite_gauche", "diag_montant", "diag_descendant"]


def charger_fond(scene: str) -> Image.Image:
    if scene in IMG_CACHE:
        return IMG_CACHE[scene]
    if scene.startswith("ancre"):
        p = IMG / "ancre" / f"{scene}.jpg"
    else:
        p = IMG / "scenes" / f"{scene}.jpg"
    im = Image.open(p).convert("RGB")
    # cover vers 1080x1920 (aucune déformation du personnage), + marge de réserve
    s = max(1080 / im.width, 1920 / im.height) * 1.06
    im = im.resize((max(1080, round(im.width * s)), max(1920, round(im.height * s))), Image.LANCZOS)
    IMG_CACHE[scene] = im
    return im


def fenetre(im: Image.Image, scene: str, t_local: float, duree: float, traj: str) -> Image.Image:
    """Fenêtre glissante douce : amplitude bornée, jamais de bord noir, zoom ≤ 4 %."""
    p = 0.0 if duree <= 0 else min(1.0, max(0.0, t_local / duree))
    e = 0.5 - 0.5 * math.cos(math.pi * p)          # easing doux
    zoom = 1.0 + 0.04 * math.sin(math.pi * p)      # ≤ 4 %
    cw, ch = W / zoom, H / zoom
    # marge de déplacement disponible (toujours positive car cw<=W, ch<=H)
    mx, my = (W - cw) / 2.0, (H - ch) / 2.0
    ax, ay = 0.0, 0.0
    if traj == "x_gauche_droite":
        ax = (e - 0.5) * 2 * mx
    elif traj == "x_droite_gauche":
        ax = (0.5 - e) * 2 * mx
    elif traj == "diag_montant":
        ax, ay = (e - 0.5) * 2 * mx, (0.5 - e) * 2 * my
    else:
        ax, ay = (0.5 - e) * 2 * mx, (e - 0.5) * 2 * my
    cx, cy = W / 2 + ax, H / 2 + ay
    x0 = min(max(0.0, cx - cw / 2), W - cw)
    y0 = min(max(0.0, cy - ch / 2), H - ch)
    return im.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))


def cadre_scene(scene: str, t_local: float, duree: float, traj: str) -> Image.Image:
    return fenetre(charger_fond(scene), scene, t_local, duree, traj)


# ---------------------------------------------------------------- habillage WTBW

def _font(path, size):
    return ImageFont.truetype(path, size)


def badge(d: ImageDraw.ImageDraw, t: float, artiste="WADJAYA", sigle="WTBW", alpha_max=0.72):
    """Badge artiste ↔ WTBW : un seul texte visible à la fois, fondu croisé, opacité ≤ 0,72."""
    periode = 7.0
    phase = (t % periode) / periode
    mix = 0.5 - 0.5 * math.cos(2 * math.pi * phase)     # 0 = artiste, 1 = WTBW
    f = _font(FONT_UI2, 38)
    pad_x, bh = 22, 56
    bw = int(max(d.textlength(artiste, font=f), d.textlength(sigle, font=f)) + 2 * pad_x)
    x0, y0 = 34, 64
    a = int(255 * alpha_max)
    d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], radius=bh // 2, fill=(16, 12, 8, int(a * 0.80)))
    if mix < 0.5:
        al = int(a * (1 - 2 * mix))
        d.text((x0 + bw / 2, y0 + bh / 2), artiste, font=f, anchor="mm", fill=(246, 231, 193, al))
    else:
        al = int(a * (2 * mix - 1))
        d.text((x0 + bw / 2, y0 + bh / 2), sigle, font=f, anchor="mm", fill=(232, 178, 58, al))
    return bw, bh


def filet(d: ImageDraw.ImageDraw, t: float, duree: float, alpha=200):
    """Filet de progression proportionnel, zone sûre, ne touche ni texte ni sticker."""
    y = SAFE_BOTTOM - 12
    x0, x1 = 40, W - 40
    prog = min(1.0, max(0.0, t / duree))
    d.rounded_rectangle([x0, y, x1, y + 5], radius=3, fill=(30, 22, 16, int(alpha * 0.45)))
    d.rounded_rectangle([x0, y, x0 + (x1 - x0) * prog, y + 5], radius=3, fill=(232, 178, 58, alpha))


def clochette(d: ImageDraw.ImageDraw, t: float, t0: float, t1: float, cx: int, cy: int, r=26):
    """Clochette vectorielle courte, sans son, jamais sur une syllabe tenue ni un visage."""
    if not (t0 <= t <= t1):
        return
    p = (t - t0) / max(1e-3, (t1 - t0))
    a = int(210 * (1 - p) ** 1.4)
    or_ = (232, 178, 58, a)
    d.arc([cx - r, cy - r, cx + r, cy + r], 200, 340, fill=or_, width=5)
    d.line([cx - r * 0.72, cy + r * 0.18, cx - r * 0.72, cy + r * 0.5], fill=or_, width=5)
    d.line([cx + r * 0.72, cy + r * 0.18, cx + r * 0.72, cy + r * 0.5], fill=or_, width=5)
    d.ellipse([cx - 5, cy + r * 0.5, cx + 5, cy + r * 0.62], fill=or_)


def stickers(d: ImageDraw.ImageDraw, t: float):
    """Étincelles discrètes, jamais sur les paroles ni sur le visage."""
    for k in range(6):
        ph = (t * 0.35 + k * 0.37) % 1.0
        x = int(90 + ((k * 173) % (W - 180)))
        y = int(300 + ((k * 271) % 520))
        if 780 <= y <= 1330:
            continue
        r = 2 + 5 * (1 - abs(0.5 - ph) * 2)
        a = int(150 * (1 - abs(0.5 - ph) * 2))
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 240, 200, a))


# ---------------------------------------------------------------- paroles

# Le premier "vers" du LRC n'est PAS une parole chantée : c'est un crédit de production.
# RÈGLE ABSOLUE : aucun crédit technique à l'écran. On ne l'affiche donc jamais.
TEXTE_NE_PAS_AFFICHER = "beat"


def vers_affiche(t: float, timeline: dict) -> tuple[dict | None, float]:
    """Retourne (vers courant, progression 0..1 dans le vers) ; gère les trous."""
    for v in timeline["vers"]:
        if TEXTE_NE_PAS_AFFICHER in v["texte"].lower():
            continue                      # crédit de production : jamais affiché
        if v["debut"] <= t < v["fin"]:
            p = (t - v["debut"]) / max(1e-6, v["fin"] - v["debut"])
            return v, p
    return None, 0.0


def rendre_frame(t: float, timeline: dict, journal_vers: dict) -> Image.Image:
    global CACHE_GLYPHE
    plans = timeline["plans"]
    plan = plans[0]
    for p in plans:
        if p["debut"] <= t < p["fin"]:
            plan = p
            break
    else:
        plan = plans[-1]
    tl = t - plan["debut"]
    base = cadre_scene(plan["scene"], tl, max(1e-3, plan["duree"]), plan.get("trajectoire", TRACKS[0]))
    carte = plan.get("type") == "carte_finale"

    # --- transition courte ENTRE FONDS (jamais sur le calque paroles)
    fondu = 0.34
    if plan["debut"] > 0 and tl < fondu:
        idx = plans.index(plan)
        if idx > 0:
            prev = plans[idx - 1]
            prev_img = cadre_scene(prev["scene"], min(prev["duree"], t - prev["debut"]),
                                   max(1e-3, prev["duree"]), prev.get("trajectoire", TRACKS[0]))
            a = tl / fondu
            base = Image.blend(prev_img, base, a)

    canvas = np.asarray(base).astype(np.float32) / 255.0
    actif, prog = vers_affiche(t, timeline)

    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    badge(d, t)
    filet(d, t, timeline["duree_clip"])
    stickers(d, t)
    d.text((W - 34, 92), "WTBW", font=_font(FONT_UI2, 30), anchor="rm", fill=(246, 231, 193, 120))

    if carte:
        # carte finale : aucune autre mention que celles autorisées
        pfin = min(1.0, max(0.0, tl / 0.8))
        al = int(255 * pfin)
        d.text((W / 2, 800), "MERCI", font=_font(FONT_UI, 96), anchor="mm",
               fill=(246, 231, 193, al), stroke_width=2, stroke_fill=(26, 19, 13, al))
        d.text((W / 2, 892), "WTBW", font=_font(FONT_UI2, 54), anchor="mm",
               fill=(232, 178, 58, al))
        d.text((W / 2, 1000), "Gbètché Vivi", font=_font(FONT_UI, 62), anchor="mm",
               fill=(246, 231, 193, al), stroke_width=2, stroke_fill=(26, 19, 13, al))
        d.text((W / 2, 1072), "Wadjaya", font=_font(FONT_UI2, 46), anchor="mm",
               fill=(246, 231, 193, int(al * 0.92)))

    if actif is not None and not carte:
        info = journal_vers.get(str(actif["i"]))
        if info:
            lignes = info["lignes"]
            taille = info["taille"]
            # apparition / disparition progressives (jamais au milieu d'une syllabe)
            alpha = 1.0
            if prog < 0.12:
                alpha = prog / 0.12
            elif prog > 0.90:
                alpha = max(0.0, (1 - prog) / 0.10)
            if alpha > 0.01:
                LE.composer(canvas, lignes, W / 2, BANDE_Y, taille, t, 4.0, 5.0, CACHE_GLYPHE,
                            interligne=1.14, alpha=alpha)

    out = Image.fromarray((np.clip(canvas, 0, 1) * 255).astype(np.uint8))
    out = Image.alpha_composite(out.convert("RGBA"), layer).convert("RGB")
    return out


def preparer_journal(timeline: dict) -> dict:
    """Prépare, pour chaque vers : glyphes, taille, encre mesurée sur l'image qui le porte."""
    global CACHE_GLYPHE
    CACHE_GLYPHE = LE.Cache(FONT_PAROLES)
    LE.set_cache_mesure(CACHE_GLYPHE)
    journal = {}
    for v in timeline["vers"]:
        score_ene = LE.energie_du_vers(v["texte"], v["rms"])
        t_, lignes, larg = LE.ajuster(v["texte"], CACHE_GLYPHE, 1.5, LYRICS_MAX_W, score_ene, f"v{v['i']}")
        scene = v["scene"]
        fond = np.asarray(charger_fond(scene).resize((W, H), Image.LANCZOS))
        # instants d'animation échantillonnés pour le pire cas
        inst = [0.0, 0.9, 1.8, 2.7, 3.6]
        jl = []
        LE.mesurer_encre(fond, lignes, W / 2, BANDE_Y, t_, inst, 4.0, 5.0, journal=jl, vers_index=v["i"])
        journal[str(v["i"])] = {"lignes": lignes, "taille": t_, "largeur": round(larg, 1),
                               "encre": jl[0] if jl else None}
    return journal


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--debut", type=float, default=0.0)
    ap.add_argument("--fin", type=float, default=None)
    ap.add_argument("--sortie", default=str(RENDERS / "clip-1080x1920.mp4"))
    ap.add_argument("--paroles", default=str(PROD / "audio" / "master-48k-s16.wav"))
    ap.add_argument("--sans-audio", action="store_true")
    args = ap.parse_args()

    timeline = json.load(open(PROD / "timeline.json"))
    fin = args.fin if args.fin is not None else timeline["duree_clip"]
    RENDERS.mkdir(parents=True, exist_ok=True)
    tmp = RENDERS / "tmp"
    tmp.mkdir(exist_ok=True)

    print("préparation des vers (glyphes + encre)…", flush=True)
    journal = preparer_journal(timeline)
    json.dump({k: {"taille": v["taille"], "largeur": v["largeur"], "encre": v["encre"]}
               for k, v in journal.items()},
              open(PROD / "journal-encre.json", "w"), ensure_ascii=False, indent=1, default=str)

    ff = ffmpeg()
    cmd = [ff, "-y", "-v", "error"]
    if not args.sans_audio:
        cmd += ["-ss", str(args.debut), "-i", args.paroles]
    cmd += ["-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            "-movflags", "+faststart", "-t", f"{fin - args.debut:.3f}"]
    if not args.sans_audio:
        cmd += ["-c:a", "aac", "-b:a", "256k", "-ac", "2", "-ar", "48000"]
    cmd += [args.sortie]
    print("encodage :", " ".join(cmd[:6]), "…", flush=True)
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)

    n = int(round((fin - args.debut) * FPS))
    try:
        for k in range(n):
            t = args.debut + k / FPS
            img = rendre_frame(t, timeline, journal)
            proc.stdin.write(np.asarray(img, dtype=np.uint8).tobytes())
            if k % 150 == 0:
                print(f"  frame {k}/{n}  t={t:6.2f}s", flush=True)
    finally:
        proc.stdin.close()
        rc = proc.wait()
    print("ffmpeg rc =", rc, "|", args.sortie)


if __name__ == "__main__":
    main()
