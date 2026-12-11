#!/usr/bin/env python3
"""Compose two cover formats from reviewed AI scene stills with exact title lettering.

This deterministic layout step reuses the AI-generated art; it does not call an
image model. No unconfirmed artist attribution is added.
"""
from __future__ import annotations
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps

PROD = Path(__file__).resolve().parents[1]
TITLE = "En Dessous — Le Monstre Réveillé"
LINES = ("En Dessous —", "Le Monstre Réveillé")
FONT_PATH = PROD / "assets" / "fonts" / "PermanentMarker-Regular.woff"


def darken_band(image: Image.Image, edge: str, height: int, peak_alpha: int) -> Image.Image:
    overlay = Image.new("RGBA", image.size, (0, 0, 0, 0))
    pixels = overlay.load()
    width, full_height = image.size
    for y in range(full_height):
        if edge == "top" and y < height:
            alpha = int(peak_alpha * (1 - y / height) ** 1.35)
        elif edge == "bottom" and y >= full_height - height:
            alpha = int(peak_alpha * ((y - (full_height - height)) / height) ** 1.35)
        else:
            alpha = 0
        if alpha:
            for x in range(width):
                pixels[x, y] = (5, 4, 8, alpha)
    return Image.alpha_composite(image.convert("RGBA"), overlay).convert("RGB")


def draw_title(image: Image.Image, font_size: int, y_positions: tuple[int, ...], lines: tuple[str, ...]) -> Image.Image:
    draw = ImageDraw.Draw(image)
    font = ImageFont.truetype(str(FONT_PATH), font_size)
    for line, y in zip(lines, y_positions):
        box = draw.textbbox((0, 0), line, font=font, stroke_width=3)
        width = box[2] - box[0]
        if width > image.width - 80:
            raise ValueError(f"Title line exceeds safe width: {line!r} ({width}px)")
        x = (image.width - width) // 2 - box[0]
        draw.text((x, y), line, font=font, fill=(255, 239, 204), stroke_width=3, stroke_fill=(6, 5, 8))
    # A small nonverbal ember-gold divider, not a logo or credit.
    rule_y = y_positions[-1] + font_size + 22
    x0, x1 = image.width // 2 - 88, image.width // 2 + 88
    if rule_y < image.height - 24:
        draw.line((x0, rule_y, x1, rule_y), fill=(231, 137, 52), width=3)
    return image


def save_cover(source: Path, output: Path, size: tuple[int, int], centering: tuple[float, float], edge: str, y_positions: tuple[int, ...], band_height: int, font_size: int, lines: tuple[str, ...] = LINES) -> None:
    with Image.open(source) as original:
        base = ImageOps.fit(original.convert("RGB"), size, method=Image.Resampling.LANCZOS, centering=centering)
    base = darken_band(base, edge, band_height, 205)
    base = draw_title(base, font_size, y_positions, lines)
    output.parent.mkdir(parents=True, exist_ok=True)
    base.save(output, format="JPEG", quality=95, optimize=True, subsampling=0)
    with Image.open(output) as check:
        if check.size != size:
            raise AssertionError(f"Unexpected cover dimensions: {check.size}")
    assert " ".join(lines) == TITLE
    print(f"saved={output.relative_to(PROD)} size={size[0]}x{size[1]} title={TITLE}")


def main() -> None:
    config = json.loads((PROD / "production.json").read_text(encoding="utf-8"))
    if config["title"] != TITLE:
        raise SystemExit("Cover title constant must match production.json exactly")
    save_cover(
        PROD / "scenes/salve-b/scene-20-aube.jpg",
        PROD / "covers/cover-vertical.jpg",
        (1080, 1350), (0.5, 0.5), "top", (12,), 110, 52, (TITLE,),
    )
    save_cover(
        PROD / "scenes/salve-b/scene-13-monstre.jpg",
        PROD / "covers/cover-square.jpg",
        (1080, 1080), (0.5, 0.36), "bottom", (837, 920), 360, 66,
    )


if __name__ == "__main__":
    main()
