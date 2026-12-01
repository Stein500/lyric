# -*- coding: utf-8 -*-
"""2 covers 100 % IA : le generateur ne peint aucun mot, le moteur ajoute le lettrage.
Style coherent avec le clip : chaos manuscrit + palette orange/cyan."""
import pathlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parents[1]
A = ROOT/"assets"; C = ROOT/"covers"; C.mkdir(exist_ok=True)
W, H = 1080, 1920
CH = str(A/"fonts"/"ChaosHand-Bold.otf")
CA = str(A/"fonts"/"ChaosCaveat-Bold.otf")
CREAM=(255,246,226,255); ORANGE=(255,120,20,255); CYAN=(120,232,255,255); INK=(8,10,16,255)

def tracking_text(d, xy, text, font, fill, stroke, sw, track=2.0, center=True):
    x, y = xy
    widths = [font.getlength(c)+track for c in text]
    if center:
        x = (W - sum(widths))/2
    for c, w in zip(text, widths):
        d.text((x, y), c, font=font, fill=fill, stroke_width=sw, stroke_fill=stroke)
        x += w
    return sum(widths)

def make_cover(bg, out, title_lines, kicker, tagline, accent, grad_top=1150, top=False):
    """top=True : titre en haut (200..600) pour ne jamais couvrir le personnage."""
    im = Image.open(A/bg).convert("RGB").resize((W, H), Image.LANCZOS)
    # assombrissement local uniquement en bas, pour la zone de texte (pas sur le visage)
    grad = Image.new("L", (W, H), 0)
    gd = ImageDraw.Draw(grad)
    if top:
        for y in range(0, 620):
            v = int(190 * max(0.0, 1.0 - y/620.0))
            gd.line([(0, y), (W, y)], fill=v)
    else:
        for y in range(grad_top, H):
            v = int(205 * min(1.0, (y-grad_top)/380))
            gd.line([(0, y), (W, y)], fill=v)
    dark = Image.new("RGB", (W, H), (4, 6, 12))
    im = Image.composite(dark, im, grad.point(lambda v: v))
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    # filet cyan en haut (graphique, decoratif)
    d.rectangle([0, 0, W, 10], fill=CYAN)
    ft = ImageFont.truetype(CH, 132)
    fs = ImageFont.truetype(CH, 62)
    fk = ImageFont.truetype(CA, 54)
    y = 210 if top else 1200
    for i, ln in enumerate(title_lines):
        tracking_text(d, (0, y), ln.upper(), ft, CREAM, INK, 11, track=3.0)
        y += 168
    # soulignement
    wu = 620
    d.rectangle([(W-wu)//2, y+6, (W+wu)//2, y+16], fill=accent)
    tracking_text(d, (0, y+44), kicker, fk, accent, INK, 6, track=2.0)
    tracking_text(d, (0, y+140), tagline, fs, CREAM, INK, 8, track=3.0)
    out_im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
    out_im.save(out, "JPEG", quality=95, optimize=True, subsampling=0)
    return out_im

# COVER A : portrait + titre en bas
a = make_cover("coverA-bg-1080x1920.jpg", C/"Cover-A-WTBW-1080x1920.jpg",
               ["JE VOIS", "FLOU"], "WTBW", "J'AVANCE DANS LA BOUE", ORANGE)
# COVER B : on remonte le fond de 230 px pour degager la silhouette,
# puis titre en bas : le garcon reste entierement visible.
bgB = Image.open(A/"coverB-bg-1080x1920.jpg").convert("RGB")
bgB = bgB.crop((0, 230, 1080, 1920)).resize((1080, 1920), Image.LANCZOS)
bgB.save(A/"coverB-shift-1080x1920.jpg", "JPEG", quality=96, subsampling=0)
# et on assombrit le HAUT, pas le bas : la silhouette reste nette
b = make_cover("coverB-shift-1080x1920.jpg", C/"Cover-B-WTBW-1080x1920.jpg",
               ["JE VOIS", "FLOU"], "WTBW", "MYOPE, MAIS DEBOUT", CYAN,
               grad_top=2050, top=True)

# carree 1080x1080 pour le MP3 : recomposee, pas etiree
def square(src, out):
    im = Image.open(src).convert("RGB")
    # recadrage centre sur la zone titre + visage : on garde 1080x1080
    im = im.crop((0, 620, 1080, 1700)).resize((1080, 1080), Image.LANCZOS)
    im.save(out, "JPEG", quality=95, optimize=True, subsampling=0)
    return out
square(C/"Cover-A-WTBW-1080x1920.jpg", C/"Cover-A-WTBW-1080x1080.jpg")
print("covers A et B + carree")
