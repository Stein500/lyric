#!/usr/bin/env python3
"""Compose les couvertures verticales 1080x1920 JPEG (4:4:4) et la cover carrée 1080x1080 depuis des visuels NO TEXT AT ALL."""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../.."))
PROD = os.path.join(ROOT, "productions/je-suis-une-bete")
FONTS = os.path.join(PROD, "fonts")
COVERS_DIR = os.path.join(PROD, "covers")
LIVRABLES_DIR = os.path.join(PROD, "livrables")

os.makedirs(COVERS_DIR, exist_ok=True)
os.makedirs(LIVRABLES_DIR, exist_ok=True)


def load_font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def draw_outlined_centered(draw, text, cx, cy, font, fill, stroke_color=(6, 7, 11), stroke_w=8, shadow_offset=(0, 5)):
    bbox = draw.textbbox((0, 0), text, font=font, stroke_width=stroke_w)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    x = int(cx - tw / 2 - bbox[0])
    y = int(cy - th / 2 - bbox[1])
    if shadow_offset != (0, 0):
        draw.text((x + shadow_offset[0], y + shadow_offset[1]), text, font=font,
                  fill=(0, 0, 0), stroke_width=stroke_w + 2, stroke_fill=(0, 0, 0))
    draw.text((x, y), text, font=font, fill=fill, stroke_width=stroke_w, stroke_fill=stroke_color)
    return (x, y, x + tw, y + th)


def fit_cover_vertical(img_path, target_w=1080, target_h=1920):
    im = Image.open(img_path).convert("RGB")
    sw, sh = im.size
    scale = max(target_w / sw, target_h / sh)
    nw, nh = int(round(sw * scale)), int(round(sh * scale))
    im = im.resize((nw, nh), Image.Resampling.LANCZOS)
    # Recadrage ancré en haut pour ne jamais couper le haut des têtes
    left = max(0, (nw - target_w) // 2)
    top = 0
    return im.crop((left, top, left + target_w, top + target_h))


def fit_cover_square(img_path, size=1080):
    im = Image.open(img_path).convert("RGB")
    sw, sh = im.size
    scale = size / sw
    nw, nh = size, int(round(sh * scale))
    im = im.resize((nw, nh), Image.Resampling.LANCZOS)
    # Cadre carré ancré vers le haut (y=80..1160) pour conserver intégralement les deux visages
    top = min(max(0, int(nh * 0.04)), max(0, nh - size))
    return im.crop((0, top, size, top + size))


def compose_vertical_cover(base_path, out_path, theme_style="cyan_gold"):
    canvas = fit_cover_vertical(base_path, 1080, 1920).convert("RGBA")
    overlay = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    # Liserés graphiques discrets hors visage (dans x=90..990, y>=144 et y<=1574)
    f_wtbw = load_font("oswald-latin-700-normal.ttf", 38)
    f_artist = load_font("montserrat-latin-800-normal.ttf", 52)
    f_title = load_font("montserrat-latin-900-normal.ttf", 92)
    f_sub = load_font("poppins-latin-700-normal.ttf", 28)

    accent = (0, 229, 255, 255) if theme_style == "cyan_gold" else (255, 209, 102, 255)
    accent2 = (255, 209, 102, 255) if theme_style == "cyan_gold" else (0, 229, 255, 255)

    # Badge discret WTBW tout en haut dans la zone sûre (y=172)
    draw_outlined_centered(draw, "WTBW", 540, 174, f_wtbw, accent, stroke_w=5)
    draw.line([(445, 208), (635, 208)], fill=accent2, width=4)

    # Bloc titre & artiste dans la zone basse sûre (y=1180..1460, x=90..990)
    # Jamais sur les visages ni sous y=1574
    draw_outlined_centered(draw, "Daïsky", 540, 1215, f_artist, accent2, stroke_w=7)
    # "Je suis une bête" sur 2 lignes bien équilibrées dans x=90..990
    draw_outlined_centered(draw, "Je suis", 540, 1305, f_title, (255, 255, 255, 255), stroke_w=10)
    draw_outlined_centered(draw, "une bête", 540, 1405, f_title, accent, stroke_w=10)
    draw.line([(240, 1472), (840, 1472)], fill=(255, 255, 255, 190), width=3)
    draw_outlined_centered(draw, "LYRIC VIDEO · WTBW", 540, 1510, f_sub, (228, 238, 248, 255), stroke_w=4)

    out = Image.alpha_composite(canvas, overlay).convert("RGB")
    out.save(out_path, format="JPEG", quality=95, subsampling=0)
    return out_path


def compose_square_cover(base_path, out_path, theme_style="cyan_gold"):
    canvas = fit_cover_square(base_path, 1080).convert("RGBA")
    overlay = Image.new("RGBA", (1080, 1080), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    f_wtbw = load_font("oswald-latin-700-normal.ttf", 34)
    f_artist = load_font("montserrat-latin-800-normal.ttf", 44)
    f_title = load_font("montserrat-latin-900-normal.ttf", 78)

    accent = (0, 229, 255, 255) if theme_style == "cyan_gold" else (255, 209, 102, 255)
    accent2 = (255, 209, 102, 255) if theme_style == "cyan_gold" else (0, 229, 255, 255)

    draw_outlined_centered(draw, "WTBW", 540, 74, f_wtbw, accent, stroke_w=5)
    draw_outlined_centered(draw, "Daïsky", 540, 810, f_artist, accent2, stroke_w=6)
    draw_outlined_centered(draw, "Je suis une bête", 540, 912, f_title, (255, 255, 255, 255), stroke_w=9)

    out = Image.alpha_composite(canvas, overlay).convert("RGB")
    out.save(out_path, format="JPEG", quality=95, subsampling=0)
    return out_path


def main():
    specs = [
        ("cover_01_base.png", "cover_01_nuit_duel.jpg", "cyan_gold"),
        ("cover_02_base.png", "cover_02_toit_embrasement.jpg", "gold_cyan"),
        ("cover_03_base.png", "cover_03_manga_split.jpg", "cyan_gold"),
    ]
    built = []
    for base_name, out_name, style in specs:
        bp = os.path.join(COVERS_DIR, base_name)
        if not os.path.isfile(bp):
            print(f"SKIP (non généré): {bp}")
            continue
        vp = os.path.join(LIVRABLES_DIR, out_name)
        compose_vertical_cover(bp, vp, style)
        built.append(vp)
        print("Built vertical cover:", vp)

    # Cover carrée provisoire depuis cover_01 (ou la première disponible)
    first_base = next((os.path.join(COVERS_DIR, s[0]) for s in specs if os.path.isfile(os.path.join(COVERS_DIR, s[0]))), None)
    if first_base:
        sq = os.path.join(LIVRABLES_DIR, "cover_square_1080x1080.jpg")
        compose_square_cover(first_base, sq, "cyan_gold")
        print("Built square cover:", sq)
    else:
        print("Aucune base de cover générée pour l'instant.")


if __name__ == "__main__":
    main()
