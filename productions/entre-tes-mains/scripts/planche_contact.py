#!/usr/bin/env python3
"""Planche de contact : toutes les scènes d'une salve en miniatures, pour relever les boîtes visages.
Usage : planche_contact.py <salve-a|salve-b> [sortie.jpg]
"""
import glob, pathlib, sys
from PIL import Image, ImageDraw

BASE = pathlib.Path(__file__).resolve().parents[1]
salve = sys.argv[1]
sortie = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else BASE / 'qa' / f'planche-{salve}.jpg'
sortie.parent.mkdir(parents=True, exist_ok=True)
files = sorted(glob.glob(str(BASE / 'scenes' / salve / 'scene-*.jpg')))
cols, cw, ch, marge = 2, 700, 890, 12
rows = (len(files) + cols - 1) // cols
planche = Image.new('RGB', (cols * cw + (cols + 1) * marge, rows * (ch + marge) + marge), (18, 18, 22))
d = ImageDraw.Draw(planche)
for i, f in enumerate(files):
    im = Image.open(f).convert('RGB').resize((cw, ch), Image.LANCZOS)
    r, c = divmod(i, cols)
    x, y = marge + c * (cw + marge), marge + r * (ch + marge)
    planche.paste(im, (x, y))
    d.rectangle([x - 1, y - 1, x + cw, y + ch], outline=(255, 197, 66), width=2)
    d.text((x + 6, y + 6), pathlib.Path(f).name, fill=(255, 255, 255))
planche.save(sortie, quality=90)
print('planche', sortie, planche.size, len(files), 'scènes')
