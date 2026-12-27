"""Met chaque scène IA au 5.5:7 exact (11:14, 1540 x 1960) sans étirement : recadrage centré puis Lanczos.
La version 'hd' (1536 x 1920) sert au clip 9:16 ; elle part de l'image d'origine pour garder le détail.
Usage : normaliser_scenes.py <dossier_brut> <salve-a|salve-b> <id:nom> ..."""
import sys, pathlib
from PIL import Image, ImageFilter
BASE = pathlib.Path(__file__).resolve().parents[1]

def exact45(im):
    w, h = im.size
    if w * 14 > h * 11:
        nw = round(h * 11 / 14); x = (w - nw) // 2; return im.crop((x, 0, x + nw, h))
    nh = round(w * 14 / 11); y = (h - nh) // 2; return im.crop((0, y, w, y + nh))

raw, salve, *items = sys.argv[1:]
out = BASE / 'scenes' / salve; out.mkdir(parents=True, exist_ok=True)
for it in items:
    i, nom = it.split(':')
    im = exact45(Image.open(f'{raw}/s{i}.png').convert('RGB'))
    hd = im.resize((1540, 1960), Image.LANCZOS)
    if im.size[1] < 1960:
        hd = hd.filter(ImageFilter.UnsharpMask(1.6, 55, 2))
    hd.save(out / f'scene-{i}-{nom}.jpg', quality=93, subsampling=0)
    print(it, im.size, '->', hd.size)
