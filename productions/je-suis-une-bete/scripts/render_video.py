#!/usr/bin/env python3
"""
Moteur de rendu vidéo 1080x1920 @ 30fps (Clip complet + Teaser 1 + Teaser 2)
Style: Manga blanc/noir à contours forts + Battle Urbain Cyan/Or + Transitions ouverture pages de manga.
Calque paroles séparé, vagues lumineuses dédiées, badge Daïsky <-> WTBW, filet et clochette vectorielle sans bruitage.
"""
import argparse
import json
import math
import os
import re
import subprocess
import sys
import time
import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../.."))
PROD = os.path.join(ROOT, "productions/je-suis-une-bete")
FONTS_DIR = os.path.join(PROD, "fonts")
AUDIO_MASTER = os.path.join(ROOT, "Bête - Daïsky.mp3")
VERSES_JSON = os.path.join(PROD, "verses_map.json")
LIVRABLES_DIR = os.path.join(PROD, "livrables")
os.makedirs(LIVRABLES_DIR, exist_ok=True)

W, H = 1080, 1920
FPS = 30
AUDIO_DUR = 230.0
OUTRO_DUR = 5.0
CLIP_DUR = AUDIO_DUR + OUTRO_DUR  # 235.0s = 7050 frames

# Fenêtres de clochette vérifiées (respirations/silences mesurés par silencedetect, hors paroles)
BELL_WINDOWS = [
    (60.02, 60.63),
    (143.19, 143.62),
    (192.96, 193.61),
    (226.45, 230.00),
    (230.40, 234.60),  # dans la carte finale
]


def load_font(name, size):
    return ImageFont.truetype(os.path.join(FONTS_DIR, name), size)


def ease_out_cubic(u):
    u = max(0.0, min(1.0, u))
    return 1.0 - (1.0 - u) ** 3


def ease_in_out(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3.0 - 2.0 * u)


