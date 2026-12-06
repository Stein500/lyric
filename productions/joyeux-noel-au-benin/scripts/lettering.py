# -*- coding: utf-8 -*-
"""Letting chaotique v7.6 §7 — Permanent Marker, chaos déterministe piloté par énergie RMS.
- Cache indexé par (caractère, taille)
- Rotation sans expand=True (canvas paddé, pas d'expansion)
- Tracking de sécurité, mesure largeur caractère par caractère
- Garde-fous collision + largeur (auto-réduction 66→46)
- Encre adaptative par luminance mesurée APRÈS position exacte
"""
import math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FONT_PATH = "productions/joyeux-noel-au-benin/fonts/PermanentMarker-Regular.ttf"
TITLE_FONT = "productions/joyeux-noel-au-benin/fonts/Caveat.ttf"
SIZES = [66, 60, 54, 48, 46]
MAX_W = 740

CREME = (255, 248, 220)
NOIRE = (22, 22, 22)
DOREE = (212, 162, 76)
CONTOUR_DARK = (25, 22, 18)
CONTOUR_LIGHT = (255, 252, 240)

_glyph_cache = {}

def get_font(size):
    return ImageFont.truetype(FONT_PATH, size)

def glyph_image(char, size, ink, contour, rot_deg, scale):
    """Rend un glyphe chaotique. Cache par (char,size,ink,contour,rot,scale arrondis)."""
    key = (char, size, ink, contour, round(rot_deg,1), round(scale,3))
    if key in _glyph_cache:
        return _glyph_cache[key]
    font = get_font(size)
    # Canvas paddé pour rotation sans expand
    pad = int(size * 0.6)
    # Mesure bbox du glyphe
    dummy = Image.new("RGBA", (10,10), (0,0,0,0))
    dd = ImageDraw.Draw(dummy)
    try:
        bbox = dd.textbbox((0,0), char, font=font)
        gw, gh = bbox[2]-bbox[0], bbox[3]-bbox[1]
        ox, oy = -bbox[0], -bbox[1]
    except Exception:
        gw, gh = size, size
        ox, oy = 0, 0
    # Canvas assez grand pour glyph + pad
    cw = gw + pad*2 + 20
    ch = gh + pad*2 + 20
    img = Image.new("RGBA", (cw, ch), (0,0,0,0))
    d = ImageDraw.Draw(img)
    x = pad + 10 + ox
    y = pad + 10 + oy
    # Contour (halo) via stroke
    d.text((x, y), char, font=font, fill=ink, stroke_width=2, stroke_fill=contour)
    # Échelle autour du centre
    if abs(scale - 1.0) > 0.001:
        img = img.resize((max(1,int(cw*scale)), max(1,int(ch*scale))), Image.LANCZOS)
    # Rotation SANS expand (piège connu v7.6)
    if abs(rot_deg) > 0.05:
        img = img.rotate(rot_deg, resample=Image.BICUBIC, expand=False)
    _glyph_cache[key] = img
    return img

def layout_verse(text, size, E, seed, tracking=5):
    """Calcule layout déterministe : positions, rots, scales, offsets, largeur totale.
    dx contraint pour garantir 0 collision (clamp sur différence voisine).
    Retourne (items, total_w) où items = [(char, x, y, rot, scale, dx, dy, w, h)]"""
    rng = random.Random(seed)
    rot_amp = 3 + 4*E
    scale_amp = 0.03 + 0.03*E
    off_amp = 2 + 3*E
    font = get_font(size)
    dummy = Image.new("RGBA", (10,10), (0,0,0,0))
    dd = ImageDraw.Draw(dummy)
    # tracking paramétrable (5 par défaut, 2 en repli pour vers très longs)
    max_diff = tracking - 1  # différence dx max entre voisins pour éviter recouvrement (boîtes adv)
    items = []
    x = 0
    prev_dx = 0
    prev_is_space = True
    for ch in text:
        if ch == " ":
            w = dd.textlength(" ", font=font) + tracking
            items.append((" ", x, 0, 0, 1.0, 0, 0, w, size))
            x += w
            prev_is_space = True
            continue
        rot = rng.uniform(-rot_amp, rot_amp)
        sc = 1.0 + rng.uniform(-scale_amp, scale_amp)
        raw_dx = rng.uniform(-off_amp, off_amp)
        dy = rng.uniform(-off_amp, off_amp)
        adv = dd.textlength(ch, font=font)
        try:
            bb = dd.textbbox((0,0), ch, font=font)
            h = bb[3]-bb[1]
        except Exception:
            h = size
        w_occ = adv * 1.02 * sc  # marge réduite (rotation sans expand ne grandit pas la boîte)
        if prev_is_space:
            dx = raw_dx
        else:
            # Clamp pour garantir x+dx+w <= x_next+dx_next (avec tracking)
            # Condition : dx - prev_dx <= tracking - (w_occ - adv) - 1
            # On approxime (w_occ-adv) <= adv*0.08 (scale max 1.06 + marge 1.02)
            slack = tracking - adv*0.08 - 1
            slack = max(1.0, slack)
            dx = max(prev_dx - slack, min(prev_dx + slack, raw_dx))
        items.append((ch, x, 0, rot, sc, dx, dy, w_occ, h))
        x += adv + tracking
        prev_dx = dx
        prev_is_space = False
    total_w = x - tracking if items else 0
    return items, total_w

