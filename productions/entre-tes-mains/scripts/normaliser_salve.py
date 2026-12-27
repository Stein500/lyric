#!/usr/bin/env python3
"""Normalise chaque scène d'une salve en 5.5:7 exact (1540 x 1960), sans étirement.
Recadrage centré si le ratio de sortie de l'outil IA n'est pas exactement 11:14, puis Lanczos.
Usage : normaliser_salve.py <salve-a|salve-b>
"""
import glob, pathlib, sys
from PIL import Image, ImageFilter

BASE = pathlib.Path(__file__).resolve().parents[1]


def exact_55_7(im):
    w, h = im.size
    if w * 14 > h * 11:                       # trop large : on rogne les côtés
        nw = round(h * 11 / 14); x = (w - nw) // 2
        return im.crop((x, 0, x + nw, h))
    nh = round(w * 14 / 11)                    # trop haut : on rogne le haut/bas
    y = (h - nh) // 2
    return im.crop((0, y, w, y + nh))


salve = sys.argv[1]
files = sorted(glob.glob(str(BASE / 'scenes' / salve / 'scene-*.jpg')))
for f in files:
    im = exact_55_7(Image.open(f).convert('RGB'))
    hd = im.resize((1540, 1960), Image.LANCZOS)
    if im.size[1] < 1960:
        hd = hd.filter(ImageFilter.UnsharpMask(1.6, 55, 2))
    hd.save(f, quality=93, subsampling=0)
    print(pathlib.Path(f).name, '->', hd.size, 'ratio', round(hd.size[0] / hd.size[1], 4))
print(len(files), 'scènes normalisées', salve)
