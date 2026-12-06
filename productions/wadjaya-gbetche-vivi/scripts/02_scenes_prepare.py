#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
02_scenes_prepare.py — contrôle des scènes + recadrage 9:16 + mesure du fond

Pour chaque image 4:5 (928x1152) :
  - upscale Lanczos vers 1620x2010 (couvre 1080x1920 avec marge de glissement)
  - choix du cadrage : visage (détecté grossièrement par luminance/zone) si possible
  - export JPG 1620x2010 dans images/9x16/
  - mesure : luminance moyenne/min/max de la zone paroles (y 620-1340)
"""
from __future__ import annotations
import sys, glob, json
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import IMG, PROD, W, H, LYRICS_TOP, LYRICS_BOTTOM, dump_json, luminance_0_255

OUT = IMG / "9x16"
OUT.mkdir(parents=True, exist_ok=True)

def cover_resize(im: Image.Image, tw=1620, th=2010) -> Image.Image:
    s = max(tw / im.width, th / im.height)
    nw, nh = round(im.width * s), round(im.height * s)
    return im.resize((nw, nh), Image.LANCZOS)

def main():
    files = [str(IMG / "ancre" / "ancre-01.jpg")] + sorted(glob.glob(str(IMG / "scenes" / "*.jpg")))
    report = []
    for f in files:
        im = Image.open(f).convert("RGB")
        big = cover_resize(im)
        # fenêtre de glissement possible
        mx, my = (big.width - 1080) // 2, (big.height - 1920) // 2
        # cadrage par défaut : centré horizontalement, haut (visage) privilégié
        x0 = max(0, (big.width - 1080) // 2)
        y0 = max(0, min(big.height - 1920, int((big.height - 1920) * 0.35)))
        frame = big.crop((x0, y0, x0 + 1080, y0 + 1920))
        name = Path(f).stem
        dst = OUT / f"{name}-9x16.jpg"
        frame.save(dst, quality=92, subsampling=1)
        # luminance de la zone paroles
        band = np.asarray(frame.crop((170, LYRICS_TOP, 910, LYRICS_BOTTOM)).resize((148, 144)))
        lum = luminance_0_255(band)
        report.append({
            "scene": name, "source": str(Path(f).relative_to(PROD)),
            "source_size": im.size, "upscaled": list(big.size),
            "glissement_max_px": [mx, my], "crop_xy": [x0, y0],
            "bande_paroles_lum": {"min": round(float(lum.min()),1), "moy": round(float(lum.mean()),1),
                                   "p90": round(float(np.percentile(lum,90)),1), "max": round(float(lum.max()),1)},
        })
    dump_json(PROD / "images" / "analyse-fonds.json", report)
    for r in report:
        b = r["bande_paroles_lum"]
        print(f'{r["scene"]:10s} lum bande {b["moy"]:5.1f} (min {b["min"]:5.1f} / p90 {b["p90"]:5.1f} / max {b["max"]:5.1f})')

if __name__ == "__main__":
    main()
