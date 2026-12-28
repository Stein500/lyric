#!/usr/bin/env python3
"""Moteur de rendu « I'm not afraid » — prompt universel v8.5.
Paroles defilantes animees, ecriture chaotique Caveat 700, halo solide,
encre adaptative (P10/P90), badge anime, progression circulaire ensō,
stickers CTA, signature teaser curviligne. Zones sures 5:8 1100x1760."""
import json
import math
import random
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

BASE = Path(__file__).resolve().parent
W, H = 1100, 1760  # clip 5:8
FPS = 30
FONT_PATH = str(BASE / "assets" / "fonts" / "Caveat-Variable.ttf")
SCALE_LADDER = [176, 160, 146, 132, 116, 100, 86, 74, 64, 56, 48]
BASE_SIZE = 132  # 66 * SIZE_GAIN 2.0
MAX_W = 740.0
LINE_W = 724.0
MAX_LINES = 5

INK_CANDIDATES = {
    "creme": (255, 243, 218),
    "noir": (10, 8, 13),
    "dore": (255, 197, 66),
}
HALO_CANDIDATES = {"sombre": (4, 4, 8), "clair": (255, 250, 229)}
# §7.2 : le halo est l'opposé de l'encre — seules ces paires sont candidates
PAIRS_INK_HALO = [("creme", "sombre"), ("noir", "clair"), ("dore", "sombre")]
TRANS_COLORS = {"sombre": (255, 197, 66), "clair": (229, 72, 53)}  # or / vermillon

MEDAILLE = (176, 230, 100)  # badge + ensō clip
MEDAILLE_R = 100

_glyph_cache = {}


def _font(size: int):
    f = ImageFont.truetype(FONT_PATH, size)
    try:
        f.set_variation_by_axes([700])
    except Exception:
        pass
    return f


def _chaos(seed: str) -> random.Random:
    return random.Random(seed)


