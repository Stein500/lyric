#!/usr/bin/env python3
"""Moteur de rendu v8.5 pour « Testostérone ».

- Scènes natives 5:8 normalisées 1375x2200 → clip 1100x1760, zoom ≤ 4 %, dérive bornée.
- Paroles Caveat 700 (wght=700), écriture chaotique bornée, ×2, halo solide, encre P10/P90.
- Médaille ensō progressive + badge animé (même peintre, WTBW ↔ TESTOSTÉRONE).
- Pops / clochette en créneau A strictement hors bande paroles (audit par frame).
- Aucun crédit technique : filtre au rendu sur texte_affiche == null / masque.
"""
import os, json, math, random, hashlib, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
PROD = os.path.join(ROOT, 'productions', 'testosterone-daisky')
SCN = os.path.join(PROD, 'scenes')
CACHE = '/tmp/testo_render'
FONT_PATH = os.path.join(ROOT, '.work', 'fonts', 'Caveat.ttf')
W, H = 1100, 1760
NAT_W, NAT_H = 1375, 2200
FPS = 30
DUR = 213.152           # 208,152 + 5,00 s d'outro
ENSŌ_CENTER = (176, 230)
ENSŌ_R = 100
LYR_Y0, LYR_Y1 = 540, 1140
LYR_X0, LYR_X1 = 180, 920
POP_BOX = (330, 120, 650, 480)
MARGIN = 12

INK_CANDIDATES = [(255, 243, 218), (10, 8, 13), (255, 197, 66)]
HALO_OF = {(255, 243, 218): (4, 4, 8), (10, 8, 13): (255, 250, 229),
           (255, 197, 66): (4, 4, 8)}
SIZES = [176, 160, 146, 132, 116, 100, 86, 74, 64, 56, 48]

def font(sz):
    f = ImageFont.truetype(FONT_PATH, sz)
    try: f.set_variation_by_axes([700])
    except Exception: pass
    return f

def luminance(rgb):
    a = np.asarray(rgb, dtype=np.float32) / 255.0
    a = np.where(a <= 0.04045, a / 12.92, ((a + 0.055) / 1.055) ** 2.4)
    return 0.2126*a[...,0] + 0.7152*a[...,1] + 0.0722*a[...,2]

def contrast(l1, l2):
    a, b = max(l1, l2), min(l1, l2)
    return (a + 0.05) / (b + 0.05)

