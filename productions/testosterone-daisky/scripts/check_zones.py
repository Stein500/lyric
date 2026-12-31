#!/usr/bin/env python3
"""v8.5 §6.4 : mesure des zones sûres et des boîtes de visages sur planche à grille 10 %."""
import glob, os, sys
from PIL import Image, ImageDraw

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
SCN = os.path.join(ROOT, 'productions', 'testosterone-daisky', 'scenes')

def grid(path, out):
    im = Image.open(path).convert('RGB').resize((550, 880), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    for k in range(1, 10):
        d.line([(int(550*k/10), 0), (int(550*k/10), 880)], fill=(0, 220, 255), width=1)
        d.line([(0, int(880*k/10)), (550, int(880*k/10))], fill=(0, 220, 255), width=1)
    # médaille ensō (centre 176,230 r=100 en 1100x1760 → 88,115 r=50 en 550x880)
    d.ellipse([88-50, 115-50, 88+50, 115+50], outline=(255, 60, 60), width=2)
    # bande paroles indicative y 540..1140 → 270..570
    d.rectangle([90, 270, 460, 570], outline=(255, 220, 0), width=2)
    im.save(out)

if __name__ == '__main__':
    paths = sorted(glob.glob(os.path.join(SCN, 'S*.png')))
    out = '/tmp/testo_zones_grid.png'
    if len(paths) < 10:
        print('scènes:', len(paths))
    grid(paths[0], out)
    print(out)