class SceneCache:
    """Prépare chaque scène en 1176x2106 (env. 108.9% de 1080x1920) ancrée haut pour mouvement fluide sans bord noir."""
    def __init__(self, verses):
        self.upscale_w = 1176
        self.upscale_h = 2106
        self.images = {}
        self.blurred = {}
        for v in verses:
            rel = v["image"]
            if rel in self.images:
                continue
            path = os.path.join(PROD, rel)
            if not os.path.isfile(path):
                raise FileNotFoundError(f"Image scène manquante: {path}")
            im = Image.open(path).convert("RGB")
            sw, sh = im.size
            scale = max(self.upscale_w / sw, self.upscale_h / sh)
            nw, nh = int(round(sw * scale)), int(round(sh * scale))
            im_r = im.resize((nw, nh), Image.Resampling.LANCZOS)
            # Recadrage ancré en haut pour ne jamais couper le sommet des visages
            left = max(0, (nw - self.upscale_w) // 2)
            cropped = im_r.crop((left, 0, left + self.upscale_w, self.upscale_h))
            self.images[rel] = np.asarray(cropped, dtype=np.uint8)

            # Version floutée autorisée uniquement pour cartes d'intro/outro (aucune parole affichée), en 1176x2106 pour mouvement continu anti-gel
            im_card = cropped.filter(ImageFilter.GaussianBlur(radius=20))
            arr_card = (np.asarray(im_card, dtype=np.float32) * 0.45).astype(np.uint8)
            self.blurred[rel] = arr_card

    def get_moved_blurred(self, rel, u):
        src = self.blurred[rel]
        max_dx = self.upscale_w - W  # 96
        max_dy = self.upscale_h - H  # 186
        eu = ease_in_out(u)
        dx = int(round(max_dx * (0.10 + 0.80 * eu)))
        dy = int(round(max_dy * (0.05 + 0.35 * eu)))
        return src[dy:dy + H, dx:dx + W]

    def get_moved_frame(self, rel, scene_idx, local_u):
        """4 trajectoires douces alternées (~5.5% amplitude max), sans secousse ni bord noir, têtes toujours dégagées."""
        src = self.images[rel]
        max_dx = self.upscale_w - W  # 96 px
        max_dy = self.upscale_h - H  # 186 px
        # Amplitude prudente sur Y pour garder le visage sous y < 560..700 et >= 144
        traj = scene_idx % 4
        u = ease_in_out(local_u)
        if traj == 0:
            dx = int(round(max_dx * (0.20 + 0.60 * u)))
            dy = int(round(max_dy * (0.05 + 0.18 * u)))
        elif traj == 1:
            dx = int(round(max_dx * (0.80 - 0.60 * u)))
            dy = int(round(max_dy * (0.08 + 0.16 * u)))
        elif traj == 2:
            dx = int(round(max_dx * (0.15 + 0.70 * u)))
            dy = int(round(max_dy * (0.14 - 0.08 * math.sin(u * math.pi))))
        else:
            dx = int(round(max_dx * (0.50 + 0.30 * math.sin(u * math.pi))))
            dy = int(round(max_dy * (0.22 - 0.16 * u)))
        dx = max(0, min(max_dx, dx))
        dy = max(0, min(max_dy, dy))
        return src[dy:dy + H, dx:dx + W]


def apply_manga_page_turn(frame_old, frame_new, p, direction=1):
    """
    Transition ouverture/tourné de page de manga sur le calque fond UNIQUEMENT.
    p in [0, 1]. Balayage diagonal net avec pli papier blanc/or et ombre portée douce.
    """
    p = ease_in_out(p)
    # Coordonnée horizontale normalisée avec légère inclinaison de page de manga (0.12 * y/H)
    yy = np.linspace(0.0, 0.12, H, dtype=np.float32)[:, None]
    xx = np.linspace(0.0, 1.0, W, dtype=np.float32)[None, :]
    if direction >= 0:
        seam = 1.15 - p * 1.30 + (yy - 0.06)
        dist = xx - seam  # > 0 => nouvelle page révélée à droite du pli
    else:
        seam = -0.15 + p * 1.30 - (yy - 0.06)
        dist = seam - xx  # > 0 => nouvelle page révélée à gauche du pli

    out = frame_old.astype(np.float32)
    new_f = frame_new.astype(np.float32)

    # Masque net de page tournée (antialiased 6 px ~ 0.0055)
    mask_new = np.clip((dist + 0.003) / 0.006, 0.0, 1.0)[:, :, None]
    # Ombre portée de la page qui se soulève sur l'ancienne page (juste avant le pli)
    shadow = np.exp(-np.clip((-dist) / 0.032, 0.0, 10.0) ** 1.4) * (dist <= 0) * 0.55
    # Reflet brillant papier/encre le long du pli (0..0.014)
    fold_glow = np.exp(-((dist - 0.004) / 0.006) ** 2) * 0.85

    blended = out * (1.0 - mask_new) * (1.0 - shadow[:, :, None]) + new_f * mask_new
    # Trait lumineux papier + pointe or/cyan sur le pli
    fold_rgb = np.array([245.0, 250.0, 255.0], dtype=np.float32)[None, None, :]
    blended = np.clip(blended + fold_glow[:, :, None] * fold_rgb, 0, 255)
    return blended.astype(np.uint8)


class LyricAtlas:
    """Pré-rend les sprites typographiques (avec contour épais manga) pour un rendu ultra-rapide et net."""
    def __init__(self, verses):
        self.f_active_couplet = load_font("poppins-latin-800-normal.ttf", 52)
        self.f_active_refrain = load_font("montserrat-latin-900-normal.ttf", 60)
        self.f_next = load_font("poppins-latin-600-normal.ttf", 36)
        self.f_badge = load_font("oswald-latin-700-normal.ttf", 32)
        self.f_card_title = load_font("montserrat-latin-900-normal.ttf", 72)
        self.f_card_artist = load_font("montserrat-latin-800-normal.ttf", 48)
        self.f_card_wtbw = load_font("oswald-latin-700-normal.ttf", 44)
        self.f_sticker = load_font("poppins-latin-700-normal.ttf", 26)
        self.dummy = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
        self.verses = verses
        self.word_layouts = {}
        for v in verses:
            self.word_layouts[v["i"]] = self._compute_layout(v)

    def _fit_font_lines(self, text, base_font, max_w=720):
        # Vérifier la largeur <= 720 px (< 740 px) ; sinon passer sur 2 lignes équilibrées
        bbox = self.dummy.textbbox((0, 0), text, font=base_font, stroke_width=7)
        if (bbox[2] - bbox[0]) <= max_w:
            return [text]
        words = text.split(" ")
        best = None
        for k in range(1, len(words)):
            l1 = " ".join(words[:k])
            l2 = " ".join(words[k:])
            w1 = self.dummy.textbbox((0, 0), l1, font=base_font, stroke_width=7)[2]
            w2 = self.dummy.textbbox((0, 0), l2, font=base_font, stroke_width=7)[2]
            score = max(w1, w2)
            if best is None or score < best[0]:
                best = (score, [l1, l2])
        return best[1] if best else [text]

    def _compute_layout(self, v):
        is_ref = "Refrain" in v["section"]
        font = self.f_active_refrain if is_ref else self.f_active_couplet
        lines = self._fit_font_lines(v["texte_affiche"], font, max_w=720)
        next_lines = self._fit_font_lines(v["texte_affiche"], self.f_next, max_w=680)
        return {
            "font": font,
            "lines": lines,
            "next_lines": next_lines,
            "is_refrain": is_ref,
        }


def draw_text_stroke(draw, xy, text, font, fill, stroke_fill=(6, 7, 11, 255), stroke_w=7, anchor="mm"):
    x, y = xy
    # Ombre portée nette (sans plaque ni flou sur parole)
    draw.text((x, y + 4), text, font=font, fill=(0, 0, 0, fill[3]), stroke_width=stroke_w + 1, stroke_fill=(0, 0, 0, fill[3]), anchor=anchor)
    draw.text((x, y), text, font=font, fill=fill, stroke_width=stroke_w, stroke_fill=stroke_fill, anchor=anchor)


def draw_lyric_verse(draw, v, layout, cy, cx, alpha, anim_mode, progress_u, t_sec):
    """Dessine un vers actif dans la bande sûre y=620..1340, largeur <= 740 px, sans plaque ni voile."""
    if alpha <= 0.02:
        return
    a_int = int(max(0, min(255, round(alpha * 255))))
    font = layout["font"]
    lines = layout["lines"]
    is_ref = layout["is_refrain"]
    line_h = 68 if is_ref else 60
    total_h = (len(lines) - 1) * line_h
    start_y = cy - total_h / 2.0

    # Animation d'ondulation douce ou pulsation rythmique sans déformer les glyphes
    y_wave = 0.0
    x_wave = 0.0
    if anim_mode == "intro_ondulation_douce":
        x_wave = math.sin(t_sec * 2.2) * 8.0
        y_wave = math.cos(t_sec * 1.8) * 3.0
    elif anim_mode in ("refrain_pulsation_cyan_or", "refrain_vague_lumineuse"):
        # légère pulsation verticale sur attaque du vers
        attack = math.exp(-max(0.0, progress_u) * 5.5)
        y_wave = -5.0 * attack + math.sin(t_sec * 3.6) * 2.5
    elif anim_mode == "preref_montee_halo_or":
        y_wave = (1.0 - ease_out_cubic(min(1.0, progress_u * 4.5))) * 14.0
    elif anim_mode == "pont_respiration_calme":
        y_wave = math.sin(t_sec * 1.4) * 3.5

    # Mise en valeur mot actif (provisoire par répartition uniforme dans le vers)
    all_words = []
    for li, ln in enumerate(lines):
        ws = ln.split(" ")
        for wi, w in enumerate(ws):
            all_words.append((li, wi, w))
    n_words = max(1, len(all_words))
    active_word_f = progress_u * n_words

    # Couleurs selon section (jamais de plaque ni voile)
    if is_ref:
        base_col = (255, 255, 255, a_int)
        hi_col = (0, 232, 255, a_int) if (v["i"] % 2 == 1) else (255, 212, 92, a_int)
    elif "Pré-Refrain" in v["section"]:
        base_col = (248, 248, 252, a_int)
        hi_col = (255, 206, 90, a_int)
    elif "Pont" in v["section"]:
        base_col = (255, 244, 218, a_int)
        hi_col = (255, 214, 128, a_int)
    else:
        base_col = (255, 255, 255, a_int)
        hi_col = (0, 229, 255, a_int)

    word_global_idx = 0
    for li, ln in enumerate(lines):
        ly = start_y + li * line_h + y_wave
        lx_center = cx + x_wave
        words = ln.split(" ")
        # Mesurer largeurs des mots avec espaces pour centrage parfait <= 720 px
        word_boxes = []
        space_w = draw.textlength(" ", font=font)
        total_w = 0.0
        for wi, w in enumerate(words):
            ww = draw.textlength(w, font=font)
            word_boxes.append((w, ww))
            total_w += ww + (space_w if wi < len(words) - 1 else 0.0)

        cur_x = lx_center - total_w / 2.0
        # Aligner tous les mots sur la même ligne de base (anchor="ms") pour éviter tout saut vertical entre ascendantes/descendantes
        baseline_y = ly + (18 if is_ref else 15)
        for wi, (w, ww) in enumerate(word_boxes):
            is_passed = (word_global_idx + 0.15) <= active_word_f
            is_cur = (word_global_idx <= active_word_f < word_global_idx + 1.0)
            col = hi_col if (is_cur or is_passed) else base_col
            dy_word = -3.0 if is_cur else 0.0
            draw_text_stroke(
                draw,
                (cur_x + ww / 2.0, baseline_y + dy_word),
                w,
                font,
                col,
                stroke_fill=(6, 7, 11, a_int),
                stroke_w=8 if is_ref else 7,
                anchor="ms",
            )
            cur_x += ww + space_w
            word_global_idx += 1

    # Soulignement animé discret pour couplets/refrains (sous la ligne, jamais sur le texte)
    if anim_mode in ("couplet_soulignement_cyan", "refrain_pulsation_cyan_or", "refrain_vague_lumineuse"):
        bar_y = int(start_y + total_h + (line_h * 0.62) + y_wave)
        bar_w = int(min(540, max(220, len(v["texte_affiche"]) * 18)))
        x0 = int(cx - bar_w / 2)
        prog_w = int(bar_w * max(0.05, min(1.0, progress_u)))
        draw.line([(x0, bar_y), (x0 + bar_w, bar_y)], fill=(255, 255, 255, int(a_int * 0.25)), width=4)
        bar_col = (255, 212, 92, int(a_int * 0.90)) if is_ref else (0, 229, 255, int(a_int * 0.90))
        draw.line([(x0, bar_y), (x0 + prog_w, bar_y)], fill=bar_col, width=5)


def draw_waves_and_sparks(draw, t_sec, intensity, palette_mode="cyan_gold"):
    """Vagues lumineuses & étincelles dans une bande dédiée y=1365..1440 (hors visage et hors paroles)."""
    base_y = 1402
    x_min, x_max = 170, 900
    pts1, pts2 = [], []
    amp1 = 10.0 + 18.0 * intensity
    amp2 = 7.0 + 13.0 * intensity
    for x in range(x_min, x_max + 1, 14):
        nx = (x - x_min) / (x_max - x_min)
        env = math.sin(nx * math.pi) ** 0.8
        y1 = base_y + env * amp1 * math.sin(nx * 11.0 - t_sec * 5.2)
        y2 = base_y + env * amp2 * math.cos(nx * 15.0 + t_sec * 4.1)
        pts1.append((x, y1))
        pts2.append((x, y2))

    if palette_mode == "gold":
        c1 = (255, 212, 92, int(185 + 65 * intensity))
        c2 = (0, 229, 255, int(130 + 60 * intensity))
    else:
        c1 = (0, 229, 255, int(185 + 65 * intensity))
        c2 = (255, 212, 92, int(145 + 65 * intensity))

    draw.line(pts1, fill=c1, width=4)
    draw.line(pts2, fill=c2, width=3)

    # Étincelles déterministes dans la bande dédiée et marges latérales basses (hors x>=910 et hors paroles)
    n_sparks = int(8 + 10 * intensity)
    for k in range(n_sparks):
        phase = (t_sec * (0.65 + 0.17 * (k % 4)) + k * 0.37) % 1.0
        sx = int(190 + ((k * 137) % 690) + 18 * math.sin(t_sec * 2.1 + k))
        sy = int(1445 - phase * 82)
        r = 2 + (k % 3)
        al = int(math.sin(phase * math.pi) * (150 + 95 * intensity))
        col = (255, 218, 108, al) if k % 2 == 0 else (0, 232, 255, al)
        draw.ellipse([(sx - r, sy - r), (sx + r, sy + r)], fill=col)


def draw_badge_artist_wtbw(draw, t_sec, font_badge):
    """Alterne Daïsky <-> WTBW en haut (y=158 >= 144), 2,4s par mot, fondu croisé 0,4s, opacité <= 0,72."""
    cycle = 4.8
    m = t_sec % cycle
    # 0..2.0: Daïsky | 2.0..2.4: fondu Daïsky -> WTBW | 2.4..4.4: WTBW | 4.4..4.8: fondu WTBW -> Daïsky
    if m < 2.0:
        a1, a2 = 1.0, 0.0
    elif m < 2.4:
        u = (m - 2.0) / 0.4
        a1, a2 = 1.0 - u, u
    elif m < 4.4:
        a1, a2 = 0.0, 1.0
    else:
        u = (m - 4.4) / 0.4
        a1, a2 = u, 1.0 - u

    max_op = 0.70  # strictement <= 0.72
    cx, cy = 540, 162
    if a1 > 0.02:
        al = int(round(255 * max_op * a1))
        draw_text_stroke(draw, (cx, cy), "Daïsky", font_badge, (255, 218, 112, al), stroke_fill=(6, 7, 11, al), stroke_w=4)
    if a2 > 0.02:
        al = int(round(255 * max_op * a2))
        draw_text_stroke(draw, (cx, cy), "WTBW", font_badge, (0, 229, 255, al), stroke_fill=(6, 7, 11, al), stroke_w=4)


def draw_progress_filet(draw, prog_u):
    """Filet de progression x=170..900, y=1556 (<=1574 et <910 TikTok)."""
    u = max(0.0, min(1.0, prog_u))
    x0, x1, y = 170, 900, 1556
    draw.line([(x0, y), (x1, y)], fill=(255, 255, 255, 55), width=4)
    cur_x = int(round(x0 + (x1 - x0) * u))
    if cur_x > x0:
        draw.line([(x0, y), (cur_x, y)], fill=(0, 229, 255, 220), width=5)
        draw.ellipse([(cur_x - 6, y - 6), (cur_x + 6, y + 6)], fill=(255, 212, 92, 245))


def draw_vector_bell(draw, t_sec, window_start, window_end):
    """Clochette vectorielle soignée sans bruitage, uniquement dans une respiration vérifiée ou outro."""
    dur = window_end - window_start
    u = (t_sec - window_start) / max(0.05, dur)
    alpha = math.sin(max(0.0, min(1.0, u)) * math.pi) ** 0.55
    al = int(round(245 * alpha))
    if al < 10:
        return
    cx, cy = 212, 1492
    swing = math.sin(t_sec * 16.0) * 7.5 * alpha
    # Corps vectoriel clochette avec contour net sombre pour lisibilité sur tout fond
    pts = [
        (cx - 22 + swing * 0.3, cy + 16),
        (cx - 16 + swing * 0.6, cy - 8),
        (cx + swing, cy - 22),
        (cx + 16 + swing * 0.6, cy - 8),
        (cx + 22 + swing * 0.3, cy + 16),
    ]
    draw.polygon(pts, fill=(255, 212, 92, al), outline=(6, 7, 11, al), width=4)
    draw.arc([(cx - 19 + swing * 0.4, cy - 25), (cx + 19 + swing * 0.4, cy + 2)], 180, 360, fill=(255, 238, 175, al), width=4)
    draw.line([(cx - 26, cy + 16), (cx + 26, cy + 16)], fill=(6, 7, 11, al), width=8)
    draw.line([(cx - 25, cy + 16), (cx + 25, cy + 16)], fill=(255, 232, 145, al), width=4)
    draw.ellipse([(cx - 6 - swing * 0.4, cy + 17), (cx + 6 - swing * 0.4, cy + 29)], fill=(0, 229, 255, al), outline=(6, 7, 11, al), width=3)
    # Arcs visuels muets
    draw.arc([(cx - 38, cy - 28), (cx - 16, cy + 6)], 130, 230, fill=(0, 229, 255, int(al * 0.90)), width=4)
    draw.arc([(cx + 16, cy - 28), (cx + 38, cy + 6)], 310, 50, fill=(0, 229, 255, int(al * 0.90)), width=4)


def draw_stickers(draw, t_sec, base_y, font_sticker, alpha_scale=1.0):
    stickers = [
        ("LIKE LA VIDÉO", (0, 229, 255)),
        ("CLIQUE SUR + POUR T'ABONNER", (255, 212, 92)),
        ("COMMENTE SI TU AIMES !", (255, 255, 255)),
    ]
    for idx, (label, col) in enumerate(stickers):
        sy = int(base_y + idx * 62 + math.sin(t_sec * 2.8 + idx * 1.1) * 6.0)
        al = int(round(235 * alpha_scale))
        tw = draw.textlength(label, font=font_sticker)
        pw = int(tw + 52)
        x0 = 510 - pw // 2  # centré légèrement gauche pour rester loin de x>=910
        x1 = x0 + pw
        draw.rounded_rectangle([(x0, sy - 22), (x1, sy + 22)], radius=22,
                               fill=(12, 16, 24, int(195 * alpha_scale)),
                               outline=(col[0], col[1], col[2], al), width=3)
        draw.text((510, sy), label, font=font_sticker, fill=(col[0], col[1], col[2], al), anchor="mm")


def draw_intro_card(base_blurred, t_sec, atlas):
    img = Image.fromarray(base_blurred)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(ov)

    # Accueil en 2 temps rapides dans 2.18s : SALUT · WTBW (0..1.10) -> BIENVENUE SUR WTBW (1.10..2.18)
    fade_out = 1.0 if t_sec < 1.85 else max(0.0, (2.18 - t_sec) / 0.33)
    al = int(round(255 * fade_out))

    if t_sec < 1.10:
        welcome = "SALUT · WTBW"
    else:
        welcome = "BIENVENUE SUR WTBW"

    draw_text_stroke(draw, (540, 420), welcome, atlas.f_card_wtbw, (0, 229, 255, al), stroke_w=5)
    draw.line([(310, 468), (770, 468)], fill=(255, 212, 92, int(al * 0.85)), width=4)

    draw_text_stroke(draw, (540, 620), "Daïsky", atlas.f_card_artist, (255, 212, 92, al), stroke_w=7)
    draw_text_stroke(draw, (540, 745), "Je suis une bête", atlas.f_card_title, (255, 255, 255, al), stroke_w=10)

    draw_waves_and_sparks(draw, t_sec, 0.75, "cyan_gold")
    draw_stickers(draw, t_sec, 1080, atlas.f_sticker, alpha_scale=fade_out)

    img.paste(ov, (0, 0), ov)
    return np.asarray(img, dtype=np.uint8)


def draw_outro_card(base_blurred, t_sec, atlas):
    img = Image.fromarray(base_blurred)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(ov)

    local_t = t_sec - AUDIO_DUR
    fade_in = min(1.0, local_t / 0.45)
    al = int(round(255 * fade_in))

    draw_text_stroke(draw, (540, 420), "MERCI · WTBW", atlas.f_card_wtbw, (255, 212, 92, al), stroke_w=6)
    draw.line([(300, 468), (780, 468)], fill=(0, 229, 255, int(al * 0.85)), width=4)

    draw_text_stroke(draw, (540, 620), "Daïsky", atlas.f_card_artist, (0, 229, 255, al), stroke_w=7)
    draw_text_stroke(draw, (540, 745), "Je suis une bête", atlas.f_card_title, (255, 255, 255, al), stroke_w=10)

    draw_waves_and_sparks(draw, t_sec, 0.85, "gold")
    draw_stickers(draw, t_sec, 1080, atlas.f_sticker, alpha_scale=fade_in)
    draw_vector_bell(draw, t_sec, 230.40, 234.60)

    img.paste(ov, (0, 0), ov)
    return np.asarray(img, dtype=np.uint8)


def build_scene_timeline(verses, t_start=0.0, t_end=AUDIO_DUR, custom_scenes=None):
    """Construit la liste des segments de scènes [(t0, t1, rel_img, scene_idx)]."""
    if custom_scenes is not None:
        return custom_scenes
    segs = []
    cur_img = None
    cur_t0 = 0.0
    cur_sidx = 0
    for v in verses:
        if v["image"] != cur_img:
            if cur_img is not None:
                segs.append((cur_t0, v["debut_source"], cur_img, cur_sidx))
            cur_img = v["image"]
            cur_t0 = 0.0 if len(segs) == 0 else v["debut_source"]
            cur_sidx = v["scene_index"]
    if cur_img is not None:
        segs.append((cur_t0, AUDIO_DUR, cur_img, cur_sidx))
    return segs


def find_scene_at(segs, t):
    for idx, (t0, t1, img, sidx) in enumerate(segs):
        if t < t1 or idx == len(segs) - 1:
            return idx, t0, t1, img, sidx
    return 0, segs[0][0], segs[0][1], segs[0][2], segs[0][3]


def render_sequence(mode, out_mp4):
    with open(VERSES_JSON, "r", encoding="utf-8") as f:
        contract = json.load(f)
    verses = contract["verses"]
    cache = SceneCache(verses)
    atlas = LyricAtlas(verses)

    if mode == "clip":
        t0_global, t1_global = 0.0, CLIP_DUR
        n_frames = int(round(CLIP_DUR * FPS))  # 7050
        segs = build_scene_timeline(verses)
        wave_mode = "auto"
    elif mode == "teaser1":
        # Refrain 1 : [69.01, 84.01], 15.00s = 450 frames — Concept : Nuit Électrique & Impact Manga
        t0_global, t1_global = 69.01, 84.01
        n_frames = 450
        segs = [
            (69.01, 72.70, "fonds/scene_08.png", 8),
            (72.70, 76.38, "fonds/scene_09.png", 9),
            (76.38, 80.51, "fonds/scene_10.png", 10),
            (80.51, 84.01, "fonds/scene_08.png", 8),
        ]
        wave_mode = "cyan_gold"
    elif mode == "teaser2":
        # Refrain Final : [201.86, 216.86], 15.00s = 450 frames — Concept : Embrasement Or & Aube Triomphale
        t0_global, t1_global = 201.86, 216.86
        n_frames = 450
        segs = [
            (201.86, 205.45, "fonds/scene_21.png", 21),
            (205.45, 209.28, "fonds/scene_22.png", 22),
            (209.28, 213.25, "fonds/scene_23.png", 23),
            (213.25, 216.86, "fonds/scene_24.png", 24),
        ]
        wave_mode = "gold"
    else:
        raise ValueError(f"Mode inconnu: {mode}")

    ff = imageio_ffmpeg.get_ffmpeg_exe()
    tmp_audio = out_mp4 + ".aac.m4a"
    # Préparation piste audio exacte (maître sans altérer son contenu musical)
    if mode == "clip":
        # Audio maître + silence 5.00s pour l'outro, AAC 256k / 48kHz, durée exacte CLIP_DUR
        subprocess.run([
            ff, "-y", "-i", AUDIO_MASTER,
            "-f", "lavfi", "-t", f"{OUTRO_DUR + 0.5:.3f}", "-i", "anullsrc=channel_layout=stereo:sample_rate=48000",
            "-filter_complex", f"[0:a]aresample=48000[a0];[a0][1:a]concat=n=2:v=0:a=1,atrim=0:{CLIP_DUR:.3f}[outa]",
            "-map", "[outa]", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2", tmp_audio
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    else:
        # Extrait exact 15.000s avec micro-fondu 0.08s anti-clic et pad exact à 15.05s avant trim
        af = "aresample=48000,afade=t=in:st=0:d=0.08,afade=t=out:st=14.92:d=0.08,apad=pad_dur=0.1,atrim=0:15.020"
        subprocess.run([
            ff, "-y", "-ss", f"{t0_global:.3f}", "-t", "15.020", "-i", AUDIO_MASTER,
            "-vn", "-af", af, "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2", tmp_audio
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    dur_target = CLIP_DUR if mode == "clip" else 15.000
    v_rate_args = ["-crf", "20", "-maxrate", "1380k", "-bufsize", "2760k"] if mode == "clip" else ["-crf", "19"]
    cmd = [
        ff, "-y",
        "-f", "rawvideo", "-vcodec", "rawvideo", "-pix_fmt", "rgb24",
        "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-i", tmp_audio,
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "libx264", "-preset", "medium", *v_rate_args,
        "-pix_fmt", "yuv420p",
        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
        "-c:a", "copy",
        "-t", f"{dur_target:.3f}",
        "-movflags", "+faststart",
        out_mp4,
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)

    trans_dur = 0.42  # 12-13 frames pour ouverture de page manga
    t_start_wall = time.time()

    for fi in range(n_frames):
        t_sec = t0_global + fi / float(FPS)

        # 1. CARTES INTRO / OUTRO (Clip complet uniquement, fond flouté en mouvement doux)
        if mode == "clip" and t_sec < 2.18:
            moved_blur = cache.get_moved_blurred("fonds/scene_01_ancre.png", t_sec / 2.18)
            rgb = draw_intro_card(moved_blur, t_sec, atlas)
            proc.stdin.write(rgb.tobytes())
            continue

        if mode == "clip" and t_sec >= AUDIO_DUR:
            moved_blur = cache.get_moved_blurred("fonds/scene_24.png", (t_sec - AUDIO_DUR) / OUTRO_DUR)
            rgb = draw_outro_card(moved_blur, t_sec, atlas)
            proc.stdin.write(rgb.tobytes())
            continue

        # 2. FOND SCÈNE + MOUVEMENT + TRANSITION PAGE DE MANGA (avant calque paroles)
        seg_i, st0, st1, simg, sidx = find_scene_at(segs, t_sec)
        local_u = (t_sec - st0) / max(0.2, st1 - st0)
        bg = cache.get_moved_frame(simg, sidx, local_u)

        if seg_i > 0 and (t_sec - st0) < trans_dur:
            pt0, pt1, pimg, psidx = segs[seg_i - 1]
            prev_bg = cache.get_moved_frame(pimg, psidx, 1.0)
            p_trans = (t_sec - st0) / trans_dur
            direction = 1 if (seg_i % 2 == 1) else -1
            bg = apply_manga_page_turn(prev_bg, bg, p_trans, direction=direction)

        # 3. CALQUE PAROLES DÉFILANTES + HABILLAGE WTBW + VAGUES DÉDIÉES
        canvas = Image.fromarray(bg)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        draw = ImageDraw.Draw(ov)

        # Trouver vers actif, précédent et suivant
        active_idx = None
        for idx, v in enumerate(verses):
            if v["debut_source"] <= t_sec < v["fin_estimee_provisoire"]:
                active_idx = idx
                break

        # Si entre deux vers ou après silence vérifié
        last_passed_idx = None
        for idx, v in enumerate(verses):
            if v["debut_source"] <= t_sec:
                last_passed_idx = idx
            else:
                break

        # Défilement vertical fluide sur bande sûre y=620..1340 (centré à y=1045 pour rester loin des visages)
        if active_idx is not None:
            av = verses[active_idx]
            alayout = atlas.word_layouts[av["i"]]
            dur_v = max(0.3, av["fin_estimee_provisoire"] - av["debut_source"])
            prog_u = (t_sec - av["debut_source"]) / dur_v
            enter_u = min(1.0, (t_sec - av["debut_source"]) / 0.22)
            slide_offset = (1.0 - ease_out_cubic(enter_u)) * 125.0

            # Vers précédent qui remonte légèrement (max -85 px, reste loin du menton) et s'efface en 0.18s sans chevauchement
            if active_idx > 0 and (t_sec - av["debut_source"]) < 0.18:
                pv = verses[active_idx - 1]
                if pv["texte_affiche"] != av["texte_affiche"]:
                    playout = atlas.word_layouts[pv["i"]]
                    p_u = (t_sec - av["debut_source"]) / 0.18
                    fade_prev = (1.0 - p_u) ** 1.4
                    prev_cy = 1045 - 85 * ease_out_cubic(p_u)
                    draw_lyric_verse(draw, pv, playout, prev_cy, 540, fade_prev * 0.65, pv["animation"], 1.0, t_sec)

            # Vers actif
            draw_lyric_verse(draw, av, alayout, 1045 + slide_offset, 540, min(1.0, 0.25 + enter_u * 0.9), av["animation"], prog_u, t_sec)

            # Aperçu du vers suivant (en-dessous, disparaît progressivement dès l'approche, zéro chevauchement)
            if active_idx + 1 < len(verses):
                nv = verses[active_idx + 1]
                if nv["texte_affiche"] != av["texte_affiche"]:
                    nlayout = atlas.word_layouts[nv["i"]]
                    next_alpha = 0.78 * min(1.0, enter_u)
                    next_cy = 1200 + slide_offset * 0.45
                    for li, ln in enumerate(nlayout["next_lines"]):
                        draw_text_stroke(
                            draw,
                            (540, next_cy + li * 42),
                            ln,
                            atlas.f_next,
                            (228, 244, 255, int(255 * next_alpha)),
                            stroke_fill=(6, 7, 11, int(255 * next_alpha)),
                            stroke_w=6,
                        )
        elif last_passed_idx is not None:
            # Petite pause / silence juste avant refrain ou fin : afficher éventuellement le vers suivant en attente si proche (<1.2s)
            nxt_idx = last_passed_idx + 1
            if nxt_idx < len(verses) and (verses[nxt_idx]["debut_source"] - t_sec) < 1.2:
                nv = verses[nxt_idx]
                nlayout = atlas.word_layouts[nv["i"]]
                for li, ln in enumerate(nlayout["next_lines"]):
                    draw_text_stroke(draw, (540, 1190 + li * 42), ln, atlas.f_next, (185, 222, 240, 140), stroke_fill=(6, 7, 11, 140), stroke_w=5)

        # Intensité d'onde selon section
        sec_cur = verses[active_idx]["section"] if active_idx is not None else ""
        is_ref_now = "Refrain" in sec_cur
        wave_int = 0.95 if is_ref_now else (0.72 if "Pré-Refrain" in sec_cur else 0.45)
        wmode = wave_mode if wave_mode != "auto" else ("gold" if "Final" in sec_cur else "cyan_gold")
        draw_waves_and_sparks(draw, t_sec, wave_int, wmode)

        # Badge artiste <-> WTBW en haut (y=162 >= 144)
        draw_badge_artist_wtbw(draw, t_sec, atlas.f_badge)

        # Filet de progression
        if mode == "clip":
            prog_clip = (t_sec - 2.18) / (AUDIO_DUR - 2.18)
        else:
            prog_clip = fi / float(n_frames - 1)
        draw_progress_filet(draw, prog_clip)

        # Clochette vectorielle sans bruitage uniquement dans respirations vérifiées
        for bw0, bw1 in BELL_WINDOWS:
            if bw0 <= t_sec <= bw1:
                draw_vector_bell(draw, t_sec, bw0, bw1)
                break

        # Petit repère teaser discret (hors zone TikTok)
        if mode in ("teaser1", "teaser2"):
            tag_lbl = "EXTRAIT · REFRAIN 1" if mode == "teaser1" else "EXTRAIT · REFRAIN FINAL"
            draw_text_stroke(draw, (295, 1495), tag_lbl, atlas.f_sticker, (255, 255, 255, 210), stroke_w=4)

        canvas.paste(ov, (0, 0), ov)
        proc.stdin.write(canvas.tobytes())

        if (fi + 1) % 300 == 0 or fi + 1 == n_frames:
            elapsed = time.time() - t_start_wall
            fps_real = (fi + 1) / max(0.01, elapsed)
            print(f"[{mode}] frame {fi + 1}/{n_frames} ({fps_real:.1f} fps)", flush=True)

    proc.stdin.close()
    stderr_out = proc.stderr.read().decode("utf-8", errors="replace")
    ret = proc.wait()
    if os.path.exists(tmp_audio):
        os.remove(tmp_audio)
    if ret != 0:
        raise RuntimeError(f"FFmpeg échoué ({ret}): {stderr_out[-1200:]}")
    print(f"[{mode}] Rendu terminé -> {out_mp4}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["clip", "teaser1", "teaser2", "all"], default="all")
    args = parser.parse_args()
    modes = ["clip", "teaser1", "teaser2"] if args.mode == "all" else [args.mode]
    names = {
        "clip": "Je_suis_une_bete_Daïsky_CLIP_9x16.mp4",
        "teaser1": "Je_suis_une_bete_Daïsky_TEASER1_Refrain_Nuit_15s.mp4",
        "teaser2": "Je_suis_une_bete_Daïsky_TEASER2_Refrain_Aube_15s.mp4",
    }
    for m in modes:
        render_sequence(m, os.path.join(LIVRABLES_DIR, names[m]))


if __name__ == "__main__":
    main()
