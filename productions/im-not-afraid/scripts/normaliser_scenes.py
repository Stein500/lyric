"""Met chaque scène IA au 5.5:7 exact (1540 x 1960, 11:14) sans étirement : recadrage centré puis Lanczos.
C'est la taille source du moteur (SRC_W, SRC_H).
Usage : normaliser_scenes.py <dossier_brut> <salve-a|salve-b> <id:nom> ..."""
import sys, pathlib
from PIL import Image, ImageFilter
BASE = pathlib.Path(__file__).resolve().parents[1]

def exact557(im):
    w, h = im.size
    if w * 7 > h * 5.5:                      # trop large : on recadre en largeur
        nw = round(h * 5.5 / 7); x = (w - nw) // 2; return im.crop((x, 0, x + nw, h))
    nh = round(w * 7 / 5.5); y = (h - nh) // 2; return im.crop((0, y, w, y + nh))

raw, salve, *items = sys.argv[1:]
out = BASE / 'scenes' / salve; out.mkdir(parents=True, exist_ok=True)
for it in items:
    i, nom = it.split(':')
    im = exact557(Image.open(f'{raw}/scene{i}.png').convert('RGB'))
    hd = im.resize((1540, 1960), Image.LANCZOS)
    if im.size[1] < 1960:
        hd = hd.filter(ImageFilter.UnsharpMask(1.6, 55, 2))
    hd.save(out / f'scene-{i}-{nom}.jpg', quality=93, subsampling=0)
    print(it, im.size, '->', hd.size)
