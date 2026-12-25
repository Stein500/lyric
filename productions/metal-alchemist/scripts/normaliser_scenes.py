"""Met chaque scène IA au 5:8 exact (1375 x 2200) sans étirement : recadrage centré puis Lanczos.
Une seule cible (règle 5:8-only) : le format 9:16 n'existe plus.
Usage : normaliser_scenes.py <dossier_brut> <salve-a|salve-b> <id:nom> ...
Entrées attendues dans <dossier_brut> : s<id>.png (ou .jpg) — ici les scènes sont déjà en place,
on peut aussi appeler le mode <dossier> --inplace pour recadrer les scènes existantes.
"""
import sys, pathlib
from PIL import Image, ImageFilter

BASE = pathlib.Path(__file__).resolve().parents[1]
NATIVE = (1375, 2200)   # scène native 5:8


def exact58(im):
    w, h = im.size
    if w * 8 > h * 5:
        nw = round(h * 5 / 8); x = (w - nw) // 2; return im.crop((x, 0, x + nw, h))
    nh = round(w * 8 / 5); y = (h - nh) // 2; return im.crop((0, y, w, y + nh))


def save_native(im, out_path):
    im = exact58(im)
    if im.size != NATIVE:
        im = im.resize(NATIVE, Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(1.4, 45, 2))
    im.save(out_path, quality=93, subsampling=0)
    print(out_path.name, im.size)


if len(sys.argv) >= 3 and sys.argv[2] == '--inplace':
    # normaliser les scènes déjà générées : scenes/<salve>/scene-*.jpg -> 5:8 exact
    salve = sys.argv[1]
    d = BASE / 'scenes' / salve
    for f in sorted(d.glob('scene-*.jpg')):
        save_native(Image.open(f).convert('RGB'), f)
    sys.exit(0)

raw, salve, *items = sys.argv[1:]
out = BASE / 'scenes' / salve
out.mkdir(parents=True, exist_ok=True)
for it in items:
    i, nom = it.split(':')
    src = pathlib.Path(raw)
    p = next((src / f's{i}{ext}' for ext in ('.png', '.jpg', '.jpeg', '.webp')
              if (src / f's{i}{ext}').exists()), None)
    save_native(Image.open(p).convert('RGB'), out / f'scene-{i}-{nom}.jpg')