def check_collision(items):
    """Vérifie recouvrement de boîtes voisines (AABB). Retourne nb collisions."""
    coll = 0
    # Boîtes : [x+dx, y+dy, x+dx+w, y+dy+h] — y=0 pour tous, donc collision si x se recouvrent
    # Comme y est commun, on vérifie surtout x. Mais dy crée un léger décalage vertical.
    # On considère collision si intervalles x se recouvrent de >1px ET |dy1-dy2| < h*0.5
    for i in range(len(items)-1):
        c1, x1, _, _, _, dx1, dy1, w1, h1 = items[i]
        c2, x2, _, _, _, dx2, dy2, w2, h2 = items[i+1]
        if c1 == " " or c2 == " ":
            continue
        a1, b1 = x1+dx1, x1+dx1+w1
        a2, b2 = x2+dx2, x2+dx2+w2
        overlap = min(b1,b2) - max(a1,a2)
        if overlap > 1 and abs(dy1-dy2) < min(h1,h2)*0.6:
            coll += 1
    return coll

def fit_verse(text, E, seed):
    """Auto-ajustement 66→46 + réduction amplitude si collision. Retourne (size, items, total_w, coll, amp_factor)."""
    for size in SIZES:
        for amp_factor in [1.0, 0.8, 0.6, 0.4, 0.25]:
            E_eff = E * amp_factor
            items, total_w = layout_verse(text, size, E_eff, seed)
            coll = check_collision(items)
            if total_w <= MAX_W and coll == 0:
                return size, items, total_w, coll, amp_factor
    # Repli tracking réduit (vers très longs) : tracking 2px, clamp garantit toujours 0 collision
    for size in SIZES:
        for amp_factor in [1.0, 0.8, 0.6, 0.4, 0.25]:
            E_eff = E * amp_factor
            items, total_w = layout_verse(text, size, E_eff, seed, tracking=2)
            coll = check_collision(items)
            if total_w <= MAX_W and coll == 0:
                return size, items, total_w, coll, amp_factor
    # Fallback ultime : plus petite taille, amplitude minimale
    size = SIZES[-1]
    items, total_w = layout_verse(text, size, E*0.25, seed, tracking=2)
    coll = check_collision(items)
    return size, items, total_w, coll, 0.25

def measure_luminance(bg_img, items, total_w, block_x, block_y, wave_dx, wave_dy):
    """Mesure luminance moyenne sur zone exacte des glyphes (après position + onde).
    bg_img : fond 1080x1920 (PIL RGB). items : layout. block_x/y : origine du bloc.
    Retourne luminance 0-255 (Rec.709)."""
    import numpy as np
    arr = np.asarray(bg_img.convert("L"), dtype=np.float32)
    H, W = arr.shape
    # Zone : union des boîtes glyphes (échantillonnage)
    vals = []
    for (ch, x, y, rot, sc, dx, dy, w, h) in items:
        if ch == " ":
            continue
        cx = int(block_x + x + dx + wave_dx + w/2)
        cy = int(block_y + y + dy + wave_dy + h/2)
        # Échantillonne 5x5 autour du centre
        for ddx in (-4,0,4):
            for ddy in (-4,0,4):
                px, py = cx+ddx, cy+ddy
                if 0 <= px < W and 0 <= py < H:
                    vals.append(float(arr[py, px]))
    if not vals:
        return 128.0
    return sum(vals)/len(vals)

def choose_ink(lum):
    if lum < 92:
        return CREME, CONTOUR_DARK, "creme"
    elif lum > 150:
        return NOIRE, CONTOUR_LIGHT, "noire"
    else:
        return DOREE, CONTOUR_DARK, "doree"

def render_verse_layer(text, size, items, ink, contour, canvas_w=1080, canvas_h=1920,
                       block_x=170, block_y=900, wave_dx=0, wave_dy=0, alpha=255):
    """Rend le calque des paroles (RGBA 1080x1920) avec onde + alpha global."""
    layer = Image.new("RGBA", (canvas_w, canvas_h), (0,0,0,0))
    for (ch, x, y, rot, sc, dx, dy, w, h) in items:
        if ch == " ":
            continue
        g = glyph_image(ch, size, ink, contour, rot, sc)
        # Position : block + x + dx + wave, y centré verticalement sur block_y (baseline)
        # y est 0 pour tous ; on aligne sur block_y (haut du bloc) + décalage dy
        px = int(block_x + x + dx + wave_dx - (g.width - w)/2)
        py = int(block_y + y + dy + wave_dy - (g.height - h)/2)
        # Applique alpha global via canal A
        if alpha < 255:
            # Copie avec alpha réduit
            g2 = g.copy()
            a = g2.split()[3]
            a = a.point(lambda v: int(v*alpha/255))
            g2.putalpha(a)
            layer.alpha_composite(g2, (px, py))
        else:
            layer.alpha_composite(g, (px, py))
    return layer

def wave_offset(t, verse_start, verse_dur, E):
    """Ondulation verticale sinusoïdale lente + dérive horizontale douce. Smooth, sans saccade."""
    # Période ~2.2s, amplitude 5-8px selon E
    amp_y = 5 + 3*E
    amp_x = 3 + 2*E
    phase = 2*math.pi*(t-verse_start)/2.2
    dy = amp_y*math.sin(phase)
    dx = amp_x*math.sin(phase*0.5 + 1.0)
    return dx, dy

def fade_alpha(t, verse_start, verse_end, fade=0.30):
    """Apparition/disparition progressives. 0→1 en fade, 1→0 en fade. Jamais d'effacement brutal."""
    if t < verse_start:
        return 0
    if t >= verse_end:
        return 0
    a_in = min(1.0, max(0.0, (t-verse_start)/fade))
    a_out = min(1.0, max(0.0, (verse_end-t)/fade))
    return int(255*min(a_in, a_out))