def glyph_layer(char: str, size: int, seed: str) -> Image.Image:
    """Sprite d'un glyphe avec rotation/scale/decalage chaotiques deterministes.
    Cache indexe par (caractere, taille) — §7.1 piège du cache."""
    key = (char, size)
    if key in _glyph_cache:
        return _glyph_cache[key]
    rng = _chaos(seed + "|" + char)
    font = _font(size)
    bbox = font.getbbox(char)
    gw, gh = bbox[2] - bbox[0], bbox[3] - bbox[1]
    pad = max(12, size // 3)
    canvas = Image.new("RGBA", (gw + 2 * pad, gh + 2 * pad), (0, 0, 0, 0))
    d = ImageDraw.Draw(canvas)
    d.text((pad - bbox[0], pad - bbox[1]), char, font=font, fill=(255, 255, 255, 255))
    rot = rng.uniform(-8, 8) if char not in " " else 0.0
    scale = rng.uniform(0.94, 1.06)
    canvas = canvas.rotate(rot, expand=True, resample=Image.BICUBIC)
    nw, nh = canvas.size
    canvas = canvas.resize((max(1, int(nw * scale)), max(1, int(nh * scale))), Image.LANCZOS)
    offx = rng.uniform(-3, 3)
    offy = rng.uniform(-3, 3)
    out = Image.new("RGBA", (canvas.width + 8, canvas.height + 8), (0, 0, 0, 0))
    out.paste(canvas, (4 + int(offx), 4 + int(offy)), canvas)
    _glyph_cache[key] = out
    return out


def halo_solid(mask: Image.Image, radius: int) -> Image.Image:
    """Halo opaque et épais : dilatation + flou large + seuil dur (§7.3)."""
    m = mask.filter(ImageFilter.MaxFilter(15))
    m = m.filter(ImageFilter.GaussianBlur(radius=max(14, int(0.24 * radius))))
    return m.point(lambda v: 255 if v > 12 else 0)


def rel_lum(rgb) -> float:
    def chan(c):
        c = c / 255.0
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = rgb[0], rgb[1], rgb[2]
    return 0.2126 * chan(r) + 0.7152 * chan(g) + 0.0722 * chan(b)


def contraste(a, b) -> float:
    la, lb = rel_lum(a), rel_lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def percentile(vals, p):
    vals = sorted(vals)
    if not vals:
        return 0.0
    k = (len(vals) - 1) * p / 100.0
    f = math.floor(k)
    c = min(f + 1, len(vals) - 1)
    return vals[f] + (vals[c] - vals[f]) * (k - f)


def render_block(text, size, seed, bg=None, translate=None, quote=False,
                 paren=False):
    """Rend un bloc de paroles (+ halo + incre adaptative) en RGBA 1100x1760.
    Retourne (layer, info). Si bg fourni : decision d'encre sur P10/P90."""
    factor = 0.8 if paren else 1.0
    ssize = max(28, int(size * factor))
    font = _font(ssize)
    # 1) mise en page : coupure a 724 px, mesure des glyphes reels
    words = text.split(" ")
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if font.getlength(trial) <= LINE_W or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    # mesure largeur reelle : avance naturelle de la police entre glyphes
    # (les glyphes tournes peuvent depasser leur case, mais l'avance reste
    #  naturelle — jamais de trou au milieu d'un mot, §7.1)
    def real_width(line):
        return font.getlength(line)

    widths = [real_width(l) for l in lines]
    if len(lines) > MAX_LINES or max(widths) > MAX_W:
        return None
    # bbox du bloc
    line_h = int(ssize * 1.18)
    bw = int(max(widths)) + 40
    bh = line_h * len(lines) + 40
    layer = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    gy = 20
    for i, line in enumerate(lines):
        gx = 20.0
        for ch in line:
            adv = font.getlength(ch)
            g = glyph_layer(ch, ssize, seed + str(i))
            px = int(gx - g.width / 2)
            py = gy
            layer.paste(g, (px, py), g)
            gx += adv
        gy += line_h
    # masque de glyphes = canal alpha du layer (union des glyphes)
    mask = layer.split()[3].copy()
    # incre : mesure du fond sous les glyphes (P10/P25/P90)
    info = {"size": ssize, "lines": len(lines), "width": int(max(widths))}
    p10 = p25 = p90 = mean = None
    if bg is not None:
        sample = Image.new("RGBA", (bw, bh), (0, 0, 0, 255))
        bg_crop = bg.crop((0, 0, bw, bh)).convert("RGBA")
        lums = []
        if bg_crop.size == sample.size:
            arr_bg = bg_crop
            for y in range(0, bh, 4):
                for x in range(0, bw, 4):
                    if mask.getpixel((x, y)) > 100:
                        r, g, b, a = arr_bg.getpixel((x, y))
                        lums.append(rel_lum((r, g, b)))
        if lums:
            p10, p25, p90 = percentile(lums, 10), percentile(lums, 25), percentile(lums, 90)
            mean = sum(lums) / len(lums)
            best = None
            for ink_name, halo_name in PAIRS_INK_HALO:
                ink, halo = INK_CANDIDATES[ink_name], HALO_CANDIDATES[halo_name]
                s = []
                for p in (p10, p90):
                    bgc = (int((p * 255) ** (1 / 2.2)),) * 3
                    s.append(max(contraste(ink, bgc), contraste(halo, bgc)))
                scores = min(s)
                if best is None or scores > best[0]:
                    best = (scores, ink_name, halo_name, ink, halo)
            _, ink_name, halo_name, ink, halo = best
    # fond non mesuré (cartouches, badge teaser) : encre/halo par defaut
    if p10 is None:
        ink_name, halo_name = "noir", "clair"
        ink, halo = INK_CANDIDATES[ink_name], HALO_CANDIDATES[halo_name]
    info.update({
        "ink": ink_name, "halo": halo_name,
        "contraste_ink_halo": round(contraste(ink, halo), 2),
    })
    if p10 is not None:
        def sep(p):
            bgc = (int((p * 255) ** (1 / 2.2)),) * 3
            return round(max(contraste(ink, bgc), contraste(halo, bgc)), 2)
        info.update({
            "lum_mean": round(mean, 4), "lum_P10": round(p10, 4),
            "lum_P25": round(p25, 4), "lum_P90": round(p90, 4),
            "sep_P10": sep(p10), "sep_P90": sep(p90),
            "glyph_bg_P25": round(contraste(ink, (int((p25 * 255) ** (1 / 2.2)),) * 3), 2),
        })
    # halo solide + remplissage pose PAR-DESSUS (alpha-over) — toujours
    hmask = halo_solid(mask, ssize)
    halo_img = Image.new("RGBA", (bw, bh), halo + (255,))
    halo_img.putalpha(hmask)
    fill_img = Image.new("RGBA", (bw, bh), ink + (255,))
    fill_img.putalpha(mask)
    layer = Image.alpha_composite(halo_img, fill_img)
    if quote:
        # citation exterieure : penche simule (italique), gris en retrait
        layer = layer.transform(layer.size, Image.AFFINE, (1, 0.22, 0, 0, 1, 0),
                                resample=Image.BICUBIC)
        r_, g_, b_, a_ = layer.split()
        gray = Image.merge("RGBA", (Image.new("L", layer.size, 150),
                                    Image.new("L", layer.size, 150),
                                    Image.new("L", layer.size, 150), a_))
        layer = gray
    return layer, info


def render_translation(text, main_size, seed, bg=None):
    """Traduction : ~65% de la taille du vers, meme halo (§7.5)."""
    size = max(28, int(main_size * 0.65))
    r = render_block(text, size, seed, bg=bg)
    if r is None:
        return None, None
    return r


def fit_size(text, seed, bg=None, quote=False, paren=False):
    """Porte de mesure §7.0 : la plus grande taille de l'echelle qui tient."""
    for size in SCALE_LADDER:
        r = render_block(text, size, seed, bg=bg, quote=quote, paren=paren)
        if r is not None:
            return r
    return None, None


def draw_enso(draw, cx, cy, r, progress, color, width=10, reverse=False):
    """Cercle ensō trace d'un coup de pinceau ; progress 0->1."""
    if progress <= 0:
        return
    end = math.radians(90 - 360 * progress) if not reverse else math.radians(90 + 360 * progress)
    draw.arc([cx - r, cy - r, cx + r, cy + r], start=90 if not reverse else 90,
             end=math.degrees(end), fill=color, width=width)


def heart_dot(cx, cy, r, color, rms=0.0):
    """Cœur rouge battant sur le volume, en tête de tracé.
    Contour sombre pour le séparer des régions rouges du décor."""
    rr = r * (1.0 + 0.35 * rms)
    size = int(rr * 4)
    d = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    dd = ImageDraw.Draw(d)
    cx0, cy0 = rr * 2, rr * 2
    s = 1.3
    dd.ellipse([cx0 - rr * s, cy0 - rr * 0.7 * s, cx0 + rr * s, cy0 + rr * 0.7 * s],
               fill=(4, 4, 8, 255))
    dd.polygon([(cx0 - rr * 0.9 * s, cy0 - rr * 0.2 * s),
                (cx0 + rr * 0.9 * s, cy0 - rr * 0.2 * s),
                (cx0, cy0 + rr * 1.1 * s)], fill=(4, 4, 8, 255))
    dd.ellipse([cx0 - rr, cy0 - rr * 0.7, cx0 + rr, cy0 + rr * 0.7], fill=color)
    dd.polygon([(cx0 - rr * 0.9, cy0 - rr * 0.2), (cx0 + rr * 0.9, cy0 - rr * 0.2),
                (cx0, cy0 + rr * 1.1)], fill=color)
    return d


def draw_icon(kind, cx, cy, s, color):
    """Icones vectorielles CTA (cloche, coeur, commentaire, partage)."""
    d = Image.new("RGBA", (s * 2, s * 2), (0, 0, 0, 0))
    dd = ImageDraw.Draw(d)
    if kind == "bell":
        dd.arc([s * 0.3, s * 0.1, s * 1.7, s * 1.4], start=200, end=340, fill=color, width=max(3, s // 8))
        dd.line([s * 0.35, s * 1.2, s * 0.5, s * 1.7], fill=color, width=max(3, s // 8))
        dd.line([s * 1.65, s * 1.2, s * 1.5, s * 1.7], fill=color, width=max(3, s // 8))
        dd.ellipse([s * 0.85, s * 1.55, s * 1.15, s * 1.85], fill=color)
    elif kind == "heart":
        dd.polygon([(s, s * 1.7), (s * 0.25, s * 0.85), (s * 0.6, s * 0.2),
                    (s, s * 0.7), (s * 1.4, s * 0.2), (s * 1.75, s * 0.85)], fill=color)
    elif kind == "comment":
        dd.rounded_rectangle([s * 0.15, s * 0.2, s * 1.85, s * 1.5], radius=s // 4,
                             outline=color, width=max(3, s // 8))
        dd.polygon([(s * 0.4, s * 1.35), (s * 0.75, s * 1.35), (s * 0.3, s * 1.95)], fill=color)
    elif kind == "share":
        dd.line([s * 0.3, s * 1.6, s * 1.7, s * 0.4], fill=color, width=max(3, s // 8))
        dd.polygon([(s * 1.35, s * 0.2), (s * 1.85, s * 0.85), (s * 0.85, s * 0.85)], fill=color)
        dd.polygon([(s * 0.25, s * 1.4), (s * 0.75, s * 1.4), (s * 0.25, s * 1.9)], fill=color)
    return d


def cta_sticker(text, icon, seed):
    """Sticker CTA : rectangle arrondi + icone + texte Caveat, halo sombre."""
    f = _font(54)
    tw = int(f.getlength(text))
    iw = 76
    box_w, box_h = tw + iw + 64, 108
    layer = Image.new("RGBA", (box_w + 24, box_h + 24), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle([12, 12, 12 + box_w, 12 + box_h], radius=28,
                        fill=(16, 12, 20, 215), outline=(255, 197, 66, 200), width=3)
    icon_img = draw_icon(icon, 12 + 40, 12 + box_h // 2, 30, (255, 197, 66, 255))
    layer.paste(icon_img, (12 + 18, 12 + box_h // 2 - icon_img.height // 2), icon_img)
    d.text((12 + 96, 12 + box_h // 2 - 34), text, font=f, fill=(255, 243, 218, 255))
    return layer


def load_map():
    return json.load(open(BASE / "verses_map.json"))


def scene_bounds(map_data):
    """Bornes horaires par scene."""
    bounds = {}
    for v in map_data["verses"]:
        s = v["scene"]
        if s not in bounds:
            bounds[s] = [v["t_start"], v["t_end"]]
        else:
            bounds[s][0] = min(bounds[s][0], v["t_start"])
            bounds[s][1] = max(bounds[s][1], v["t_end"])
    return bounds