def glyph_sprites(text, sz, energy=0.0):
    """Sprites par glyphe rotatifs bornés, avance naturelle de la police (jamais de trou)."""
    f = font(sz)
    seed = int(hashlib.sha1((text + str(sz)).encode()).hexdigest()[:8], 16)
    rng = random.Random(seed)
    amp = 1.6 + 1.4 * energy
    out = []
    for ch in text:
        if ch == ' ':
            out.append((None, f.getlength(' '), 0, 0))
            continue
        ang = rng.uniform(-amp, amp)
        scale = rng.uniform(0.97, 1.03)
        bb = f.getbbox(ch)
        pad = 22
        cw = max(8, int((bb[2] - bb[0]) * scale) + 2*pad)
        chh = max(8, int((bb[3] - bb[1]) * scale) + 2*pad)
        g = Image.new('L', (cw, chh), 0)
        gd = ImageDraw.Draw(g)
        f2 = font(max(8, int(round(sz * scale))))
        gd.text((pad - bb[0], pad - bb[1]), ch, font=f2, fill=255)
        rot = g.rotate(ang, resample=Image.BICUBIC, expand=True)
        adv = f.getlength(ch)
        # décalage vertical borné ±2 px, sans recouvrement latéral
        dy = rng.uniform(-2.0, 2.0)
        out.append((rot, adv, -(rot.width - cw) // 2, dy))
    return out

def layout_line(text, sz, energy=0.0, max_w=724):
    """Découpe en lignes ≤ 724 px puis mesure réelle des glyphes tournés ≤ 740 px."""
    f = font(sz)
    words = text.split(' ')
    lines, cur = [], ''
    for wd in words:
        trial = (cur + ' ' + wd).strip()
        if f.getlength(trial) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur); cur = wd
    if cur: lines.append(cur)
    if len(lines) > 5:
        return None
    # largeur mesurée sur les glyphes réels tournés
    total_w = 0
    for ln in lines:
        sp = glyph_sprites(ln, sz, energy)
        w_meas = sum(adv for _, adv, _, _ in sp)
        total_w = max(total_w, w_meas)
    if total_w > 740:
        return None
    return lines, round(total_w, 1)

def paint_text_on_bg(bg_rgb, text, sz, energy, anchor_x, anchor_y, opacity=1.0,
                     forced_ink=None, forced_halo=None, chaos=True, return_layer=False):
    """Bloc de paroles : glyphes Caveat 700, halo solide opaque, encre choisie par contraste.

    Ordre (§7) : masque des glyphes -> halo solide sur la boîte des glyphes ->
    mesure du fond sous les glyphes (P10/P25/P90) -> choix du couple encre/halo
    au contraste maximal -> composition : fond, halo opaque, puis encre par-dessus.
    """
    lay = layout_line(text, sz, energy) if chaos else (text.split('\n'),
        max(font(sz).getlength(l) for l in text.split('\n')))
    if lay is None:
        return None
    lines, width = lay
    line_h = int(sz * 1.05)
    pad = int(max(14, 0.24 * sz))
    bw = min(W, int(width) + 2 * pad + 30)
    bh = len(lines) * line_h + 2 * pad + 20
    bx0 = int(max(0, min(W - bw, anchor_x - bw // 2)))
    by0 = int(max(0, min(H - bh, anchor_y)))
    crop = bg_rgb.crop((bx0, by0, bx0 + bw, by0 + bh)).convert('RGB')

    # 1) masque des glyphes
    mask = Image.new('L', (bw, bh), 0)
    md = ImageDraw.Draw(mask)
    cx0 = (bw - width) / 2
    for li, ln in enumerate(lines):
        y = pad + li * line_h
        if chaos:
            sp = glyph_sprites(ln, sz, energy)
            x = cx0
            for g, adv, ox, dy in sp:
                if g is not None:
                    mask.paste(g, (int(round(x + ox)), int(round(y + dy))), g)
                x += adv
        else:
            md.text((cx0, y), ln, font=font(sz), fill=255)
    mb = mask.getbbox()
    if mb is None:
        return None

    # 2) halo solide sur la boîte des glyphes
    rad = max(16, int(round(0.15 * sz)))
    ex = max(0, mb[0] - rad - 20); ey = max(0, mb[1] - rad - 20)
    ex1 = min(bw, mb[2] + rad + 20); ey1 = min(bh, mb[3] + rad + 20)
    sub = mask.crop((ex, ey, ex1, ey1))
    dil = sub.filter(ImageFilter.MaxFilter(9 if sz >= 100 else 7))
    blur = dil.filter(ImageFilter.GaussianBlur(max(8, int(round(0.06 * sz)))))
    halo_m = blur.point(lambda v: 255 if v > 12 else 0)

    # 3) fond mesuré sous les glyphes réels
    L = luminance(np.asarray(crop, dtype=np.float32))
    m = np.asarray(mask) > 60
    vals = L[m] if m.sum() >= 10 else L.reshape(-1)
    p10, p25, p50, p90 = [float(np.percentile(vals, q)) for q in (10, 25, 50, 90)]

    # 4) couple encre/halo : contraste maximal encre<->halo (le halo est opaque,
    #    donc la lisibilité ne dépend plus du décor sous le texte)
    if forced_ink:
        ink, halo = forced_ink, forced_halo or HALO_OF[forced_ink]
    else:
        best = None
        for c in INK_CANDIDATES:
            h = HALO_OF[c]
            score = contrast(luminance(np.array(c)), luminance(np.array(h)))
            if best is None or score > best[0]:
                best = (score, c, h)
        _, ink, halo = best
    c_ink_halo = contrast(luminance(np.array(ink)), luminance(np.array(halo)))

    # 5) composition : fond -> halo opaque -> encre opaque (alpha-over, pas d'addition)
    out = crop.convert('RGBA')
    halo_layer = Image.new('RGBA', out.size, (0, 0, 0, 0))
    halo_layer.paste(Image.new('RGBA', halo_m.size, halo + (255,)), (ex, ey), halo_m)
    out = Image.alpha_composite(out, halo_layer)
    fill_layer = Image.new('RGBA', out.size, (0, 0, 0, 0))
    a = mask.point(lambda v: int(v * opacity))
    fill_layer.paste(Image.new('RGBA', mask.size, ink + (255,)), (0, 0), a)
    out = Image.alpha_composite(out, fill_layer)

    hb = halo_m.getbbox()
    bbox = None if hb is None else (bx0 + ex + hb[0], by0 + ey + hb[1],
                                    bx0 + ex + hb[2], by0 + ey + hb[3])
    if return_layer:
        layer = Image.alpha_composite(halo_layer, fill_layer)
        return layer, (bx0, by0), bbox, {'encre': ink, 'halo': halo}
    metrics = {
        'lum_moy': round(float(np.mean(vals)), 4), 'lum_p10': round(p10, 4),
        'lum_p25': round(p25, 4), 'lum_p90': round(p90, 4),
        'encre': ink, 'halo': halo,
        'contraste_encre_halo': round(float(c_ink_halo), 2),
        'contraste_halo_fond_p10': round(float(contrast(luminance(np.array(halo)), p10)), 2),
        'contraste_halo_fond_p90': round(float(contrast(luminance(np.array(halo)), p90)), 2),
        'largeur_mesuree_px': width, 'taille_px': sz, 'lignes': len(lines),
    }
    return out.convert('RGB'), metrics, bbox

def choose_size(text, energy=0.0):
    for sz in SIZES:
        if layout_line(text, sz, energy) is not None:
            return sz
    return None

def normalize_scene(path):
    """Recadrage centré 5:8 exact puis resize Lanczos 1375x2200, unsharp léger, aucun étirement."""
    im = Image.open(path).convert('RGB')
    w, h = im.size
    target = 5 / 8
    if w / h > target:
        nw = int(round(h * target))
        im = im.crop(((w - nw)//2, 0, (w + nw)//2, h))
    else:
        nh = int(round(w / target))
        im = im.crop((0, (h - nh)//2, w, (h + nh)//2))
    im = im.resize((NAT_W, NAT_H), Image.LANCZOS)
    return im.filter(ImageFilter.UnsharpMask(radius=1.0, percent=60, threshold=3))

def scene_to_frame(nat, t, scene_dur):
    """Zoom lent ≤ 4 % + dérive horizontale bornée, recadrage sans étirement → 1100x1760."""
    p = min(1.0, max(0.0, t / max(scene_dur, 0.01)))
    zoom = 1.0 + 0.035 * p
    sw, sh = int(round(NAT_W / zoom)), int(round(NAT_H / zoom))
    # le 5:8 de la scène couvre déjà toute la hauteur : on recadre en largeur
    max_dx = NAT_W - sw
    dx = int(round((0.5 - 0.14 * math.sin(math.pi * p)) * max_dx))
    dx = max(0, min(max_dx, dx))
    dy = max(0, NAT_H - sh)
    return nat.crop((dx, dy//2, dx + sw, dy//2 + sh)).resize((W, H), Image.LANCZOS)

def draw_enso(canvas, progress, t, rms=0.5):
    """Cercle ensō tracé d'un coup de pinceau, badge au centre, cœur battant à la tête."""
    import math
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    cx, cy = ENSŌ_CENTER; r = ENSŌ_R
    start = -math.pi * 0.62
    total = 2 * math.pi * 0.94
    end = start + total * max(0.0, min(1.0, progress))
    steps = max(2, int(120 * progress))
    # halo sombre de l'ensō
    for width, col in [(16, (4, 4, 8, 220)), (9, (140, 20, 32, 235))]:
        pts = []
        for i in range(steps + 1):
            a = start + (end - start) * i / max(1, steps)
            rr = r + 2.2 * math.sin(3 * a + 0.7)
            pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
        if len(pts) > 1:
            d.line(pts, fill=col, width=width, joint='curve')
    # cœur qui bat à la tête du tracé (encre rouge sang + halo crème)
    hx, hy = cx + r * math.cos(end), cy + r * math.sin(end)
    beat = 1.0 + 0.25 * rms * (0.5 + 0.5 * math.sin(2 * math.pi * 2.2 * t))
    hr = 9 * beat
    d.ellipse([hx-hr-3, hy-hr-3, hx+hr+3, hy+hr+3], fill=(255, 250, 229, 240))
    d.ellipse([hx-hr, hy-hr, hx+hr, hy+hr], fill=(185, 24, 40, 255))
    return Image.alpha_composite(canvas.convert('RGBA'), layer)

def bell_vector(size=76):
    """Clochette vectorielle courte, sans texte ni bruitage."""
    im = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    s = size / 76.0
    def P(pts): return [(int(x*s), int(y*s)) for x, y in pts]
    dark = (4, 4, 8, 245); gold = (255, 197, 66, 255); cream = (255, 243, 218, 255)
    # halo solide
    d.ellipse([int(6*s), int(6*s), int(70*s), int(70*s)], fill=dark)
    # corps de la clochette
    d.polygon(P([(38,14),(25,26),(23,50),(53,50),(51,26)]), fill=gold, outline=cream)
    d.arc([int(23*s), int(18*s), int(53*s), int(44*s)], 180, 360, fill=cream, width=max(2,int(3*s)))
    d.ellipse([int(31*s), int(11*s), int(45*s), int(18*s)], fill=cream)
    d.arc([int(27*s), int(46*s), int(49*s), int(62*s)], 0, 180, fill=gold, width=max(3,int(5*s)))
    d.ellipse([int(34*s), int(59*s), int(42*s), int(66*s)], fill=cream)
    # petits éclats animation
    for a in (-40, 0, 40):
        rad = math.radians(a - 90)
        x1, y1 = 38 + 27*math.cos(rad), 34 + 27*math.sin(rad)
        x2, y2 = 38 + 33*math.cos(rad), 34 + 33*math.sin(rad)
        d.line([(int(x1*s), int(y1*s)), (int(x2*s), int(y2*s))], fill=cream, width=max(2,int(2*s)))
    return im
