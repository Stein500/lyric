#!/usr/bin/env python3
"""Normalisation des scenes : recadrage centré 5:8 exact + resize Lanczos 1375x2200 + unsharp léger.
Aucun étirement. §4.1 du prompt universel."""
import sys
from pathlib import Path
from PIL import Image, ImageFilter

BASE = Path(__file__).resolve().parent
SCENES = BASE / "assets" / "scenes"
TARGET = (1375, 2200)  # 5:8 natif


def normalize(src: Path, dst: Path) -> tuple:
    im = Image.open(src).convert("RGB")
    w, h = im.size
    target_ratio = TARGET[0] / TARGET[1]
    if abs(w / h - target_ratio) > 1e-4:
        if w / h > target_ratio:  # trop large -> rogner les bords
            new_w = int(round(h * target_ratio))
            x0 = (w - new_w) // 2
            im = im.crop((x0, 0, x0 + new_w, h))
        else:  # trop haut -> rogner le haut et le bas
            new_h = int(round(w / target_ratio))
            y0 = (h - new_h) // 2
            im = im.crop((0, y0, w, y0 + new_h))
    im = im.resize(TARGET, Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
    im.save(dst)
    return im.size


def main():
    for i in range(1, 13):
        s = SCENES / f"scene{i:02d}.png"
        d = SCENES / f"scene{i:02d}_58.png"
        if s.exists():
            size = normalize(s, d)
            print(f"scene{i:02d}: normalisee {size} -> {d.name}")
        else:
            print(f"scene{i:02d}: absente (salve non encore générée)")


if __name__ == "__main__":
    main()
