"""Boîtes visages mesurées sur les images : visages_auto.py [--update]
Détecte les visages anime (cascade lbpcascade), étend menton compris, sort des fractions 5:8.
Sans --update : planche debug qa/planche-visages.jpg + json sans écriture."""
import glob, sys, json
import cv2
from PIL import Image, ImageDraw
from moteur import BASE

CASC = cv2.CascadeClassifier(str(BASE / 'scripts/lbpcascade_animeface.xml'))
HORS = {'06', '07', '09', '10', '12', '16', '18', '20', '23', '24'}  # sans visage humain net (crâne, gemme, couronne, cœur, silhouettes lointaines)

def boites(path):
    im = cv2.imread(path)
    gris = cv2.equalizeHist(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY))
    h, w = gris.shape
    det = CASC.detectMultiScale(gris, scaleFactor=1.08, minNeighbors=4, minSize=(int(h * .06), int(h * .06)))
    out = []
    for x, y, fw, fh in sorted(det, key=lambda d: -d[2] * d[3])[:3]:
        # extension : menton + marges cheveux/front
        x0, y0, x1, y1 = x - .18 * fw, y - .12 * fh, x + fw + .18 * fw, y + fh + .30 * fh
        out.append([max(0, x0 / w), max(0, y0 / h), min(1, x1 / w), min(1, y1 / h)])
    return out

slugs = {p.split('scene-')[1][:2]: p for p in glob.glob(str(BASE / 'scenes/*/scene-*.jpg'))}
vis = json.load(open(BASE / 'visages.json'))
rap = {}
for k in sorted(slugs):
    b = [] if k in HORS else boites(slugs[k])
    rap[k] = b
    vis[k] = b if b else []
tiles, dbg = [], Image.new('RGB', (1375, 1760), (15, 15, 15))
for i, k in enumerate(sorted(slugs)):
    im = Image.open(slugs[k]).resize((275, 440))
    d = ImageDraw.Draw(im)
    for b in rap[k]:
        d.rectangle([b[0] * 275, b[1] * 440, b[2] * 275, b[3] * 440], outline=(0, 255, 120), width=3)
    d.text((6, 418), k, fill=(0, 255, 120))
    tiles.append(im)
for i, t in enumerate(tiles): dbg.paste(t, (i % 5 * 275, i // 5 * 440))
dbg.save(BASE / 'qa/planche-visages.jpg', quality=88)
print(json.dumps(rap, ensure_ascii=False))
if '--update' in sys.argv:
    json.dump(vis, open(BASE / 'visages.json', 'w'), ensure_ascii=False, indent=1)
    print('visages.json mis a jour')
